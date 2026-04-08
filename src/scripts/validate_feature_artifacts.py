#!/usr/bin/env python3
"""Validate a requirements-kit feature artifacts directory.

Checks for:
- required feature files and resource logs
- story folders/files referenced by the feature overview
- story mirror blocks matching the feature overview
- shared design-reference linkage
- relative markdown links resolving on disk

Exit codes:
- 0: passed with no blocker-level issues
- 1: warnings only
- 2: blocker-level issues found
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

FEATURE_ID_RE = re.compile(r"^feature-\d{3}$")
STORY_ID_RE = re.compile(r"story-\d{3}")
STORY_DIR_RE = re.compile(r"^story-\d{3}$")
RELATIVE_MD_PATH_PATTERN = r"(?:\./|\.\./)[A-Za-z0-9._\-/]+\.md"
SECTION_HEADING_RE = re.compile(r"^##\s+\d+\)", re.MULTILINE)
STORY_MAP_SECTION_RE = re.compile(r"^##\s+5\)\s+Story Map & Backlog\s*$", re.MULTILINE)
STORY_MAP_ROW_RE = re.compile(
    r"^\|\s*`?(story-\d{3})`?\s*\|"
    r"\s*(.*?)\|"
    r"\s*(.*?)\|"
    r"\s*(.*?)\|"
    r"\s*(.*?)\|"
    r"\s*(.*?)\|"
    r"\s*(.*?)\|$",
    re.MULTILINE,
)
FEATURE_ID_LINE_RE = re.compile(r"^\s*-\s+\*\*Feature ID:\*\*\s*`?(feature-\d{3})`?\s*$", re.MULTILINE)
OVERVIEW_FILE_LINE_RE = re.compile(r"^\s*-\s+\*\*Feature Overview File:\*\*\s*(.*?)\s*$", re.MULTILINE)
DESIGN_REF_LINE_RE = re.compile(r"^\s*-\s+\*\*Feature Design Reference File:\*\*\s*(.*?)\s*$", re.MULTILINE)
FEEDBACK_LOG_LINE_RE = re.compile(r"^\s*-\s+\*\*Feature Feedback Log:\*\*\s*(.*?)\s*$", re.MULTILINE)
CHANGE_LOG_LINE_RE = re.compile(r"^\s*-\s+\*\*Feature Change Log:\*\*\s*(.*?)\s*$", re.MULTILINE)
DIAGRAMS_LOG_LINE_RE = re.compile(r"^\s*-\s+\*\*Feature Diagrams Log:\*\*\s*(.*?)\s*$", re.MULTILINE)
RELATED_STORIES_LINE_RE = re.compile(r"^\s*-\s+\*\*Related Stories:\*\*\s*(.*?)\s*$", re.MULTILINE)
INLINE_MD_LINK_RE = re.compile(rf"\[[^\]]+\]\((?P<path>{RELATIVE_MD_PATH_PATTERN})\)")
RELATIVE_MD_PATH_RE = re.compile(rf"(?P<path>{RELATIVE_MD_PATH_PATTERN})")
REFERENCE_STYLE_LINK_DEF_RE = re.compile(rf"^\[[^\]]+\]:\s*{RELATIVE_MD_PATH_PATTERN}\s*$", re.MULTILINE)


def add_issue(issues: list[dict[str, object]], severity: str, check: str, message: str, evidence: str | None = None) -> None:
    issues.append({
        "severity": severity,
        "check": check,
        "message": message,
        "evidence": evidence,
    })


def normalize_story_ids(value: str) -> list[str]:
    if value.strip().lower() == "none":
        return []
    seen: list[str] = []
    for story_id in STORY_ID_RE.findall(value):
        if story_id not in seen:
            seen.append(story_id)
    return seen


def extract_md_paths(value: str) -> list[str]:
    paths: list[str] = []
    for match in INLINE_MD_LINK_RE.finditer(value):
        path = match.group("path")
        if path not in paths:
            paths.append(path)

    stripped_value = INLINE_MD_LINK_RE.sub("", value)
    for match in RELATIVE_MD_PATH_RE.finditer(stripped_value):
        path = match.group("path")
        if path not in paths:
            paths.append(path)

    return paths


def extract_first_md_path(value: str) -> str | None:
    paths = extract_md_paths(value)
    return paths[0] if paths else None


def parse_story_registry(overview_text: str) -> dict[str, dict[str, object]]:
    story_map_match = STORY_MAP_SECTION_RE.search(overview_text)
    if not story_map_match:
        return {}

    start = story_map_match.end()
    next_section_match = SECTION_HEADING_RE.search(overview_text, start)
    story_map_text = overview_text[start: next_section_match.start() if next_section_match else len(overview_text)]

    registry: dict[str, dict[str, object]] = {}
    for match in STORY_MAP_ROW_RE.finditer(story_map_text):
        story_id = match.group(1)
        registry[story_id] = {
            "depends_on": normalize_story_ids(match.group(5)),
            "related_stories": normalize_story_ids(match.group(6)),
            "story_file": extract_first_md_path(match.group(7).strip()) or "",
        }
    return registry


def find_first(pattern: re.Pattern[str], text: str) -> str | None:
    match = pattern.search(text)
    return match.group(1).strip() if match else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a requirements-kit feature artifacts directory")
    parser.add_argument("feature_dir", help="Path to the feature directory")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON")
    args = parser.parse_args()

    feature_dir = Path(args.feature_dir)
    if not feature_dir.exists():
        output = {"error": f"feature directory not found: {feature_dir}"} if args.as_json else f"error: feature directory not found: {feature_dir}"
        print(json.dumps(output) if args.as_json else output)
        return 2
    if not feature_dir.is_dir():
        output = {"error": f"not a directory: {feature_dir}"} if args.as_json else f"error: not a directory: {feature_dir}"
        print(json.dumps(output) if args.as_json else output)
        return 2

    issues: list[dict[str, object]] = []
    feature_id = feature_dir.name
    if not FEATURE_ID_RE.match(feature_id):
        add_issue(issues, "blocker", "feature_id", f"Feature directory name must match feature-###: {feature_id}")

    overview_file = feature_dir / f"{feature_id}-overview.md"
    design_reference_file = feature_dir / f"{feature_id}-design-reference.md"
    resources_dir = feature_dir / f"{feature_id}-resources"
    required_resource_files = [
        resources_dir / "feedback-notes.md",
        resources_dir / "change-requests.md",
        resources_dir / "diagrams.md",
    ]

    if not overview_file.exists():
        add_issue(issues, "blocker", "required_files", f"Missing required feature overview file: {overview_file.name}")
    if not design_reference_file.exists():
        add_issue(issues, "blocker", "required_files", f"Missing required design reference file: {design_reference_file.name}")
    if not resources_dir.exists():
        add_issue(issues, "blocker", "required_files", f"Missing required resources directory: {resources_dir.name}")
    for resource_file in required_resource_files:
        if not resource_file.exists():
            add_issue(issues, "blocker", "required_files", f"Missing required resource log: {resource_file.relative_to(feature_dir)}")

    overview_text = overview_file.read_text(encoding="utf-8") if overview_file.exists() else ""
    registry = parse_story_registry(overview_text)
    story_dirs = sorted(path for path in feature_dir.iterdir() if path.is_dir() and STORY_DIR_RE.match(path.name))

    if story_dirs and not registry:
        add_issue(issues, "blocker", "story_registry", "Feature overview does not contain any parsable Story Map rows, but story folders exist")
    if not story_dirs:
        add_issue(issues, "warning", "story_registry", "No story folders were found under the feature directory")

    story_dir_names = {path.name for path in story_dirs}
    registry_story_ids = set(registry.keys())

    for extra_story in sorted(story_dir_names - registry_story_ids):
        add_issue(issues, "blocker", "story_registry", f"Story folder exists but is not listed in the feature overview: {extra_story}")
    for missing_story in sorted(registry_story_ids - story_dir_names):
        add_issue(issues, "blocker", "story_registry", f"Story is listed in the feature overview but its folder is missing: {missing_story}")

    for story_id, entry in registry.items():
        story_file_rel = str(entry["story_file"])
        if not story_file_rel:
            add_issue(issues, "blocker", "story_files", f"{story_id} does not expose a valid Story File path in the feature overview")
            continue
        story_file = (feature_dir / story_file_rel.replace("./", "", 1)).resolve()
        if not story_file.exists():
            add_issue(issues, "blocker", "story_files", f"Referenced story file does not exist: {story_file_rel}")
            continue

        for ref_story in list(entry["depends_on"]) + list(entry["related_stories"]):
            if ref_story not in story_dir_names:
                add_issue(issues, "blocker", "story_relationships", f"{story_id} references missing story {ref_story} in the feature overview")

        story_text = story_file.read_text(encoding="utf-8")
        expected_overview_path = f"../{feature_id}-overview.md"
        expected_design_ref_path = f"../{feature_id}-design-reference.md"
        expected_feedback_path = f"../{feature_id}-resources/feedback-notes.md"
        expected_change_path = f"../{feature_id}-resources/change-requests.md"
        expected_diagrams_path = f"../{feature_id}-resources/diagrams.md"

        story_feature_id = find_first(FEATURE_ID_LINE_RE, story_text)
        if story_feature_id != feature_id:
            add_issue(issues, "blocker", "story_mirror", f"{story_id} has mismatched Feature ID in Linked Feature Context", story_feature_id)

        overview_path = extract_first_md_path(find_first(OVERVIEW_FILE_LINE_RE, story_text) or "")
        if overview_path != expected_overview_path:
            add_issue(issues, "blocker", "story_mirror", f"{story_id} has mismatched Feature Overview File", overview_path)

        design_ref_path = extract_first_md_path(find_first(DESIGN_REF_LINE_RE, story_text) or "")
        if design_ref_path != expected_design_ref_path:
            add_issue(issues, "blocker", "story_mirror", f"{story_id} has mismatched Feature Design Reference File", design_ref_path)

        feedback_path = extract_first_md_path(find_first(FEEDBACK_LOG_LINE_RE, story_text) or "")
        if feedback_path != expected_feedback_path:
            add_issue(issues, "blocker", "story_mirror", f"{story_id} has mismatched Feature Feedback Log", feedback_path)

        change_path = extract_first_md_path(find_first(CHANGE_LOG_LINE_RE, story_text) or "")
        if change_path != expected_change_path:
            add_issue(issues, "blocker", "story_mirror", f"{story_id} has mismatched Feature Change Log", change_path)

        diagrams_path = extract_first_md_path(find_first(DIAGRAMS_LOG_LINE_RE, story_text) or "")
        if diagrams_path != expected_diagrams_path:
            add_issue(issues, "blocker", "story_mirror", f"{story_id} has mismatched Feature Diagrams Log", diagrams_path)

        related_line = find_first(RELATED_STORIES_LINE_RE, story_text) or "None"
        story_related_ids = normalize_story_ids(related_line)
        overview_related_ids = list(entry["related_stories"])
        if sorted(story_related_ids) != sorted(overview_related_ids):
            add_issue(
                issues,
                "blocker",
                "story_relationships",
                f"{story_id} related stories do not match the feature overview",
                f"story file={story_related_ids}, overview={overview_related_ids}",
            )

        for rel_match in RELATIVE_MD_PATH_RE.finditer(story_text):
            rel_path = rel_match.group("path")
            resolved = (story_file.parent / rel_path).resolve()
            if not resolved.exists():
                add_issue(issues, "blocker", "relative_links", f"Broken relative path in {story_id}", rel_path)
        if REFERENCE_STYLE_LINK_DEF_RE.search(story_text):
            add_issue(issues, "warning", "link_style", f"{story_id} uses reference-style Markdown links; use basic inline links instead")

    for rel_match in RELATIVE_MD_PATH_RE.finditer(overview_text):
        rel_path = rel_match.group("path")
        resolved = (feature_dir / rel_path.replace("./", "", 1)).resolve() if rel_path.startswith("./") else (overview_file.parent / rel_path).resolve()
        if not resolved.exists():
            add_issue(issues, "blocker", "relative_links", "Broken relative path in feature overview", rel_path)
    if REFERENCE_STYLE_LINK_DEF_RE.search(overview_text):
        add_issue(issues, "warning", "link_style", "Feature overview uses reference-style Markdown links; use basic inline links instead")

    design_reference_text = design_reference_file.read_text(encoding="utf-8") if design_reference_file.exists() else ""
    for rel_match in RELATIVE_MD_PATH_RE.finditer(design_reference_text):
        rel_path = rel_match.group("path")
        resolved = (design_reference_file.parent / rel_path).resolve()
        if not resolved.exists():
            add_issue(issues, "blocker", "relative_links", "Broken relative path in feature design reference", rel_path)
    if REFERENCE_STYLE_LINK_DEF_RE.search(design_reference_text):
        add_issue(issues, "warning", "link_style", "Feature design reference uses reference-style Markdown links; use basic inline links instead")

    for resource_file in required_resource_files:
        if not resource_file.exists():
            continue
        resource_text = resource_file.read_text(encoding="utf-8")
        for rel_match in RELATIVE_MD_PATH_RE.finditer(resource_text):
            rel_path = rel_match.group("path")
            resolved = (resource_file.parent / rel_path).resolve()
            if not resolved.exists():
                add_issue(issues, "blocker", "relative_links", f"Broken relative path in {resource_file.name}", rel_path)
        if REFERENCE_STYLE_LINK_DEF_RE.search(resource_text):
            add_issue(issues, "warning", "link_style", f"{resource_file.name} uses reference-style Markdown links; use basic inline links instead")

    blocker_count = sum(1 for issue in issues if issue["severity"] == "blocker")
    warning_count = sum(1 for issue in issues if issue["severity"] == "warning")
    result = {
        "feature_dir": str(feature_dir),
        "summary": {
            "blockers": blocker_count,
            "warnings": warning_count,
            "story_dirs": len(story_dirs),
            "stories_in_overview": len(registry),
        },
        "issues": issues,
    }

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("requirements-kit feature validation")
        print(f"feature: {feature_dir}")
        print()
        print(f"summary: {blocker_count} blocker(s), {warning_count} warning(s)")
        print(f"story dirs: {len(story_dirs)}")
        print(f"story rows in overview: {len(registry)}")
        print()
        print("issues")
        if issues:
            for issue in issues:
                prefix = "BLOCKER" if issue["severity"] == "blocker" else "WARNING"
                print(f"- {prefix} [{issue['check']}]: {issue['message']}")
                if issue.get("evidence"):
                    print(f"  evidence: {issue['evidence']}")
        else:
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
