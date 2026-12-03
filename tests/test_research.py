import json
import pytest
from marketing_ai import research as m
from marketing_ai.research_exports import export

def test_research(monkeypatch):
    monkeypatch.delenv("MARKETING_OFFLINE_ONLY",raising=False)
    monkeypatch.setenv("SERPAPI_API_KEY","test-secret")
    monkeypatch.delenv("GOOGLE_ADS_ACCESS_TOKEN",raising=False)
    monkeypatch.delenv("META_ACCESS_TOKEN",raising=False)
    monkeypatch.setattr(m,"request_json",lambda *a,**k:{"organic_results":[{"title":"Example","link":"https://rival.example","snippet":"Evidence"}]})
    result=m.research("Adya Organics","https://adyaorganics.com",["bilona ghee"])
    assert result["competitor_candidates"][0]["domain"]=="rival.example"
    assert result["sources"]["google_keyword_ideas"]["status"]=="not_configured"
    assert "test-secret" not in json.dumps(result)
    assert json.loads(export(result,"json"))==result

def test_offline(monkeypatch):
    monkeypatch.setenv("MARKETING_OFFLINE_ONLY","1")
    with pytest.raises(ValueError): m.research("A","https://example.com",["ghee"])

def test_exports():
    assert export({"data":"=1+1"},"xlsx").startswith(b"PK")
    assert export({"data":"example"},"pdf").startswith(b"%PDF")
