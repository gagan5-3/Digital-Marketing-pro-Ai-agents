import json
import subprocess
import sys
import pytest
from marketing_ai.examples import EXAMPLES
from marketing_ai.service import TASKS, execute
from marketing_ai.expansion import social_media, analytics, local_seo, strategy

@pytest.mark.parametrize("task", TASKS)
def test_dispatch_and_cli(task, tmp_path):
    data = EXAMPLES[task]
    expected = execute(task, data)
    path = tmp_path / "input.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    result = subprocess.run([sys.executable, "-m", "marketing_ai.cli", task, str(path)], capture_output=True, text=True, check=True)
    assert json.loads(result.stdout) == expected

def test_social():
    assert social_media(100, 200, 10, 50, 40)["follower_growth_rate"] == -.2
    assert social_media(0, 0, 0, 0, 0)["engagement_rate_by_reach"] is None

def test_analytics():
    assert analytics(100, 50, 10, 200)["revenue_per_session"] == 2
    with pytest.raises(ValueError):
        analytics(1, 2, 0, 0)

def test_local():
    assert local_seo("A", "", "", "", [], False)["missing_fields"] == ["address", "phone", "business_hours", "categories"]

def test_strategy():
    assert strategy("Goal", "Audience", 100, ["A", "A", "B"])["illustrative_equal_allocation"] == {"A": 50, "B": 50}
    with pytest.raises(ValueError):
        strategy("Goal", "Audience", -1, ["A"])
