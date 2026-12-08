"""Build an evidence-linked investor deck outline from supplied founder facts."""

import argparse
import json
from pathlib import Path


SECTIONS = {
    "purpose": "Company purpose",
    "problem": "Problem",
    "solution": "Solution",
    "market": "Market",
    "competition": "Competitive alternatives",
    "business-model": "Business model",
    "traction": "Traction",
    "team": "Team",
    "financials": "Financials",
    "ask": "Fundraising ask",
}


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


def build_outline(data):
    data = object_value(data, "document")
    company = line(data.get("company"), "company")
    sources = {}
    source_ids = set()
    for value in array(data.get("sources"), "sources"):
        source = object_value(value, "source")
        source_id = identifier(source.get("id"), "source id", source_ids)
        sources[source_id] = line(source.get("locator"), "source locator")

    sections = {key: [] for key in SECTIONS}
    follow_ups = []
    used_sources = {}
    seen = set()
    for value in array(data.get("facts"), "facts"):
        fact = object_value(value, "fact")
        fact_id = identifier(fact.get("id"), "fact id", seen)
        section = line(fact.get("section"), "fact section")
        if section not in SECTIONS:
            raise ValueError(f"unknown section for {fact_id}: {section}")
        statement = line(fact.get("statement"), "fact statement")
        basis = line(fact.get("basis"), "fact basis")
        references = [
            line(item, "fact source id") for item in array(fact.get("source_ids", []), "source_ids")
        ]
        if len(set(references)) != len(references):
            raise ValueError(f"duplicate source id in fact: {fact_id}")
        summary = f"{markdown(fact_id)} · {markdown(statement)}"
        if basis == "assumption":
            follow_ups.append(f"{summary} — Unvalidated assumption.")
            continue
        if basis != "observed":
            raise ValueError(f"unknown basis for {fact_id}: {basis}")
        unknown = [ref for ref in references if ref not in sources]
        if unknown:
            missing = ", ".join(markdown(ref) for ref in unknown)
            follow_ups.append(f"{summary} — Unknown source ID: {missing}.")
        elif not references:
            follow_ups.append(f"{summary} — Supply a source.")
        else:
            citations = ", ".join(markdown(ref) for ref in references)
            sections[section].append(f"{summary} — Source: {citations}")
            for ref in references:
                used_sources[ref] = sources[ref]

    ready = sum(bool(facts) for facts in sections.values())
    output = [
        f"# Investor deck outline for {markdown(company)}",
        "",
        f"Sections with cited facts: {ready}/{len(SECTIONS)}. Claims to review: {len(follow_ups)}.",
    ]
    for number, (key, title) in enumerate(SECTIONS.items(), start=1):
        output.extend(["", f"## {number}. {title}", ""])
        if sections[key]:
            output.extend(f"- {fact}" for fact in sections[key])
        else:
            output.append("Evidence gap. Supply a fact and a traceable source.")
    output.extend(["", "## Claims to review", ""])
    output.extend(f"- {item}" for item in follow_ups)
    if not follow_ups:
        output.append("No supplied facts were set aside.")
    output.extend(["", "## Source index", ""])
    output.extend(f"- {markdown(ref)} — {markdown(locator)}" for ref, locator in used_sources.items())
    if not used_sources:
        output.append("No source IDs were used in the outline.")
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Founder facts JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        print(build_outline(data))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
