# Pitch claims format

Supply a JSON object with `company`, `sources`, and a nonempty `claims` array. Each source needs a unique `id` and an exact `locator`. Each claim needs a unique `id`, `slide`, `statement`, `basis`, and `kind`. Use single-line text.

```json
{
  "company": "Synthetic Pilot",
  "sources": [{"id": "ledger", "locator": "Pilot ledger, May tab"}],
  "claims": [
    {
      "id": "T01",
      "slide": "Traction",
      "statement": "Pilot depots scheduled 40 appointments.",
      "basis": "observed",
      "kind": "metric",
      "source_ids": ["ledger"],
      "period": "May 2026",
      "unit": "appointments"
    }
  ]
}
```

- Set `basis` to `observed` for actual claims or `forecast` for a future scenario. Describe projection drivers in `assumptions` as an array of strings and cite a model or scenario with `source_ids`.
- Set `kind` to `metric`, `financial`, or `qualitative`. Put units and reporting period or forecast horizon on every metric and financial item. State the currency and measurement scale when relevant.
- Fill `source_ids` with IDs from the source index. Leave it empty when the slide lacks evidence so the report flags the gap.
- Keep claims granular. Review the referenced rows and calculations, including the denominator of percentages, what counts as an active user, whether customers are paying, and the basis of any comparisons. A present source ID confirms traceability for that field.

See investor presentation guidance on traction and financial reporting context. [YC seed pitch deck guide](https://www.ycombinator.com/library/2u-how-to-build-your-seed-round-pitch-deck) · [Sequoia’s pitching guide](https://sequoiacap.com/article/writing-a-business-plan)
