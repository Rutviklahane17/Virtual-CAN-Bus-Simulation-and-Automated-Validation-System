
import random

from ecu import ECU

class VehicleECU(ECU):
    def __init__(self, bus):
        super().__init__(0x200, bus)
        
    def generate_message(self):
        speed = random.randint(0,120)
        throttle = random.randint(0,100)
        
        data_vehicle = [speed, throttle]
        return data_vehicle
        
    def transmit(self):
      data = self.generate_message()
      self.send(data)
      return data
        
        



  
