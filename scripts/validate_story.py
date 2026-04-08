#!/usr/bin/env python3
"""Validate a requirements-kit story markdown file.

Checks for:
- section headings 1..13
- ALT / ERR parity between Section 5 and Section 11
- unresolved TBD markers and whether they appear in open questions
- vague phrasing that often blocks readiness
- success metric measurability hints
- generic persona usage in the narrative
- explicit non-goals presence
- security/privacy and observability subsection content

Exit codes:
- 0: passed with no blocker-level issues
- 1: warnings only
- 2: blocker-level issues found
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable

SECTION_RE = re.compile(r"^##\s+(\d+)\)", re.MULTILINE)
HEADING_RE = re.compile(r"^##\s+(\d+)\)\s+(.*)$", re.MULTILINE)
ALT_DEF_RE = re.compile(r"^\s*-\s+\*\*(ALT-\d+)\s*:", re.MULTILINE)
ERR_DEF_RE = re.compile(r"^\s*-\s+\*\*(ERR-\d+)\s*:", re.MULTILINE)
ALT_SCENARIO_RE = re.compile(r"^\s*Scenario:\s*(ALT-\d+)\b", re.MULTILINE)
ERR_SCENARIO_RE = re.compile(r"^\s*Scenario:\s*(ERR-\d+)\b", re.MULTILINE)
TBD_RE = re.compile(r"⚠️\s*TBD\s*[—-]\s*(.+)|\bTBD\b", re.IGNORECASE)
QUESTION_ROW_RE = re.compile(r"^\|\s*\d+\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|", re.MULTILINE)
BR_ROW_RE = re.compile(r"^\|\s*(BR-\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|", re.MULTILINE)
CHECKBOX_RE = re.compile(r"^-\s+\[( |x)\]\s+(.*)$", re.MULTILINE)
VAGUE_PATTERNS = [
    r"handles appropriately",
    r"the system handles it",
    r"the system processes it",
    r"standard validation",
    r"standard behavior",
    r"simple validation",
    r"reasonable time",
    r"as needed",
    r"works correctly",
    r"appropriate behavior",
    r"reasonable performance",
]
GENERIC_PERSONA_PATTERNS = [
    r"^-\s*\*\*As a:\*\*\s*user\s*$",
    r"^-\s*\*\*As a:\*\*\s*admin\s*$",
    r"^-\s*\*\*As a:\*\*\s*staff\s*$",
    r"^-\s*\*\*As a:\*\*\s*customer\s*$",
    r"^-\s*\*\*As a:\*\*\s*employee\s*$",
]
METRIC_HINT_RE = re.compile(r"\b(%|ms|s|seconds|minutes|hours|days|users|records|tickets|orders|calls|rate|ratio|conversion|latency|throughput|p\d{2}|x)\b", re.IGNORECASE)
PLACEHOLDER_PATTERNS = [
    re.compile(r"^\s*-\s*$", re.MULTILINE),
    re.compile(r"\*\(.*required.*\)\*", re.IGNORECASE),
]


def uniq(items: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def sections_map(text: str) -> dict[int, str]:
    matches = list(HEADING_RE.finditer(text))
    out: dict[int, str] = {}
    for idx, match in enumerate(matches):
        sec_no = int(match.group(1))
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        out[sec_no] = text[start:end].strip()
    return out


def find_lines(text: str, pattern: str) -> list[tuple[int, str]]:
    rx = re.compile(pattern, re.IGNORECASE)
    hits = []
    for idx, line in enumerate(text.splitlines(), start=1):
        if rx.search(line):
            hits.append((idx, line.rstrip()))
    return hits


def add_issue(issues: list[dict[str, object]], severity: str, check: str, message: str, evidence: str | None = None) -> None:
    issues.append({
        "severity": severity,
        "check": check,
        "message": message,
        "evidence": evidence,
    })


def has_meaningful_bullets(block: str) -> bool:
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped.startswith("-"):
            continue
        value = stripped.lstrip("-").strip()
        if value and value.lower() != "none":
            if not value.startswith("*(") and not value.startswith("⚠️ TBD"):
                return True
    return False


def subsection_text(section: str, heading: str) -> str:
    pattern = re.compile(rf"^###\s+{re.escape(heading)}.*$", re.MULTILINE)
    match = pattern.search(section)
    if not match:
        return ""
    start = match.end()
    next_match = re.compile(r"^###\s+", re.MULTILINE).search(section, start)
    end = next_match.start() if next_match else len(section)
    return section[start:end].strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a requirements-kit story markdown file")
    parser.add_argument("story", help="Path to the story markdown file")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON")
    args = parser.parse_args()

    path = Path(args.story)
    if not path.exists():
        print(json.dumps({"error": f"file not found: {path}"}) if args.as_json else f"error: file not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8")
    sections = {int(n) for n in SECTION_RE.findall(text)}
    section_bodies = sections_map(text)
    issues: list[dict[str, object]] = []

    missing_sections = [n for n in range(1, 14) if n not in sections]
    if missing_sections:
        add_issue(issues, "blocker", "sections", f"Missing sections: {', '.join(map(str, missing_sections))}")

    alt_defs = uniq(ALT_DEF_RE.findall(text))
    err_defs = uniq(ERR_DEF_RE.findall(text))
    alt_scenarios = uniq(ALT_SCENARIO_RE.findall(text))
    err_scenarios = uniq(ERR_SCENARIO_RE.findall(text))

    for missing in [x for x in alt_defs if x not in alt_scenarios]:
        add_issue(issues, "blocker", "alt_parity", f"Missing matching Gherkin scenario for {missing}")
    for extra in [x for x in alt_scenarios if x not in alt_defs]:
        add_issue(issues, "blocker", "alt_parity", f"Scenario exists without flow definition: {extra}")
    for missing in [x for x in err_defs if x not in err_scenarios]:
        add_issue(issues, "blocker", "err_parity", f"Missing matching Gherkin scenario for {missing}")
    for extra in [x for x in err_scenarios if x not in err_defs]:
        add_issue(issues, "blocker", "err_parity", f"Scenario exists without flow definition: {extra}")

    tbd_hits = [m.group(1).strip() if m.group(1) else "TBD" for m in TBD_RE.finditer(text)]
    open_questions = [m.group(1).strip().lower() for m in QUESTION_ROW_RE.finditer(section_bodies.get(10, ""))]
    uncovered_tbd = []
    for item in tbd_hits:
        probe = item.lower()
        if item == "TBD":
            continue
        if not any(probe[:30] in q or q[:30] in probe for q in open_questions):
            uncovered_tbd.append(item)
    if uncovered_tbd:
        for item in uniq(uncovered_tbd):
            add_issue(issues, "warning", "open_questions", f"TBD item does not appear clearly in Section 10 open questions: {item}")

    vague_hits: list[tuple[int, str]] = []
    for pat in VAGUE_PATTERNS:
        vague_hits.extend(find_lines(text, pat))
    for line_no, line in vague_hits:
        add_issue(issues, "blocker", "vague_language", f"Vague language detected on line {line_no}", line)

    narrative = section_bodies.get(2, "")
    for pat in GENERIC_PERSONA_PATTERNS:
        if re.search(pat, narrative, re.IGNORECASE | re.MULTILINE):
            add_issue(issues, "warning", "persona", "Narrative uses a generic persona instead of a specific actor")
            break

    context = section_bodies.get(3, "")
    non_goals = subsection_text(context, "Out of Scope / Non-Goals")
    if not has_meaningful_bullets(non_goals):
        add_issue(issues, "blocker", "non_goals", "Section 3 Out of Scope / Non-Goals does not contain an explicit non-goal")

    success_metrics = subsection_text(context, "Success Metrics")
    metric_lines = [ln.strip() for ln in success_metrics.splitlines() if ln.strip().startswith("-")]
    if not metric_lines:
        add_issue(issues, "blocker", "success_metrics", "Section 3 Success Metrics is empty")
    elif not any(METRIC_HINT_RE.search(ln) for ln in metric_lines):
        add_issue(issues, "warning", "success_metrics", "Success metrics exist but do not appear measurably defined")

    br_section = section_bodies.get(6, "")
    if 'No complex business rules apply.' not in br_section:
        br_rows = list(BR_ROW_RE.finditer(br_section))
        if not br_rows:
            add_issue(issues, "warning", "business_rules", "Section 6 has no populated BR rows and does not explicitly state that no complex business rules apply")
        for row in br_rows:
            values = [row.group(i).strip() for i in range(2, 6)]
            if any(not v or v.startswith("*(") for v in values):
                add_issue(issues, "warning", "business_rules", f"Business rule {row.group(1)} appears incomplete")

    nfr_section = section_bodies.get(8, "")
    security = subsection_text(nfr_section, "Security & Privacy")
    observability = subsection_text(nfr_section, "Observability")
    if not security or any(p.search(security) for p in PLACEHOLDER_PATTERNS):
        add_issue(issues, "blocker", "security_nfr", "Security & Privacy subsection is missing or still placeholder-like")
    if not observability or any(p.search(observability) for p in PLACEHOLDER_PATTERNS):
        add_issue(issues, "blocker", "observability_nfr", "Observability subsection is missing or still placeholder-like")

    dor_section = section_bodies.get(12, "")
    checked_items = [(mark, label) for mark, label in CHECKBOX_RE.findall(dor_section)]
    if checked_items:
        blocker_checks = [i for i in issues if i["severity"] == "blocker"]
        if blocker_checks:
            risky_checks = [label for mark, label in checked_items if mark.lower() == "x"]
            if risky_checks:
                add_issue(issues, "warning", "dor_integrity", "Definition of Ready contains checked items while blocker-level issues remain")

    blocker_count = sum(1 for i in issues if i["severity"] == "blocker")
    warning_count = sum(1 for i in issues if i["severity"] == "warning")
    result = {
        "file": str(path),
        "summary": {
            "blockers": blocker_count,
            "warnings": warning_count,
            "tbd_markers": len(tbd_hits),
            "alt_defined": len(alt_defs),
            "alt_scenarios": len(alt_scenarios),
            "err_defined": len(err_defs),
            "err_scenarios": len(err_scenarios),
        },
        "issues": issues,
    }

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("requirements-kit story validation")
        print(f"file: {path}")
        print()
        print(f"summary: {blocker_count} blocker(s), {warning_count} warning(s), {len(tbd_hits)} TBD marker(s)")
        print(f"ALT parity: {len(alt_defs)} defined / {len(alt_scenarios)} scenarios")
        print(f"ERR parity: {len(err_defs)} defined / {len(err_scenarios)} scenarios")
        print()
        if issues:
            print("issues")
            for item in issues:
                prefix = "BLOCKER" if item["severity"] == "blocker" else "WARNING"
                print(f"- {prefix} [{item['check']}]: {item['message']}")
                if item.get("evidence"):
                    print(f"  evidence: {item['evidence']}")
        else:
            print("issues")
            print("- none")
        print()
        print("result:", end=" ")
        if blocker_count:
            print("blocker-level issues found")
        elif warning_count:
            print("warnings only")
        else:
            print("passed")

    if blocker_count:
        return 2
    if warning_count:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
