# Evals

## Workflow checks

- 30 conversation scenarios and 11 single-turn cases.
- Checks for prerequisites, itineraries, confirmation, state preservation, and tool use.

```bash
# Test evaluation infrastructure
pytest tests/evals/

# List conversation scenarios
python -m evals.run --list
```

## Conversation quality

- Judges for grounding, context, progress/recovery, naturalness, decision support, and repetition.
- Requires Phoenix and OpenAI credentials; calibration also requires human annotations.

```bash
# Score completed evaluation/manual conversations
python -m evals.conversation_quality --limit 100

# Compare judges with human labels
python -m evals.conversation_quality --calibrate --limit 500
```
