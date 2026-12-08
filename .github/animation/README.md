# Workflow preview

Install Pillow and run these commands from the repository root.

```sh
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --out assets/features
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --social assets/social-preview.png
```

The audit result comes from the actual [pitch claim audit](../../examples/pitch-claim-audit.md). The draft and illustrated Oria traction slide use the [synthetic venture notes](../../examples/venture-notes.md). The source records four participating depots and 240 scheduled appointments in May 2026. The README builder records hashes for the scene, renderer, GIF, and social preview in `preview-receipt.json`.

See the [asset notes](../../assets/README.md) for image provenance.
