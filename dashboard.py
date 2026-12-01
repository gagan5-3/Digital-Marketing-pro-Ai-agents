"""Interactive local marketing research dashboard."""
import json
import streamlit as st
from marketing_ai.service import execute
from marketing_ai.ai import interpret
from marketing_ai.providers import HTTPProvider, ProviderError
from marketing_ai.reports import export_json, export_markdown

st.set_page_config(page_title="Marketing AI Toolkit", layout="wide")
st.title("Marketing AI Toolkit")
st.caption("Evidence-based research · v0.1.0 release candidate")
examples = {
    "seo": {"html": "<title>Sample bakery</title><h1>Fresh bread</h1>"},
    "content": {"topic": "Sourdough", "audience": "Home bakers"},
    "competitor": {"own": {"delivery": False}, "competitors": {"Sample rival": {"delivery": True}}},
    "workflow": {"html": "<h1>Sample bakery</h1>", "topic": "Bread", "audience": "Home bakers", "own": {"delivery": False}, "competitors": {"Sample rival": {"delivery": True}}},
}
task = st.sidebar.selectbox("Marketing agent", list(examples))
provider = st.sidebar.selectbox("AI provider", ["Offline", "anthropic", "openai", "gemini", "ollama"])
model = st.sidebar.text_input("Model ID") if provider != "Offline" else ""
consent = st.sidebar.checkbox("Send evidence to selected provider") if provider != "Offline" else False
st.sidebar.caption("Cloud requests may incur costs. Configure keys in your environment. Never enter confidential data.")
raw = st.text_area("Input JSON", json.dumps(examples[task], indent=2), key="input_" + task, height=260)
if st.button("Run analysis", type="primary"):
    st.session_state.pop("report", None)
    try:
        result = execute(task, json.loads(raw))
        report = {"task": task, "evidence": result}
        if provider != "Offline":
            if not consent or not model.strip():
                raise ValueError("Confirm data sharing and enter a model ID")
            report["ai_recommendations"] = interpret(task, result, HTTPProvider(provider, model.strip()))
        st.session_state["report"] = report
    except (ValueError, TypeError, KeyError, AttributeError, ProviderError):
        st.error("Check input JSON, required fields, consent and provider configuration.")
if "report" in st.session_state:
    report = st.session_state["report"]
    st.subheader("Latest report: " + report["task"])
    st.json(report["evidence"])
    if "ai_recommendations" in report:
        st.text(report["ai_recommendations"])
    a, b = st.columns(2)
    a.download_button("Download JSON", export_json(report), "marketing-report.json", "application/json")
    b.download_button("Download Markdown", export_markdown(report), "marketing-report.md", "text/markdown")
