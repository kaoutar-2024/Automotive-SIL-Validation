import streamlit as st
from model import classify
st.title("Offline SIL Validation")
v=st.slider("Fictional temperature", -30, 70, 25)
st.metric("Display state", classify(v))
st.caption("Educational display logic only")
