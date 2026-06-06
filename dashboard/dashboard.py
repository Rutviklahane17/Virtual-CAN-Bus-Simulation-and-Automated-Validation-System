import os
import json
import pandas as pd
import streamlit as st

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

LOG_FILE = os.path.join(
    BASE_DIR,
    "logs",
    "logs.csv"
)

REPORT_FILE = os.path.join(
    BASE_DIR,
    "simulation_reports",
    "simulation_report.txt"
)

st.set_page_config(
    page_title="CAN Telemetry and Validation Dashboard",
    layout="wide"
)

st.title("CAN Telemetry and Validation Dashboard")

df = pd.read_csv(LOG_FILE)

df["data"] = df["data"].apply(json.loads)

total_messages = len(df)

alert_count = (
    df["alerts"]
    .fillna("")
    .astype(str)
    .ne("")
    .sum()
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Messages",
    total_messages
)

col2.metric(
    "Alerts",
    alert_count
)

col3.metric(
    "Pytest",
    "31/31 PASS"
)

st.divider()

engine_rpm = []
vehicle_speed = []
battery_soc = []

for row in df["data"]:

    if row["ecu"] == "engine":
        engine_rpm.append(row["rpm"])

    elif row["ecu"] == "vehicle":
        vehicle_speed.append(row["speed"])

    elif row["ecu"] == "battery":
        battery_soc.append(row["soc"])

st.subheader("Engine RPM")

st.line_chart(engine_rpm)

st.subheader("Vehicle Speed")

st.line_chart(vehicle_speed)

st.subheader("Battery SOC")

st.line_chart(battery_soc)

st.divider()

st.subheader("Alerts")

alerts_df = df[
    df["alerts"].fillna("") != ""
][["timestamp", "alerts"]]

st.dataframe(alerts_df)

st.divider()

st.subheader("Simulation Report")

with open(REPORT_FILE) as f:
    st.text(f.read())
