# Adoption and criticality

Download the criticality-result and pypi-downloads artifacts from the weekly GitHub Actions runs. Save each criticality JSON with its measurement date in the filename. Run:

    python -m pip install -e ".[dashboard]"
    streamlit run adoption_dashboard.py

Upload the official snapshots to compare scores and raw legacy metrics. No score is inferred from stars or downloads. The current measurement disables optional deps.dev data; investigate enabling it with authorized credentials and compare methodology before comparing scores. The official tool is authoritative. Do not generate artificial activity.

Review actual user feedback monthly, prioritize bugs and useful integrations, and record releases only when substantive changes ship. Public demo deployment requires the maintainer's hosting account; see public-demo.md.
