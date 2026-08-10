import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).parents[1]
SCRIPT = ROOT / "tools" / "validate_plugin.py"
SPEC = importlib.util.spec_from_file_location("validate_plugin", SCRIPT)
validate_plugin = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validate_plugin)


class ValidatePluginTests(unittest.TestCase):
    def test_plugin_bundle_passes_dependency_free_validation(self):
        self.assertEqual(validate_plugin.validate(ROOT), [])


if __name__ == "__main__":
    unittest.main()
