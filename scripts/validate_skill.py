#!/usr/bin/env python3
"""Validate the Spider-Sense Protocol repository without external dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "DESIGN.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "LICENSE",
    "Makefile",
    ".gitignore",
    "skills/spider-sense-protocol/SKILL.md",
    "skills/spider-sense-protocol/agents/openai.yaml",
    "skills/spider-sense-protocol/references/principles.md",
    "skills/spider-sense-protocol/references/complexity-signals.md",
    "skills/spider-sense-protocol/references/safety-boundaries.md",
    "skills/spider-sense-protocol/references/decision-framework.md",
    "skills/spider-sense-protocol/references/report-format.md",
    "evals/trigger-cases.json",
    "evals/behavior-cases.md",
    "evals/scoring-rubric.md",
    "examples/unnecessary-abstraction.md",
    "examples/justified-complexity.md",
    "examples/no-change-required.md",
    "examples/sample-review.md",
    "tests/test_repository.py",
    ".github/workflows/validate.yml",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    ".github/pull_request_template.md",
)

PRINCIPLES = (
    "Understand before changing.",
    "Reuse before creating.",
    "Build the smallest complete solution.",
    "Challenge unnecessary complexity.",
    "Preserve justified complexity.",
    "Verify before declaring success.",
)

CANONICAL_STATEMENT = (
    "Build only what is needed. Remove only what is unjustified. "
    "Preserve what protects the system. Verify the result."
)


def read(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def check(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def validate() -> list[str]:
    errors: list[str] = []

    for relative_path in REQUIRED_FILES:
        check((ROOT / relative_path).is_file(), f"missing required file: {relative_path}", errors)

    if errors:
        return errors

    skill_text = read("skills/spider-sense-protocol/SKILL.md")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill_text, re.DOTALL)
    check(frontmatter is not None, "SKILL.md must begin with YAML frontmatter", errors)
    if frontmatter:
        metadata = frontmatter.group(1)
        check(
            re.search(r"^name:\s*spider-sense-protocol\s*$", metadata, re.MULTILINE) is not None,
            "SKILL.md name must be spider-sense-protocol",
            errors,
        )
        description = re.search(r"^description:\s*(.+)$", metadata, re.MULTILINE)
        check(description is not None and bool(description.group(1).strip()), "SKILL.md description is required", errors)

    doctrine_files = (
        "skills/spider-sense-protocol/SKILL.md",
        "README.md",
        "DESIGN.md",
    )
    for relative_path in doctrine_files:
        text = read(relative_path)
        for principle in PRINCIPLES:
            check(principle in text, f"{relative_path} is missing principle: {principle}", errors)
        check(CANONICAL_STATEMENT in text, f"{relative_path} is missing the canonical statement", errors)
        check("lowest justified complexity" in text.lower(), f"{relative_path} is missing the core objective", errors)

    for mode in ("Build", "Review", "Clean Slate", "Audit"):
        check(re.search(rf"^###? {re.escape(mode)}$", skill_text, re.MULTILINE) is not None, f"SKILL.md is missing {mode} mode", errors)

    check("Audit is read-only by default" in skill_text, "Audit must be read-only by default", errors)
    check("No simplification is warranted" in skill_text, "SKILL.md must allow a no-change outcome", errors)

    safety = read("skills/spider-sense-protocol/references/safety-boundaries.md").lower()
    for boundary in ("authentication", "authorization", "trust boundaries", "transactions", "concurrency", "accessibility", "compatibility", "recovery", "observability", "domain boundaries", "tests"):
        check(boundary in safety, f"safety doctrine is missing: {boundary}", errors)

    try:
        triggers = json.loads(read("evals/trigger-cases.json"))
        check(triggers.get("skill") == "spider-sense-protocol", "trigger JSON has the wrong skill name", errors)
        check(len(triggers.get("strong_activation", [])) >= 7, "trigger JSON needs strong activation cases", errors)
        check(len(triggers.get("non_activation", [])) >= 5, "trigger JSON needs non-activation cases", errors)
    except (json.JSONDecodeError, AttributeError) as exc:
        errors.append(f"trigger JSON is invalid: {exc}")

    combined_doctrine = "\n".join(read(path).lower() for path in doctrine_files)
    drift_patterns = (
        r"optimi[sz]e for (the )?minimum lines",
        r"fewest lines (is|are) the goal",
        r"always (delete|remove) abstractions",
        r"audit (always|must) modify",
    )
    for pattern in drift_patterns:
        check(re.search(pattern, combined_doctrine) is None, f"possible doctrine drift matches: {pattern}", errors)

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Spider-Sense Protocol validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Spider-Sense Protocol validation passed ({len(REQUIRED_FILES)} required files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
