from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import UnitOfLength

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def create_sensors(coordinator, vin):
    return [
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Odometer", "vehicle_record.odometer.odometerKm", UnitOfLength.KILOMETERS,
            device_class=SensorDeviceClass.DISTANCE,
            state_class=SensorStateClass.TOTAL_INCREASING,
        ),
        # Redundant: HA converts the km odometer to miles if the user's unit system asks for it.
        diagnostic(
            coordinator, vin, "Lynk & Co Odometer miles", "vehicle_record.odometer.odometerMile", UnitOfLength.MILES,
            device_class=SensorDeviceClass.DISTANCE,
        ),
        updated_at(coordinator, vin, "Lynk & Co Odometer Updated", "vehicle_record.odometer.vehicleUpdatedAt"),
    ]
