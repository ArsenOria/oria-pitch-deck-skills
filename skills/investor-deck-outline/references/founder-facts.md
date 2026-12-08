# Founder facts format

Supply a JSON object with `company`, `sources`, and `facts`. Source records use a unique `id` and a `locator` that identifies the supporting material, such as a document and page or a named report and row range. Fact records use a unique `id`, a `section`, a `basis`, a `statement`, and an optional `source_ids` array. Use single-line text.

```json
{
  "company": "Synthetic Pilot",
  "sources": [{"id": "pilot", "locator": "Pilot log, May appointments"}],
  "facts": [
    {
      "id": "T01",
      "section": "traction",
      "basis": "observed",
      "statement": "Two depots scheduled 40 appointments in May.",
      "source_ids": ["pilot"]
    }
  ]
}
```

Allowed section IDs are `purpose`, `problem`, `solution`, `market`, `competition`, `business-model`, `traction`, `team`, `financials`, and `ask`. Use `observed` for current or historical claims. Use `assumption` for unvalidated projections and hypotheses. An observed fact enters the outline only when all named source IDs exist and at least one is supplied. Assumptions go to the review list. Empty sections become evidence gaps so the owner can decide whether to fill or remove them.

Check investment-relevant claims against source text and figures. The source index identifies where to look. Keep the deck concise and order the final story for the audience. [YC seed pitch deck guide](https://www.ycombinator.com/library/2u-how-to-build-your-seed-round-pitch-deck) · [Sequoia’s pitching guide](https://sequoiacap.com/article/writing-a-business-plan)
