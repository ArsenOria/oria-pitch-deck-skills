# Workflow preview

Install Pillow and run these commands from the repository root.

```sh
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --out assets/features
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --social assets/social-preview.png
```

The left panel shows excerpts from the actual [investor deck outline](../../examples/investor-deck-outline.md) and [pitch claim audit](../../examples/pitch-claim-audit.md). The right panel illustrates Oria’s documented connector workflow from the same synthetic pilot figures. The README builder records hashes for the scene, renderer, GIF, and social preview in `preview-receipt.json`.

See the [asset notes](../../assets/README.md) for image provenance.
