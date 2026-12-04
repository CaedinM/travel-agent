"""Thread-scoped background tasks and ephemeral selection measurements."""

import asyncio
import logging
from collections.abc import Awaitable, Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field

from travel_agent.core.models import FlightPipelineMetric, FlightSearchPreferences, Leg

logger = logging.getLogger(__name__)
_SEARCH_FILTERS = {
    "cabin_class", "departure_time_from", "departure_time_to",
    "arrival_time_from", "arrival_time_to",
}


def _search_parameters(
    travelers: int, preferences: FlightSearchPreferences,
) -> dict[str, str | int | None]:
    return {"travelers": travelers, **preferences.model_dump(include=_SEARCH_FILTERS)}


@dataclass
class SelectionMeasurements:
    metrics: list[FlightPipelineMetric] = field(default_factory=list)
    leg_index: int = 0


selection_measurements: ContextVar[SelectionMeasurements | None] = ContextVar(
    "selection_measurements", default=None
)


@contextmanager
def collect_selection_measurements() -> Iterator[SelectionMeasurements]:
    measurements = SelectionMeasurements()
    token = selection_measurements.set(measurements)
    try:
        yield measurements
    finally:
        selection_measurements.reset(token)


class FlightSearchTasks:
    """Schedule sequential search jobs; publication never blocks search completion."""

    def __init__(self) -> None:
        self._jobs: dict[str, tuple[tuple, asyncio.Task]] = {}
        self._publications: set[asyncio.Task] = set()
        self._locks: dict[str, asyncio.Lock] = {}
        self.metrics: dict[str, list[FlightPipelineMetric]] = {}

    def lock(self, key: str) -> asyncio.Lock:
        return self._locks.setdefault(key, asyncio.Lock())

    @staticmethod
    def signature(legs: list[Leg], travelers: int, preferences: FlightSearchPreferences) -> tuple:
        return (
            tuple((leg.origin, leg.destination, leg.departure_date) for leg in legs),
            tuple(sorted(_search_parameters(travelers, preferences).items())),
        )

    def start(
        self, key: str, *, legs: list[Leg], client: object, travelers: int,
        preferences: FlightSearchPreferences | None = None,
        publish: Callable[[tuple, list[Leg | Exception]], Awaitable[None]] | None = None,
    ) -> asyncio.Task[list[Leg | Exception]]:
        from travel_agent.tools.trip import search_flights

        preferences = preferences or FlightSearchPreferences()
        signature = self.signature(legs, travelers, preferences)
        existing = self._jobs.get(key)
        if existing and existing[0] == signature:
            return existing[1]
        if existing:
            existing[1].cancel()

        async def run() -> list[Leg | Exception]:
            results: list[Leg | Exception] = []
            for leg in legs:
                try:
                    results.append(await search_flights(
                        leg, client=client, travelers=travelers, preferences=preferences,
                    ))
                except Exception as exc:
                    logger.exception("flight.background_search_failed")
                    results.append(exc)
            if publish is not None:
                task = asyncio.create_task(publish(signature, results))
                self._publications.add(task)
                task.add_done_callback(self._publication_done)
            return results

        task = asyncio.create_task(run())
        self._jobs[key] = signature, task
        return task

    def _publication_done(self, task: asyncio.Task) -> None:
        self._publications.discard(task)
        if not task.cancelled() and task.exception() is not None:
            logger.error("flight.background_publication_failed", exc_info=task.exception())

    def is_current(self, key: str, task: asyncio.Task) -> bool:
        job = self._jobs.get(key)
        return job is not None and job[1] is task

    def forget(self, key: str) -> None:
        existing = self._jobs.pop(key, None)
        if existing:
            existing[1].cancel()

    async def close(self) -> None:
        tasks = [job[1] for job in self._jobs.values()] + list(self._publications)
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        self._jobs.clear()
        self._locks.clear()
        self.metrics.clear()
