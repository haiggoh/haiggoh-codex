import importlib.util
import json
import pathlib
import unittest
from unittest.mock import patch


SCRIPT = pathlib.Path(__file__).parents[1] / ".agents" / "skills" / "local-offload" / "scripts" / "dispatch_local.py"
SPEC = importlib.util.spec_from_file_location("dispatch_local", SCRIPT)
dispatch_local = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(dispatch_local)


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def read(self):
        return json.dumps(self.payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False


class DispatchLocalTests(unittest.TestCase):
    def test_endpoint_url_normalizes_base_urls(self):
        self.assertEqual(dispatch_local.endpoint_url("http://127.0.0.1:8000/"), "http://127.0.0.1:8000/v1/chat/completions")
        self.assertEqual(dispatch_local.endpoint_url("http://127.0.0.1:8000/v1"), "http://127.0.0.1:8000/v1/chat/completions")
        self.assertEqual(dispatch_local.endpoint_url("http://127.0.0.1:8000/v1/chat/completions"), "http://127.0.0.1:8000/v1/chat/completions")

    def test_build_payload_includes_optional_system_message(self):
        self.assertEqual(
            dispatch_local.build_payload("local-operator", "Summarize", "Be concise"),
            {"model": "local-operator", "messages": [{"role": "system", "content": "Be concise"}, {"role": "user", "content": "Summarize"}], "stream": False},
        )

    def test_dispatch_reads_text_and_sends_bearer_key(self):
        response = FakeResponse({"choices": [{"message": {"content": "local draft"}}]})
        with patch.object(dispatch_local, "urlopen", return_value=response) as urlopen:
            result = dispatch_local.dispatch("http://127.0.0.1:8000/v1/chat/completions", "local-key", {"model": "m", "messages": []}, 5)
        request = urlopen.call_args.args[0]
        self.assertEqual(result, "local draft")
        self.assertEqual(request.get_header("Authorization"), "Bearer local-key")
        self.assertEqual(json.loads(request.data.decode("utf-8"))["model"], "m")

    def test_response_content_rejects_missing_choice(self):
        with self.assertRaises(ValueError):
            dispatch_local.response_content({"choices": []})


if __name__ == "__main__":
    unittest.main()
