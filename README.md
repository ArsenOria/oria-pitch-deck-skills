<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - Pitch Deck Claude Skills</h1>

<p align="center">Build evidence-linked investor pitch deck outlines and check draft claims with open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="The Claude pitch audit flags two of four claims. An illustrative Oria slide shows 240 scheduled appointments across four pilot depots in May 2026."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Build a pitch deck outline with source IDs and evidence gaps | ✅ | ✅ |
| Flag missing sources, units, periods, and forecast assumptions in draft claims | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the open-source skills to outline the pitch and review its evidence. Use the separately installed Oria connector to preview a design and export an editable PowerPoint file. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Sort founder facts into pitch sections, match each claim to its source, and review metric context and forecast assumptions by hand.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method.

**Connected source.** The skills use local JSON and return Markdown. Install the Oria connector or PowerPoint add-in separately for slide design.

## Overview

Two offline Claude skills help you prepare a seed or investor pitch deck. Each ships a Python 3.9+ standard-library script, a synthetic example, and exact-output evals.

- [Investor deck outline](skills/investor-deck-outline/SKILL.md) sorts supplied facts into pitch sections, lists their source locators, and surfaces evidence gaps and assumptions.
- [Pitch claim audit](skills/pitch-claim-audit/SKILL.md) reviews the references, units, periods, and assumptions on draft traction and financial claims.

Check the evidence before finalizing the slides. For broader deck structure, see [Oria’s executive-presentations skill](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt).

## Quick start

### Build an outline and review pitch claims

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 skills/investor-deck-outline/scripts/build_outline.py examples/founder-facts.json
python3 skills/pitch-claim-audit/scripts/audit_claims.py examples/pitch-claims.json
```

The example outline puts cited facts into four sections and queues two facts for review. The audit reviews four claims, flags two, and identifies two forecasts. [Outline](examples/investor-deck-outline.md) · [Claim audit](examples/pitch-claim-audit.md) · [Venture notes](examples/venture-notes.md)

### Run the installed audit

After installing the plugin, open Claude Code with the [example inputs](examples/README.md) in the working folder.

> Use investor-deck-outline on founder-facts.json. Run the bundled script and show its report.

> Use pitch-claim-audit on pitch-claims.json. Run the bundled script and show its report.

To interpret the audit, supply the venture notes and ask Claude to check the exact statement against its source locator. [Installed Claude Code run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-pitch-deck@oria-pitch-deck-skills
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-pitch-deck-skills
/plugin install oria-pitch-deck@oria-pitch-deck-skills
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-pitch-deck-skills
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Investor deck outline](skills/investor-deck-outline/SKILL.md) | Build an investor pitch outline from these founder facts and sources. | Ordered sections with cited facts, evidence gaps, and claims to review. |
| [Pitch claim audit](skills/pitch-claim-audit/SKILL.md) | Check the evidence fields and forecast assumptions on these investor deck claims. | A claim-by-claim audit of references, metric context, and forecast assumptions. |

## What to export

| Task | Report or file |
| --- | --- |
| Build a startup pitch deck outline | [Founder facts JSON](examples/founder-facts.json) |
| Review traction and financial claims | [Draft claims JSON](examples/pitch-claims.json) |

Give each fact or claim a stable ID and cite the exact supporting material. For figures, include the measurement unit and reporting period. Add the horizon and assumptions on forecast records.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Run the Python scripts on the JSON you supply. They read the named input and print the report to stdout. You can apply the changes in any slide editor.

**Oria connector.** In Claude or ChatGPT, install the official Oria connector and give it the reviewed outline and approved facts. Review the design before requesting editable PowerPoint export. To work within an existing deck, the PowerPoint desktop add-in can insert the redesign as a new editable slide after the original. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Claude](https://www.oria.one/docs/connect/claude) · [ChatGPT](https://www.oria.one/docs/connect/chatgpt) · [PowerPoint](https://www.oria.one/docs/connect/powerpoint)
2. Sign in with an eligible Oria account. Check the plan and token balance before requesting designs. [Billing and usage](https://www.oria.one/docs/billing/overview)
3. Share the relevant text from your reviewed outline and evidence. Check the preview and request editable PowerPoint export through the connector.

## Trust

The bundled scripts read the JSON input locally and make no network calls. The example venture and its source ledger are synthetic. Share material you are authorized to send when you use Oria's hosted workflow. Oria says Starter may retain presentation content for history and reuse. It documents different retention terms for Professional, Team, and Enterprise. [Oria data storage](https://www.oria.one/docs/security/data-storage)

See the [security policy](.github/SECURITY.md).

## Limits

The outline checks supplied fact types and source IDs. The audit checks the supplied claim category, source pointers, units, periods, and forecast assumptions. Confirm the wording, amount, and scope against the underlying material. Review the math and classify any disputed claim before including it in a pitch.

The Oria PowerPoint web add-in inserts the selected design as a picture. Use a supported Microsoft 365 desktop version to work with editable elements in PowerPoint. The separately installed Claude and ChatGPT connectors can export an editable PowerPoint file. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

## FAQ

<details>
<summary>What goes into a seed pitch deck outline?</summary>

Include the company purpose, problem, solution, market, competition, business model, traction, team, financials, and ask as relevant to the round. Order them around the audience’s questions. [YC pitch deck guide](https://www.ycombinator.com/library/2u-how-to-build-your-seed-round-pitch-deck) · [Sequoia’s pitching guide](https://sequoiacap.com/article/writing-a-business-plan)

</details>

<details>
<summary>How should I report traction in a pitch deck?</summary>

Use the exact measured result and its context. Record the unit, period, population, and source. For the example, four pilot depots scheduled 240 appointments in May 2026. [Venture notes](examples/venture-notes.md)

</details>

<details>
<summary>How do I label financial projections?</summary>

Use a forecast record with the horizon, currency or unit, model locator, and main assumptions. The audit keeps observed claims and forecasts labelled on their own lines.

</details>

<details>
<summary>What does required metadata present mean?</summary>

The claim satisfies the script’s field and source-ID checks. Read the underlying source and verify the figure, denominator, timing, and exact wording before sharing it.

</details>

<details>
<summary>Can I turn the reviewed pitch outline into editable PowerPoint slides?</summary>

Use the official Oria connector in Claude or ChatGPT to review the design and request editable PowerPoint export, or use the Oria add-in on supported PowerPoint desktop builds. In PowerPoint for the web, the add-in inserts the selected design as a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a problem. For hosted slide design and PowerPoint export, see [Oria](https://www.oria.one/).

## Contributing

Include a small synthetic facts file or claims inventory with the observed and expected result. Run the [offline tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review slide layout and action titles after a pitch deck takes shape.
- [Oria Claude Finance Skills](https://github.com/andreworia/claude-finance-skills) — Find related finance workflows for building and checking the material behind a deck.
- [Oria PowerPoint Claude Skills](https://github.com/andreworia/claude-powerpoint-skills) — Use broader deck storyline, chart selection, and slide review skills.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
