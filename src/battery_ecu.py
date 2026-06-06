import random

from ecu import ECU

class BatteryECU(ECU):

    def __init__(self, bus):

        super().__init__(0x300, bus)

    def generate_message(self):

        soc = random.randint(5,100)

        voltage = random.randint(350,420)

        temperature = random.randint(20,60)

        data_battery = [
            soc,
            voltage // 256,
            voltage % 256,
            temperature
        ]
        
        return data_battery

    def transmit(self):

        data = self.generate_message()

        self.send(data)

        return data
