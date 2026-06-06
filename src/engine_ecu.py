
import random

from ecu import ECU

class EngineECU(ECU):
    def __init__(self, bus):
        super().__init__(0x100, bus)
    def generate_message(self):
        rpm = random.randint(1000, 3500)
        temp = random.randint(70,100)
  
        rpm_high = rpm // 256
        rpm_low = rpm % 256
        
        data_engine=[rpm_high, rpm_low,temp]
        
        return data_engine
    
    def transmit(self):
        data = self.generate_message()
        self.send(data)
        return data


    
