"""Audit draft pitch claims for traceable evidence and missing metric context."""

import argparse
import json
from pathlib import Path


def object_value(value, field):
    if not isinstance(value, dict):
        raise ValueError(f"{field} must be an object")
    return value


def array(value, field):
    if not isinstance(value, list):
        raise ValueError(f"{field} must be an array")
    return value


def line(value, field):
    if not isinstance(value, str) or not value.strip() or len(value.strip().splitlines()) != 1:
        raise ValueError(f"{field} must be a nonempty single line of text")
    return value.strip()


def identifier(value, field, seen):
    value = line(value, field)
    if value in seen:
        raise ValueError(f"duplicate {field}: {value}")
    seen.add(value)
    return value


def markdown(value):
    specials = r"\`*_{}[]<>#|"
    return "".join("\\" + character if character in specials else character for character in value)


def optional_line(data, field):
    value = data.get(field)
    if value is None or value == "":
        return ""
    return line(value, field)


def audit_claim(data, sources, seen):
    data = object_value(data, "claim")
    claim_id = identifier(data.get("id"), "claim id", seen)
    slide = line(data.get("slide"), "slide")
    statement = line(data.get("statement"), "statement")
    kind = line(data.get("kind"), "kind")
    if kind not in {"qualitative", "metric", "financial"}:
        raise ValueError(f"unknown claim kind for {claim_id}: {kind}")
    basis = line(data.get("basis"), "basis")
    if basis not in {"observed", "forecast"}:
        raise ValueError(f"unknown claim basis for {claim_id}: {basis}")

    source_ids = [
        line(value, "claim source id") for value in array(data.get("source_ids", []), "source_ids")
    ]
    if len(set(source_ids)) != len(source_ids):
        raise ValueError(f"duplicate source id in claim: {claim_id}")
    context = []
    findings = []
    valid_sources = [f"{markdown(ref)} · {markdown(sources[ref])}" for ref in source_ids if ref in sources]
    if valid_sources:
        context.append("Sources: " + "; ".join(valid_sources))
    if not source_ids:
        findings.append("Missing source reference")
    unknown = [markdown(ref) for ref in source_ids if ref not in sources]
    if unknown:
        findings.append("Unknown source ID: " + ", ".join(unknown))

    period = optional_line(data, "period")
    unit = optional_line(data, "unit")
    assumptions = [line(value, "assumption") for value in array(data.get("assumptions", []), "assumptions")]
    if period:
        context.append(f"Period: {markdown(period)}")
    if unit:
        context.append(f"Unit: {markdown(unit)}")
    if kind != "qualitative":
        if not period:
            findings.append("Missing reporting period" if basis == "observed" else "Missing forecast horizon")
        if not unit:
            findings.append("Missing unit")
    if assumptions:
        context.append("Assumptions to validate: " + "; ".join(markdown(item) for item in assumptions))
    if basis == "forecast" and not assumptions:
        findings.append("Missing forecast assumptions")
    if basis == "observed" and assumptions:
        findings.append("Observed claim has assumptions. Check whether it belongs in the forecast")
    return claim_id, slide, statement, basis, context, findings


def build_audit(data):
    data = object_value(data, "document")
    company = line(data.get("company"), "company")
    sources = {}
    source_ids = set()
    for value in array(data.get("sources"), "sources"):
        source = object_value(value, "source")
        source_id = identifier(source.get("id"), "source id", source_ids)
        sources[source_id] = line(source.get("locator"), "source locator")
    claims = array(data.get("claims"), "claims")
    if not claims:
        raise ValueError("supply at least one claim")
    seen = set()
    audited = [audit_claim(claim, sources, seen) for claim in claims]
    flagged = sum(bool(findings) for *_, findings in audited)
    forecasts = sum(basis == "forecast" for _, _, _, basis, _, _ in audited)
    output = [
        f"# Pitch claim audit for {markdown(company)}",
        "",
        f"Claims reviewed: {len(claims)}. Flagged: {flagged}. Forecasts: {forecasts}.",
        "",
        "Compare each statement with the cited evidence before sharing the deck.",
    ]
    for claim_id, slide, statement, basis, context, findings in audited:
        output.extend([
            "", f"## {markdown(claim_id)} · {markdown(slide)}", "",
            f"- {basis.title()}: {markdown(statement)}",
        ])
        output.extend(f"- {item}" for item in context)
        if findings:
            output.extend(f"- **Flag** — {finding}." for finding in findings)
        else:
            output.append("- Required metadata present.")
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Draft pitch claims JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        print(build_audit(data))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
