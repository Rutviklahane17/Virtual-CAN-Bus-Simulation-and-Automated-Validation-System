class Validation:

    def validate(self, signal):

        alerts = []

        if signal["ecu"] == "engine":

            rpm = signal["rpm"]
            temp = signal["temperature"]

            if rpm > 3500:
                alerts.append(
                    f"HIGH RPM: {rpm}"
                )

            if temp > 100:
                alerts.append(
                    f"HIGH ENGINE TEMP: {temp}"
                )

        elif signal["ecu"] == "vehicle":

            speed = signal["speed"]
            throttle = signal["throttle"]

            if speed > 120:
                alerts.append(
                    f"OVERSPEED: {speed}"
                )

            if throttle > 95:
                alerts.append(
                    f"HIGH THROTTLE: {throttle}"
                )

        elif signal["ecu"] == "battery":

            soc = signal["soc"]
            voltage = signal["voltage"]
            temp = signal["temperature"]

            if soc < 25:
                alerts.append(
                    f"LOW BATTERY SOC: {soc}%"
                )

            if temp > 45:
                alerts.append(
                    f"HIGH BATTERY TEMP: {temp}"
                )

            if voltage < 350:
                alerts.append(
                    f"LOW BATTERY VOLTAGE: {voltage}"
                )

        return alerts
