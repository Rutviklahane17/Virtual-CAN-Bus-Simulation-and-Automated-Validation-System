import can

class CANLogger:
    def __init__(self):
        self.bus = can.Bus(interface = "socketcan", channel = "vcan0")
    
    def receive(self):
        return self.bus.recv()

