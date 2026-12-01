"""Local Streamlit dashboard for the initial research workflow."""
import json
import streamlit as st
from marketing_ai.workflow import run
from marketing_ai.ai import interpret
from marketing_ai.providers import from_env, ProviderError

st.set_page_config(page_title="Marketing AI Toolkit", layout="wide")
st.title("Marketing AI Toolkit")
st.caption("Development preview • Evidence-based marketing research")
raw = st.text_area("Workflow JSON (see examples/demo.json)", height=260)
use_ai = st.checkbox("Send evidence to configured AI provider", value=False)
if st.button("Run research"):
    try:
        result = run(json.loads(raw))
        if use_ai:
            result["ai_recommendations"] = interpret("workflow", result, from_env())
        st.json(result)
        st.download_button("Download JSON", json.dumps(result, indent=2), "report.json")
    except (ValueError, KeyError, TypeError, AttributeError, ProviderError):
        st.error("Invalid input or model configuration. Review README instructions.")
