class SignalDecoder:

    def decode(self, msg):

        if msg.arbitration_id == 0x100:

            rpm = msg.data[0] * 256 + msg.data[1]

            temperature = msg.data[2]

            return {
                "ecu": "engine",
                "rpm": rpm,
                "temperature": temperature
            }

        elif msg.arbitration_id == 0x200:

            speed = msg.data[0]

            throttle = msg.data[1]

            return {
                "ecu": "vehicle",
                "speed": speed,
                "throttle": throttle
            }
        elif msg.arbitration_id == 0x300:

            soc = msg.data[0]

            voltage = (msg.data[1] * 256+ msg.data[2])
    

            temperature = msg.data[3]

            return {
                "ecu": "battery",
                "soc": soc,
                "voltage": voltage,
                "temperature": temperature
            }

        return None
