import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "spider-sense-protocol"
SKILL_TEXT = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")

PRINCIPLES = (
    "Understand before changing.",
    "Reuse before creating.",
    "Build the smallest complete solution.",
    "Challenge unnecessary complexity.",
    "Preserve justified complexity.",
    "Verify before declaring success.",
)


class RepositoryTests(unittest.TestCase):
    def test_skill_package_contents(self):
        expected = {
            "SKILL.md",
            "agents/openai.yaml",
            "references/principles.md",
            "references/complexity-signals.md",
            "references/safety-boundaries.md",
            "references/decision-framework.md",
            "references/report-format.md",
        }
        actual = {
            path.relative_to(SKILL_DIR).as_posix()
            for path in SKILL_DIR.rglob("*")
            if path.is_file()
        }
        self.assertEqual(actual, expected)

    def test_canonical_principles_and_statement(self):
        for filename in ("README.md", "DESIGN.md"):
            text = (ROOT / filename).read_text(encoding="utf-8")
            for principle in PRINCIPLES:
                self.assertIn(principle, text)
            self.assertIn(
                "Build only what is needed. Remove only what is unjustified. "
                "Preserve what protects the system. Verify the result.",
                text,
            )

    def test_brand_and_core_objective(self):
        corpus = SKILL_TEXT + (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Detect excess. Protect intent.", corpus)
        self.assertIn("lowest justified complexity", corpus.lower())

    def test_modes_and_operating_constraints(self):
        for mode in ("### Build", "### Review", "### Clean Slate", "### Audit"):
            self.assertIn(mode, SKILL_TEXT)
        self.assertIn("Audit is read-only by default", SKILL_TEXT)
        self.assertIn("No simplification is warranted", SKILL_TEXT)

    def test_safety_boundaries(self):
        safety = (SKILL_DIR / "references" / "safety-boundaries.md").read_text(encoding="utf-8").lower()
        for term in ("authentication", "authorization", "transactions", "concurrency", "accessibility", "compatibility", "recovery", "observability", "domain boundaries", "meaningful tests"):
            self.assertIn(term, safety)

    def test_trigger_json(self):
        with (ROOT / "evals" / "trigger-cases.json").open(encoding="utf-8") as stream:
            cases = json.load(stream)
        self.assertEqual(cases["skill"], "spider-sense-protocol")
        self.assertEqual(len(cases["strong_activation"]), 7)
        self.assertEqual(len(cases["non_activation"]), 5)

    def test_required_documentation(self):
        for filename in (
            "README.md",
            "DESIGN.md",
            "AGENTS.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            "CHANGELOG.md",
            "LICENSE",
        ):
            self.assertTrue((ROOT / filename).is_file(), filename)

    def test_validator_succeeds(self):
        result = subprocess.run(
            [sys.executable, "scripts/validate_skill.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
