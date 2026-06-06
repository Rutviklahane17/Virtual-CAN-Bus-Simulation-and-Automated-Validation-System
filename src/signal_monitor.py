from can_logger import CANLogger
from decoding import SignalDecoder
from validate import Validation
from logger import CSVLogger

logger = CANLogger()

decoder = SignalDecoder()

validator = Validation()

csv_logger = CSVLogger()

print("Monitoring CAN Bus")

message_count = 0
while message_count < 100:

    msg = logger.receive()

    decoded_msg = decoder.decode(msg)

    if decoded_msg:

        print(decoded_msg)
        
        alerts = validator.validate(decoded_msg)
        
        # Save to CSV file
        csv_logger.log(decoded_msg, alerts)
        
        for alert in alerts:
            print(f"[Warning] {alert}")
        message_count+=1

print("Monitoring complete")
