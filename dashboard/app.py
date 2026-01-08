import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="HB-BIDS SIEM", layout="wide")

st.title("🛡️ HB-BIDS SIEM Dashboard")

alerts = requests.get("http://127.0.0.1:8000/alerts").json()
df = pd.DataFrame(alerts)

st.metric("Total Alerts", len(df))

if "severity" in df.columns:
    st.metric("High Severity", len(df[df["severity"] == "HIGH"]))
else:
    st.warning("Severity data not available yet.")

st.subheader("🚨 Active Alerts")
st.dataframe(df)
