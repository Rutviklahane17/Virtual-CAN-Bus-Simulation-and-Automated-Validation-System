import subprocess
import time
import os

print("Cleaning old logs")

if os.path.exists("logs/logs.csv"):
    os.remove("logs/logs.csv")

print("Starting Monitor")

monitor = subprocess.Popen(["python3", "src/signal_monitor.py"])

time.sleep(2)

print("Starting ECU Simulation")

sim = subprocess.Popen(["python3", "src/ecu_simulate.py"])

sim.wait()

print("Waiting for Monitor")

monitor.wait()

print("Running Pytest")

pytest_result = subprocess.run(
    "PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest tests/test_validator.py -v",
    shell=True
)

if pytest_result.returncode == 0:
    print("All Tests Passed")
else:
    print("Tests Failed")

print("Generating Report")

subprocess.run([
    "python3",
    "reports/generate_report.py"
])

print("Launching Dashboard")

#visualistion with matplotlib locally
''' 
subprocess.Popen([
    "python3",
    "dashboard/visualise.py"
])
'''

subprocess.Popen([
    "streamlit",
    "run",
    "dashboard/dashboard.py"
])

print("Project Complete")
