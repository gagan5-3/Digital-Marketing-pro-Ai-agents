import pytest
from marketing_ai.workflow import run

@pytest.mark.parametrize("data", [None, {}, {"html": 3}, {"html": "x", "topic": "a", "audience": "b", "own": [], "competitors": {}}])
def test_invalid_workflow(data):
    with pytest.raises(ValueError):
        run(data)
