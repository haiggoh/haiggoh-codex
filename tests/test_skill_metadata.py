import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
SKILLS = ("agent-hygiene", "mcp-smoke-test", "local-offload")


class SkillMetadataTests(unittest.TestCase):
    def test_skill_frontmatter_is_complete_and_matches_folder(self):
        for name in SKILLS:
            skill_file = ROOT / ".agents" / "skills" / name / "SKILL.md"
            text = skill_file.read_text(encoding="utf-8")
            match = re.match(r"^---\r?\nname: ([a-z0-9-]+)\r?\ndescription: (.+)\r?\n---\r?\n", text)
            self.assertIsNotNone(match, skill_file)
            self.assertEqual(match.group(1), name)
            self.assertGreater(len(match.group(2)), 40)
            self.assertNotIn("TODO", text)

    def test_skill_ui_metadata_has_matching_explicit_prompt(self):
        for name in SKILLS:
            metadata_file = ROOT / ".agents" / "skills" / name / "agents" / "openai.yaml"
            text = metadata_file.read_text(encoding="utf-8")
            self.assertIn("display_name:", text)
            self.assertIn("short_description:", text)
            self.assertIn(f"Use ${name}", text)


if __name__ == "__main__":
    unittest.main()
