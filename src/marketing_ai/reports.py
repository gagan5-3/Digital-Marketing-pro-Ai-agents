"""Portable reports from supplied evidence."""
import json

def export_json(report):
    return json.dumps(report, ensure_ascii=False, indent=2)

def export_markdown(report):
    # Indented code avoids interpreting arbitrary input as Markdown markup.
    return "# Marketing research report\n\nEvidence-based analysis; verify recommendations before use.\n\n" + "\n".join("    " + line for line in export_json(report).splitlines()) + "\n"
