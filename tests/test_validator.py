import os
import sys
import pytest

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "../src"
        )
    )
)



from validate import Validation


validator = Validation()



# ENGINE TESTS


@pytest.mark.parametrize(
    "rpm,temp",
    [
        (1500, 80),
        (2500, 90),
        (3000, 95)
    ]
)
def test_normal_engine(rpm, temp):

    signal = {
        "ecu": "engine",
        "rpm": rpm,
        "temperature": temp
    }

    alerts = validator.validate(signal)

    assert alerts == []


@pytest.mark.parametrize(
    "rpm",
    [3600, 4000, 4500]
)
def test_high_rpm(rpm):

    signal = {
        "ecu": "engine",
        "rpm": rpm,
        "temperature": 90
    }

    alerts = validator.validate(signal)

    assert f"HIGH RPM: {rpm}" in alerts


@pytest.mark.parametrize(
    "temp",
    [101, 110, 120]
)
def test_high_engine_temperature(temp):

    signal = {
        "ecu": "engine",
        "rpm": 2500,
        "temperature": temp
    }

    alerts = validator.validate(signal)

    assert f"HIGH ENGINE TEMP: {temp}" in alerts



# VEHICLE TESTS


@pytest.mark.parametrize(
    "speed,throttle",
    [
        (40, 20),
        (60, 40),
        (100, 80)
    ]
)
def test_normal_vehicle(speed, throttle):

    signal = {
        "ecu": "vehicle",
        "speed": speed,
        "throttle": throttle
    }

    alerts = validator.validate(signal)

    assert alerts == []


@pytest.mark.parametrize(
    "speed",
    [130, 150, 180]
)
def test_overspeed(speed):

    signal = {
        "ecu": "vehicle",
        "speed": speed,
        "throttle": 50
    }

    alerts = validator.validate(signal)

    assert f"OVERSPEED: {speed}" in alerts


@pytest.mark.parametrize(
    "throttle",
    [96, 98, 100]
)
def test_high_throttle(throttle):

    signal = {
        "ecu": "vehicle",
        "speed": 60,
        "throttle": throttle
    }

    alerts = validator.validate(signal)

    assert f"HIGH THROTTLE: {throttle}" in alerts


# BATTERY TESTS

@pytest.mark.parametrize(
    "soc,voltage,temp",
    [
        (50, 380, 30),
        (75, 400, 35),
        (90, 420, 40)
    ]
)
def test_normal_battery(soc, voltage, temp):

    signal = {
        "ecu": "battery",
        "soc": soc,
        "voltage": voltage,
        "temperature": temp
    }

    alerts = validator.validate(signal)

    assert alerts == []


@pytest.mark.parametrize(
    "soc",
    [5, 10, 15, 20]
)
def test_low_battery_soc(soc):

    signal = {
        "ecu": "battery",
        "soc": soc,
        "voltage": 400,
        "temperature": 30
    }

    alerts = validator.validate(signal)

    assert f"LOW BATTERY SOC: {soc}%" in alerts


@pytest.mark.parametrize(
    "voltage",
    [300, 320, 340]
)
def test_low_battery_voltage(voltage):

    signal = {
        "ecu": "battery",
        "soc": 80,
        "voltage": voltage,
        "temperature": 30
    }

    alerts = validator.validate(signal)

    assert f"LOW BATTERY VOLTAGE: {voltage}" in alerts


@pytest.mark.parametrize(
    "temp",
    [46, 50, 60]
)
def test_high_battery_temperature(temp):

    signal = {
        "ecu": "battery",
        "soc": 80,
        "voltage": 400,
        "temperature": temp
    }

    alerts = validator.validate(signal)

    assert f"HIGH BATTERY TEMP: {temp}" in alerts
