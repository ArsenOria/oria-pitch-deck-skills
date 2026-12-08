---
name: investor-deck-outline
description: Build a source-linked startup or seed investor pitch deck outline from supplied founder facts. Identify missing sections and separate assumptions from cited facts.
---

# Investor deck outline

1. Ask which audience will see the deck and what decision it should support. Collect the supplied founder notes, measurements, and locators for the underlying sources.
2. Use the existing JSON if supplied. For notes, create a JSON input following the [founder facts format](references/founder-facts.md). Label assumptions and projections and keep their original wording. Use only facts drawn from supplied material.
3. Run `python3 <skill-directory>/scripts/build_outline.py <founder-facts.json>`. Resolve the script relative to this skill folder. For a request for verbatim results, return stdout as written.
4. For a deck draft, use cited facts in their relevant sections. Keep unsupported facts and assumptions in the review list until the owner checks the underlying source. Ask for the missing evidence needed to finish each relevant slide.

The script checks references against the supplied source index. Confirm the source supports the exact statement, period, and scope before placing it in a pitch.
