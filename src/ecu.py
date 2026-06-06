import can
import time

class ECU:
    def __init__(self, can_id, bus):
        self.can_id = can_id
        self.bus = bus
    
    def send(self, data):
        message = can.Message(arbitration_id=self.can_id, data=data, is_extended_id=False)
        
        self.bus.send(message)
