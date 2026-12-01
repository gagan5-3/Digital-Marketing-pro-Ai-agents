import json
import pytest
from marketing_ai.service import execute
from marketing_ai.reports import export_json, export_markdown

def test_report_roundtrip():
    report = execute("content", {"topic": "Bread", "audience": "Bakers"})
    assert json.loads(export_json(report)) == report
    assert "Bread" in export_markdown(report)

def test_invalid_task():
    with pytest.raises(ValueError):
        execute("unknown", {})

def test_markdown_untrusted():
    assert "    " in export_markdown({"value": "<script>test</script>"})
