import pytest
from marketing_ai.campaigns import campaign, email

def test_campaign():
    result = campaign(1000, 50, 100, 5, 300)
    assert result["ctr"] == .05
    assert result["cpa"] == 20
    assert result["roas"] == 3

def test_zero():
    assert campaign(0, 0, 0, 0, 0)["roas"] is None
    assert email(0, 0, 0, 0)["open_rate"] is None

def test_email():
    assert email(100, 40, 10, 2)["click_rate"] == .1

@pytest.mark.parametrize("value", [-1, float("nan"), float("inf"), True])
def test_invalid(value):
    with pytest.raises(ValueError):
        campaign(100, 10, value, 1, 10)
