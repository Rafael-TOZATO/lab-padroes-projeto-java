import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class SkillPackageTests(unittest.TestCase):
    def test_skill_frontmatter_has_required_fields(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("name: java-design-pattern-architect", text)
        self.assertIn("description:", text)

    def test_agent_guidance_mentions_supported_harnesses(self):
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for host in ("Claude Code", "Cursor", "Gemini CLI", "Codex CLI", "OpenClaw", "GitHub Copilot"):
            self.assertIn(host, text)

    def test_required_references_exist(self):
        for rel in ("references/pattern-catalog.md", "references/decision-framework.md", "tools/pattern_advisor.py"):
            self.assertTrue((ROOT / rel).is_file(), rel)

if __name__ == "__main__":
    unittest.main()
