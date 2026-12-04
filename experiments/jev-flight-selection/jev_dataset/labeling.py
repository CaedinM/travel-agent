"""User-specified label policy; separate from production selection behavior."""
from decimal import Decimal

from .models import CandidateSet, Case, Offer
from .synthetic import bag_inclusive_cost


def permitted_label_offers(candidate: CandidateSet, case: Case) -> list[Offer]:
    """Apply the connection rule before judging other subjective preferences.

    Use bag-inclusive totals for all travelers. For the 3x/1.5x exception,
    compare the cheapest eligible connection to the cheapest eligible nonstop.
    Boundaries are strict for cost (>3x), inclusive for duration (<=1.5x).
    """
    from .dataset import eligible

    search = candidate.search.model_copy(update={"leg": case.leg.model_copy(update={"prefer_nonstop": None})})
    offers = [offer for offer in candidate.offers if eligible(offer, case.preferences, search)]
    if case.leg.prefer_nonstop is None:
        raise ValueError("Labeling requires an explicit leg.prefer_nonstop")
    if not case.leg.prefer_nonstop:
        return offers
    nonstop = [offer for offer in offers if offer.connections == 0]
    connections = [offer for offer in offers if offer.connections > 0]
    if not nonstop:
        return connections
    if not connections:
        return nonstop
    bags = case.preferences.checked_bags_per_traveler
    cheapest_nonstop = min(nonstop, key=lambda offer: (bag_inclusive_cost(offer, bags), offer.offer_id))
    cheapest_connection = min(connections, key=lambda offer: (bag_inclusive_cost(offer, bags), offer.offer_id))
    if cheapest_nonstop.duration_minutes is None or cheapest_connection.duration_minutes is None:
        return nonstop
    if (
        bag_inclusive_cost(cheapest_nonstop, bags) > Decimal(3) * bag_inclusive_cost(cheapest_connection, bags)
        and cheapest_connection.duration_minutes * 2 <= cheapest_nonstop.duration_minutes * 3
    ):
        return nonstop + [
            offer for offer in connections
            if offer.duration_minutes is not None
            and offer.duration_minutes * 2 <= cheapest_nonstop.duration_minutes * 3
            and bag_inclusive_cost(cheapest_nonstop, bags) > Decimal(3) * bag_inclusive_cost(offer, bags)
        ]
    return nonstop
