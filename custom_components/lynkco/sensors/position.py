from homeassistant.components.sensor import SensorDeviceClass
from homeassistant.const import UnitOfLength

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def create_sensors(coordinator, vin):
    return [
        LynkCoSensor(coordinator, vin, "Lynk & Co Address", "vehicle_address", icon="mdi:map-marker"),
        # Latitude/longitude are also on the device tracker.
        diagnostic(coordinator, vin, "Lynk & Co Latitude", "vehicle_record.position.latitude"),
        diagnostic(coordinator, vin, "Lynk & Co Longitude", "vehicle_record.position.longitude"),
        diagnostic(
            coordinator, vin, "Lynk & Co Altitude", "vehicle_record.position.altitude", UnitOfLength.METERS,
            device_class=SensorDeviceClass.DISTANCE,
        ),
        updated_at(coordinator, vin, "Lynk & Co Position Updated", "vehicle_record.position.vehicleUpdatedAt"),
        diagnostic(coordinator, vin, "Lynk & Co Address raw", "vehicle_address_raw"),
    ]
