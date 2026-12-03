from pathlib import Path
import pytest

def test_public_sample():
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/"public_demo.py")).run()
    assert not app.exception
    app.button[0].click().run()
    assert not app.exception
    assert len(app.json)>=2
