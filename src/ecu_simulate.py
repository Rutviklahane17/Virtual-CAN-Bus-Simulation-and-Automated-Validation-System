import can
import time

from battery_ecu import BatteryECU
from engine_ecu import EngineECU
from vehicle_ecu import VehicleECU


bus = can.Bus(interface="socketcan", channel="vcan0")

battery = BatteryECU(bus)
engine = EngineECU(bus)
vehicle = VehicleECU(bus)



print("Vehicle Network Started")

for i in range(100):

    engine_data = engine.transmit()

    vehicle_data = vehicle.transmit()
   
    battery_data = battery.transmit()

    print(
        f"Engine={engine_data} "
        f"Vehicle={vehicle_data}"
        f"Battery={battery_data}"
    )

    time.sleep(0.1)
print("simulation complete")
