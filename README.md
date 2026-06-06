Virtual CAN Bus Simulation and Automated Validation System

Project Description

This project simulates communication between different vehicle ECUs using a Linux Virtual CAN network (SocketCAN).

The goal was to learn how CAN communication works without requiring actual CAN hardware. The project simulates CAN messages, decodes signals, validates data, logs information, runs automated tests, generates reports, and displays telemetry data on a dashboard.

⸻

What the Project Does

The project creates three virtual ECUs:

Engine ECU

* RPM
* Engine Temperature

Vehicle ECU

* Vehicle Speed
* Throttle Position

Battery ECU

* Battery State of Charge (SOC)
* Battery Voltage
* Battery Temperature

These ECUs continuously send CAN messages through a virtual CAN interface (vcan0).

The received messages are:

1. Decoded
2. Validated
3. Logged to a CSV file
4. Tested using Pytest
5. Summarized in a report
6. Displayed on a dashboard

⸻

Technologies Used

* Python
* Linux SocketCAN (vcan0)
* python-can
* Pandas
* Pytest
* Matplotlib
* Streamlit

⸻

Concepts Learned

CAN Communication

* CAN Frames
* Arbitration IDs
* Message Transmission and Reception
* Signal Encoding and Decoding

Python

* Object Oriented Programming
* Inheritance
* JSON Handling
* CSV Logging
* Subprocess Automation

Testing

* Unit Testing using Pytest
* Validation Rules
* Automated Test Execution

Data Analysis and Visualization

* Pandas DataFrames
* Matplotlib Graphs
* Streamlit Dashboard

Linux

* Virtual CAN Interface Creation
* SocketCAN Configuration

⸻

Project Workflow

Virtual CAN Network

↓

ECU Simulator

↓

CAN Messages

↓

Signal Monitor

↓

Signal Decoder

↓

Validator

↓

CSV Logger

↓

Pytest Tests

↓

Report Generator

↓

Telemetry Dashboard

⸻

How to Run

Install Dependencies

pip install -r requirements.txt

Create Virtual CAN Interface

sudo modprobe vcan
sudo ip link add dev vcan0 type vcan
sudo ip link set up vcan0

Run the Project

python3 run_project.py

Launch Dashboard

streamlit run dashboard/dashboard.py

⸻

Example Validation Rules

* High Engine Temperature
* High Battery Temperature
* Low Battery SOC
* High Throttle Position

Alerts are automatically logged and displayed in the dashboard.

⸻

Future Improvements

* Real-Time Dashboard Updates
* Additional ECUs
* Fault Injection Scenarios


⸻

What I Learned

This project helped me understand how CAN communication works in vehicles and basic understanding of how  engineers test, validate, and monitor vehicle data. It also improved my testing, and data visualization skills.
