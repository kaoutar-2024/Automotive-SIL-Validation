import json
import streamlit as st
from model import classify

st.set_page_config(page_title="SIL Verification Lab", layout="wide")
st.title("SIL Verification Lab")
st.caption("Educational display-only model — no vehicle connection")
cases = [(-20,"normal"),(0,"normal"),(29.99,"normal"),(30,"warm"),(60,"warm"),(-21,"invalid"),(61,"invalid"),(None,"invalid"),("30","invalid"),(True,"invalid")]
rows = [{"input":repr(v),"expected":e,"actual":classify(v),"passed":classify(v)==e} for v,e in cases]
a,b,c=st.columns(3)
a.metric("Scenarios",len(rows))
b.metric("Passed",sum(r["passed"] for r in rows))
c.metric("Failed",sum(not r["passed"] for r in rows))
st.subheader("Requirements verification")
st.dataframe(rows,use_container_width=True)
st.download_button("Export verification report",json.dumps(rows,indent=2),"verification.json","application/json")
st.subheader("Interactive display model")
v=st.slider("Fictional temperature",-30,70,25)
st.metric("Display state",classify(v))
