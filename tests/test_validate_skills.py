import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).parents[1]
SCRIPT = ROOT / "tools" / "validate_skills.py"
SPEC = importlib.util.spec_from_file_location("validate_skills", SCRIPT)
validate_skills = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validate_skills)


class ValidateSkillsTests(unittest.TestCase):
    def test_all_first_release_skills_pass_dependency_free_validation(self):
        skills_root = ROOT / ".agents" / "skills"
        errors = [
            error
            for skill_dir in skills_root.iterdir()
            if skill_dir.is_dir()
            for error in validate_skills.validate_skill(skill_dir)
        ]
        self.assertEqual(errors, [])

    def test_invalid_skill_reports_missing_metadata(self):
        errors = validate_skills.validate_skill(ROOT / "tests")
        self.assertTrue(any("missing SKILL.md" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
