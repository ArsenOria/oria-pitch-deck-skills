# Pitch deck examples

The venture, figures, and source records are synthetic. [Venture notes](venture-notes.md) is the example source document.

| Input | Exact CLI output |
| --- | --- |
| [Founder facts](founder-facts.json) | [Investor deck outline](investor-deck-outline.md) |
| [Draft claims](pitch-claims.json) | [Pitch claim audit](pitch-claim-audit.md) |

Run from the root with Python 3.9 or newer.

```sh
python3 skills/investor-deck-outline/scripts/build_outline.py examples/founder-facts.json
python3 skills/pitch-claim-audit/scripts/audit_claims.py examples/pitch-claims.json
```

The outline puts four sections on a sourced footing and sets aside two facts for review. The claim audit checks four claims and flags two. It records the scenario as a forecast with its assumptions. The supplied record of four pilot depots and 240 appointments is scoped to May 2026.

The installed Claude Code examples use these same synthetic inputs. [Outline run](real-run-investor-deck-outline.md) · [Claim audit run](real-run-pitch-claim-audit.md)
