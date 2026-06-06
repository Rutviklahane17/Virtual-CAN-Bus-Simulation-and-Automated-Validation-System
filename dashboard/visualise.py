import os
import pandas as pd
import matplotlib.pyplot as plt
import json

BASE_DIR = os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)
    )
)

LOG_FILE = os.path.join( BASE_DIR, "logs","logs.csv")

df = pd.read_csv(LOG_FILE)

df["data"] = df["data"].apply(json.loads)

engine_rpm = []
engine_temp = []

vehicle_speed = []
vehicle_throttle = []

battery_soc = []
battery_voltage = []
battery_temp = []

for row in df["data"]:

    ecu = row.get("ecu")

    if ecu == "engine":

        engine_rpm.append(row.get("rpm"))
        engine_temp.append(row.get("temperature"))

    elif ecu == "vehicle":

        vehicle_speed.append(row.get("speed"))
        vehicle_throttle.append(row.get("throttle"))

    elif ecu == "battery":

        battery_soc.append(row.get("soc"))
        battery_voltage.append(row.get("voltage"))
        battery_temp.append(row.get("temperature"))

fig, axs = plt.subplots(4, 2, figsize=(12, 12))

# Engine RPM
axs[0, 0].plot(engine_rpm)
axs[0, 0].set_title("Engine RPM")
axs[0, 0].grid(True)

# Engine Temperature
axs[0, 1].plot(engine_temp)
axs[0, 1].set_title("Engine Temperature")
axs[0, 1].grid(True)

# Vehicle Speed
axs[1, 0].plot(vehicle_speed)
axs[1, 0].set_title("Vehicle Speed")
axs[1, 0].grid(True)

# Vehicle Throttle
axs[1, 1].plot(vehicle_throttle)
axs[1, 1].set_title("Throttle Position")
axs[1, 1].grid(True)

# Battery SOC
axs[2, 0].plot(battery_soc)
axs[2, 0].set_title("Battery SOC")
axs[2, 0].grid(True)

# Battery Voltage
axs[2, 1].plot(battery_voltage)
axs[2, 1].set_title("Battery Voltage")
axs[2, 1].grid(True)

# Battery Temperature
axs[3, 0].plot(battery_temp)
axs[3, 0].set_title("Battery Temperature")
axs[3, 0].grid(True)

# Hide unused plot
axs[3, 1].axis("off")

plt.tight_layout()
plt.show()

print("\n SUMMARY \n")

print(
    f"Engine Samples: {len(engine_rpm)}"
)

print(
    f"Vehicle Samples: {len(vehicle_speed)}"
)

print(
    f"Battery Samples: {len(battery_soc)}"
)
