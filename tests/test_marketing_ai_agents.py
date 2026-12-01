import pytest
from marketing_ai.seo import analyze
from marketing_ai.content import brief
from marketing_ai.competitor import compare
from marketing_ai.workflow import run


def test_seo():
    result = analyze("<title>Demo</title><h1>Hi</h1><img src='a'><img alt=''>")
    assert result["title"] == "Demo"
    assert result["missing_alt"] == 1
    assert result["h1_count"] == 1


def test_empty_html():
    with pytest.raises(ValueError):
        analyze("")


def test_content():
    assert brief("Bread", "Bakers")["mode"] == "template"
    with pytest.raises(ValueError):
        brief("", "Bakers")


def test_competitor():
    result = compare({"delivery": False, "organic": True}, {"B": {"delivery": True}})
    assert result["comparisons"]["B"]["gaps"] == ["delivery"]
    assert result["comparisons"]["B"]["unknown"] == ["organic"]


def test_invalid_evidence():
    with pytest.raises(ValueError):
        compare({"delivery": "yes"}, {"B": {"delivery": True}})


def test_workflow():
    result = run({"html": "<h1>Demo</h1>", "topic": "Bread", "audience": "Bakers",
                  "own": {"delivery": False}, "competitors": {"B": {"delivery": True}}})
    assert result["content"]["seo_findings"] == result["seo"]["findings"]
    assert result["content"]["competitor_evidence"] == result["competitor"]["comparisons"]
