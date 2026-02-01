import streamlit as st
import pandas as pd
import os

st.set_page_config(layout="wide")

base_dir = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(base_dir, "data", "raw_logs.csv")

df = pd.read_csv(data_path)

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour


st.title("🔐 User Authentication Analytics Dashboard")


# ======================
# KPIs
# ======================
col1, col2, col3 = st.columns(3)

col1.metric("Total Logins", len(df))
col2.metric("Success Rate %", round(df["success"].mean()*100, 2))
col3.metric("Avg Attempts", round(df["attempt_number"].mean(), 2))


# ======================
# Filters
# ======================
device_filter = st.selectbox("Select Device", ["All"] + list(df["device"].unique()))

if device_filter != "All":
    df = df[df["device"] == device_filter]


# ======================
# Charts
# ======================
st.subheader("Device Distribution")
st.bar_chart(df["device"].value_counts())

st.subheader("Hourly Logins")
st.line_chart(df["hour"].value_counts().sort_index())

st.subheader("Success vs Failure")
st.bar_chart(df["success"].value_counts())

st.subheader("Top Failed Users")
failed = df[df["success"] == 0].groupby("user_id").size().sort_values(ascending=False).head(10)
st.bar_chart(failed)
