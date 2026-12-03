"""Public, synthetic-data-only Streamlit demo."""
import streamlit as st
from marketing_ai.examples import EXAMPLES
from marketing_ai.service import execute
from marketing_ai.reports import export_json, export_markdown

st.set_page_config(page_title="Marketing AI — public demo")
st.title("Digital Marketing AI Agents")
st.info("Synthetic examples only. No live research, API keys, or external AI calls.")
task = st.selectbox("Choose an agent", list(EXAMPLES))
st.json(EXAMPLES[task])
if st.button("Run sample analysis"):
    report = {"task": task, "evidence": execute(task, EXAMPLES[task])}
    st.json(report["evidence"])
    st.download_button("Download JSON", export_json(report), "sample.json", "application/json")
    st.download_button("Download Markdown", export_markdown(report), "sample.md", "text/markdown")
