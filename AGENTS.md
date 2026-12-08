# Repository guide

- `skills/` holds two portable Claude skills. Keep each script and its references under its own skill directory. Target Python 3.9 and use the standard library.
- `examples/` holds synthetic inputs and exact outputs. `tests/` holds unit tests, exact-output evals, and installed Claude Code run evidence.
- `.github/readme-layout.json` and `.github/community.json` are the sources for the generated README, manifests, license, and community files. The preview source and instructions are in `.github/animation/`.
- `connector/README.md` documents the separately installed Oria surfaces. Cite current official documentation when changing product claims.

From the repository root, run `python3 -m unittest discover -s tests -v` and `python3 .github/scripts/validate_repo.py`. For changes to generated files, run both Citable Repo builders in `--check` mode after regeneration. Update fixtures and expected output together when a CLI change is intentional. Use synthetic data for issues, tests, and previews.
