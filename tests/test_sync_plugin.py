import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).parents[1]
SCRIPT = ROOT / "tools" / "sync_plugin.py"
SPEC = importlib.util.spec_from_file_location("sync_plugin", SCRIPT)
sync_plugin = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(sync_plugin)


class SyncPluginTests(unittest.TestCase):
    def test_packaged_skills_match_development_skills(self):
        self.assertEqual(sync_plugin.package_matches(ROOT), [])


if __name__ == "__main__":
    unittest.main()
