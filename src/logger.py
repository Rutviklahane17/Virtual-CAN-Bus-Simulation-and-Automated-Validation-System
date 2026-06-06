import csv
import os
import sys
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class CSVLogger:

    def __init__(self):

        self.file_path = os.path.join(BASE_DIR,"logs","logs.csv")

        if not os.path.exists(self.file_path):

            with open(self.file_path, "w", newline="") as f:

                writer = csv.writer(f)

                writer.writerow([
                    "timestamp",
                    "data",
                    "alerts"
                ])

    def log(self, data, alerts):
        
        with open(self.file_path, "a", newline="") as f:

            writer = csv.writer(f)
            ecu_name = data["ecu"]

            writer.writerow([datetime.now().isoformat(),json.dumps(data),"; ".join(alerts)])
