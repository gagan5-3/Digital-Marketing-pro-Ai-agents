import io
import json
import unittest
from unittest.mock import patch
from marketing_agents.providers import generate


class ProviderTests(unittest.TestCase):
    @patch.dict("os.environ", {"ANTHROPIC_API_KEY": "test", "OPENAI_API_KEY": "test", "GEMINI_API_KEY": "test"})
    @patch("marketing_agents.providers.urlopen")
    def test_adapters(self, request):
        cases = {
            "claude": {"content": [{"type": "text", "text": "ok"}]},
            "openai": {"choices": [{"message": {"content": "ok"}}]},
            "gemini": {"candidates": [{"content": {"parts": [{"text": "ok"}]}}]},
            "ollama": {"response": "ok"},
        }
        for provider, payload in cases.items():
            with self.subTest(provider=provider):
                request.return_value = io.BytesIO(json.dumps(payload).encode())
                self.assertEqual(generate(provider, "test-model", "hello"), "ok")
                self.assertEqual(json.loads(request.call_args.args[0].data)["model"], "test-model") if provider != "gemini" else self.assertIn("test-model", request.call_args.args[0].full_url)

    @patch.dict("os.environ", {}, clear=True)
    def test_missing_key(self):
        with self.assertRaisesRegex(ValueError, "OPENAI_API_KEY"):
            generate("openai", "model", "hello")

    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            generate("unknown", "model", "hello")

    @patch("marketing_agents.providers.urlopen")
    def test_empty_response(self, request):
        request.return_value = io.BytesIO(b'{"response": ""}')
        with self.assertRaises(RuntimeError):
            generate("ollama", "model", "hello")
