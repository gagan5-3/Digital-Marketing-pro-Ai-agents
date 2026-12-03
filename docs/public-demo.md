# Public demo deployment

The public demo uses only bundled synthetic examples and exposes no provider selection, credentials, arbitrary JSON or live website fetching.

1. Sign in at https://share.streamlit.io/ and connect GitHub.
2. Create an app from gagan5-3/Digital-Marketing-pro-Ai-agents, branch main, entrypoint public_demo.py.
3. Select Python 3.12 if offered. No secrets are required.
4. Deploy, run a sample, and check both report downloads.
5. Add the actual app URL to README only after verifying it.

Local check: `python -m pip install -r requirements.txt` then `streamlit run public_demo.py`.
The separate dashboard.py remains intended for local or authenticated use.
