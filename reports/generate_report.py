import os
import pandas as pd
import json

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

LOG_FILE = os.path.join( BASE_DIR, "logs","logs.csv")

REPORT_FILE = os.path.join( BASE_DIR,"simulation_reports","simulation_report.txt")


df = pd.read_csv(LOG_FILE)

df["data"] = df["data"].apply(json.loads)

engine_rpm = []
engine_temp = []

vehicle_speed = []

battery_soc = []
battery_voltage = []

alert_count = 0

for _, row in df.iterrows():

    data = row["data"]

    if row["alerts"]:
        alert_count += 1

    if data["ecu"] == "engine":

        engine_rpm.append(data["rpm"])
        engine_temp.append(data["temperature"])

    elif data["ecu"] == "vehicle":

        vehicle_speed.append(data["speed"])

    elif data["ecu"] == "battery":

        battery_soc.append(data["soc"])
        battery_voltage.append(data["voltage"])

with open(REPORT_FILE, "w") as report:

    report.write("CAN TEST AUTOMATION REPORT\n")
    report.write("***\n\n")

    report.write(
        f"Max RPM: {max(engine_rpm)}\n"
    )

    report.write(
        f"Max Engine Temp: {max(engine_temp)}\n"
    )

    report.write(
        f"Max Speed: {max(vehicle_speed)}\n"
    )

    report.write(
        f"Min Battery SOC: {min(battery_soc)}\n"
    )

    report.write(
        f"Max Battery Voltage: {max(battery_voltage)}\n"
    )

    report.write(
        f"Alerts Generated: {alert_count}\n"
    )

print("Report Generated")
