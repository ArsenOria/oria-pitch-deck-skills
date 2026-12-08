# Tests

Run the unit tests and repository validator from the repository root.

```sh
python3 -m unittest discover -s tests -v
python3 .github/scripts/validate_repo.py
```

The repository validator checks each skill’s trigger examples and compares the deterministic eval outputs to their fixtures byte for byte. The prompts and expected reports capture how to repeat the isolated installed skill runs. [Investor deck outline runs](investor-deck-outline/runs.md) · [Pitch claim audit runs](pitch-claim-audit/runs.md)
