"""Local dashboard for official measurement artifacts; no fabricated scores."""
import json
import streamlit as st
st.title("OpenSSF and package adoption")
uploads=st.file_uploader("Official criticality JSON snapshots",type=["json"],accept_multiple_files=True)
rows=[]
for f in uploads:
    try:
        d=json.load(f)
        score=float(d["default_score"])
        if not 0<=score<=1: raise ValueError()
        rows.append({"snapshot":f.name,"score":score,**{k:v for k,v in d.get("legacy",{}).items() if isinstance(v,(int,float))}})
    except (ValueError,KeyError,TypeError,AttributeError):
        st.warning("Invalid measurement: "+f.name)
if rows:
    st.dataframe(rows)
    st.caption("Name snapshots with their measurement date; compare official scores, not simulated eligibility.")
    st.line_chart(sorted(rows,key=lambda r:r["snapshot"]),x="snapshot",y="score")
    st.metric("Target",0.4)
f=st.file_uploader("PyPI Stats downloads.json",type=["json"])
if f:
    try:
        d=json.load(f)["data"]
        st.json({k:int(d[k]) for k in ("last_day","last_week","last_month")})
        st.caption("Downloads are not unique users or dependent projects.")
    except (ValueError,KeyError,TypeError):
        st.warning("Invalid download snapshot")
