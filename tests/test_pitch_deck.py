import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
OUTLINE = ROOT / "skills/investor-deck-outline/scripts/build_outline.py"
AUDIT = ROOT / "skills/pitch-claim-audit/scripts/audit_claims.py"


def load_module(script):
    spec = importlib.util.spec_from_file_location(script.stem, script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_example(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


class PitchDeckTests(unittest.TestCase):
    def assert_cli_output(self, script, name, expected_name):
        command = [sys.executable, "-B", str(script), str(ROOT / "examples" / name)]
        expected = (ROOT / "examples" / expected_name).read_bytes()
        self.assertEqual(subprocess.check_output(command), expected)

    def test_examples_are_exact_cli_outputs(self):
        self.assert_cli_output(OUTLINE, "founder-facts.json", "investor-deck-outline.md")
        self.assert_cli_output(AUDIT, "pitch-claims.json", "pitch-claim-audit.md")

    def test_outline_keeps_observed_facts_separate_from_assumptions(self):
        report = load_module(OUTLINE).build_outline(load_example("founder-facts.json"))
        outline, follow_up = report.split("## Claims to review")
        self.assertIn("240 appointments", outline)
        self.assertIn("— Source: pilot-ledger", outline)
        self.assertNotIn("A monthly fee", outline)
        self.assertIn("A monthly fee", follow_up)
        self.assertIn("Unvalidated assumption", follow_up)
        self.assertIn("## 9. Financials\n\nEvidence gap", outline)

    def test_new_unknown_source_keeps_fact_out_of_outline(self):
        input_data = load_example("founder-facts.json")
        input_data["facts"][0]["source_ids"].append("wrong-source")
        report = load_module(OUTLINE).build_outline(input_data)
        self.assertIn("Sections with cited facts: 3/10", report)
        self.assertIn("Unknown source ID: wrong-source", report)
        self.assertNotIn("The venture builds", report.split("## Claims to review")[0])

    def test_outline_rejects_duplicate_facts_and_multiline_locators(self):
        input_data = load_example("founder-facts.json")
        input_data["facts"].append(input_data["facts"][0])
        with self.assertRaisesRegex(ValueError, "duplicate fact id"):
            load_module(OUTLINE).build_outline(input_data)
        input_data = load_example("founder-facts.json")
        input_data["sources"][0]["locator"] = "Source\n\nNew heading"
        with self.assertRaisesRegex(ValueError, "single line"):
            load_module(OUTLINE).build_outline(input_data)

    def test_empty_outline_does_not_invent_facts(self):
        report = load_module(OUTLINE).build_outline({"company": "Idea", "sources": [], "facts": []})
        self.assertEqual(report.count("Evidence gap"), 10)
        self.assertIn("Sections with cited facts: 0/10", report)

    def test_claim_audit_checks_metadata_and_preserves_a_complete_forecast(self):
        report = load_module(AUDIT).build_audit(load_example("pitch-claims.json"))
        self.assertIn("Claims reviewed: 4. Flagged: 2. Forecasts: 2.", report)
        self.assertIn("Missing reporting period", report)
        self.assertIn("Unknown source ID: timing-study", report)
        self.assertIn("Forecast: Scenario reaches USD 12,000", report)
        self.assertIn("Missing forecast assumptions", report)
        self.assertIn("Missing forecast horizon", report)
        self.assertIn("Missing unit", report)

    def test_zero_and_currency_are_rendered_as_supplied(self):
        input_data = load_example("pitch-claims.json")
        input_data["claims"] = [dict(input_data["claims"][0], statement="USD 0 billed.", unit="USD")]
        report = load_module(AUDIT).build_audit(input_data)
        self.assertIn("USD 0 billed.", report)
        self.assertIn("Flagged: 0", report)

    def test_observed_claim_with_assumptions_is_flagged(self):
        input_data = load_example("pitch-claims.json")
        input_data["claims"] = [dict(input_data["claims"][0], assumptions=["Expected sign-ups"])]
        report = load_module(AUDIT).build_audit(input_data)
        self.assertIn("Observed claim has assumptions", report)
        self.assertIn("Flagged: 1", report)

    def test_claim_audit_rejects_duplicate_claims_and_bad_field_types(self):
        input_data = load_example("pitch-claims.json")
        input_data["claims"].append(input_data["claims"][0])
        with self.assertRaisesRegex(ValueError, "duplicate claim id"):
            load_module(AUDIT).build_audit(input_data)
        input_data = load_example("pitch-claims.json")
        input_data["claims"][0]["unit"] = 2
        with self.assertRaisesRegex(ValueError, "unit must be a nonempty single line"):
            load_module(AUDIT).build_audit(input_data)

    def test_claims_escape_markup(self):
        input_data = load_example("pitch-claims.json")
        input_data["claims"][0]["statement"] = "A [link](route) | **plain** <tag>"
        report = load_module(AUDIT).build_audit(input_data)
        self.assertIn(r"A \[link\](route) \| \*\*plain\*\* \<tag\>", report)

    def test_malformed_input_exits_with_useful_error(self):
        with tempfile.TemporaryDirectory() as work:
            input_path = Path(work) / "claims.json"
            input_path.write_bytes(b"\xff")
            process = subprocess.run(
                [sys.executable, "-B", str(AUDIT), str(input_path)],
                capture_output=True,
                text=True,
            )
        self.assertEqual(process.returncode, 2)
        self.assertIn("error:", process.stderr)
        self.assertEqual(process.stdout, "")


if __name__ == "__main__":
    unittest.main()
