from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import UnitOfSpeed

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def create_sensors(coordinator, vin):
    return [
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Speed", "vehicle_record.speed.speed", UnitOfSpeed.KILOMETERS_PER_HOUR,
            device_class=SensorDeviceClass.SPEED,
            state_class=SensorStateClass.MEASUREMENT,
        ),
        diagnostic(coordinator, vin, "Lynk & Co Speed Unit", "vehicle_record.speed.speedUnit"),
        diagnostic(coordinator, vin, "Lynk & Co Speed Direction", "vehicle_record.speed.direction"),
        updated_at(coordinator, vin, "Lynk & Co Speed Updated", "vehicle_record.speed.vehicleUpdatedAt"),
    ]
