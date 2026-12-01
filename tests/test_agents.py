import unittest
from marketing_agents.seo import analyze
from marketing_agents.content import brief
from marketing_agents.competitor import compare


class AgentsTest(unittest.TestCase):
    def test_complete_page(self):
        result = analyze('<title>Example</title><meta name="description" content="Demo"><h1>Hi</h1><img alt="">')
        self.assertEqual(result["issues"], [])
        self.assertEqual(result["images"], 1)

    def test_missing_signals(self):
        result = analyze("<img src='x'>")
        self.assertEqual(result["missing_alt"], 1)
        self.assertIn("Missing title", result["issues"])

    def test_brief(self):
        result = brief(" SEO ", "shops")
        self.assertEqual(result["topic"], "SEO")
        self.assertIn("shops", result["suggested_title"])

    def test_empty_topic(self):
        with self.assertRaises(ValueError):
            brief(" ", "shops")

    def test_comparison(self):
        result = compare("", "<title>Competitor</title>")
        self.assertIn("Missing title", result["opportunities"])
        self.assertNotIn("Missing meta description", result["opportunities"])
