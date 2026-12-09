from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import UnitOfLength, UnitOfSpeed

from .lynk_co_sensor import LynkCoSensor, updated_at


def _speed(coordinator, vin, name, data_path, display_name):
    return LynkCoSensor(
        coordinator, vin, name, data_path, UnitOfSpeed.KILOMETERS_PER_HOUR,
        display_name=display_name,
        device_class=SensorDeviceClass.SPEED,
        state_class=SensorStateClass.MEASUREMENT,
    )


def _meter(coordinator, vin, name, data_path, display_name):
    return LynkCoSensor(
        coordinator, vin, name, data_path, UnitOfLength.KILOMETERS,
        display_name=display_name,
        device_class=SensorDeviceClass.DISTANCE,
        state_class=SensorStateClass.TOTAL_INCREASING,
        precision=1,
    )


def create_sensors(coordinator, vin):
    return [
        _speed(coordinator, vin, "Lynk & Co Trip Average Speed", "vehicle_record.trip.avgSpeed", "Trip average speed"),
        _speed(
            coordinator, vin, "Lynk & Co Trip Average Speed Last Cycle",
            "vehicle_record.trip.avgSpeedLastDrivingCycle", "Last trip average speed",
        ),
        _meter(coordinator, vin, "Lynk & Co Trip Meter", "vehicle_record.trip.tripMeter", "Trip meter 1"),
        _meter(coordinator, vin, "Lynk & Co Trip Meter2", "vehicle_record.trip.tripMeter2", "Trip meter 2"),
        updated_at(coordinator, vin, "Lynk & Co Trip Updated", "vehicle_record.trip.vehicleUpdatedAt"),
    ]
