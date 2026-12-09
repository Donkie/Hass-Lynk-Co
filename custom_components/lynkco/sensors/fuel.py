from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import UnitOfLength, UnitOfVolume

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def _consumption(coordinator, vin, name, data_path):
    return LynkCoSensor(
        coordinator, vin, name, data_path, "L/100km",
        state_class=SensorStateClass.MEASUREMENT, precision=1, icon="mdi:gas-station",
    )


def create_sensors(coordinator, vin):
    return [
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Fuel Level", "vehicle_record.fuel.level", UnitOfVolume.LITERS,
            device_class=SensorDeviceClass.VOLUME_STORAGE,
            state_class=SensorStateClass.MEASUREMENT,
            precision=1,
        ),
        updated_at(coordinator, vin, "Lynk & Co Fuel Updated", "vehicle_record.fuel.vehicleUpdatedAt"),
        diagnostic(coordinator, vin, "Lynk & Co Fuel Level status", "vehicle_record.fuel.levelStatus"),
        diagnostic(coordinator, vin, "Lynk & Co Fuel Type", "vehicle_record.fuel.fuelType"),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Fuel distance", "vehicle_record.fuel.distanceToEmpty", UnitOfLength.KILOMETERS,
            display_name="Fuel range",
            device_class=SensorDeviceClass.DISTANCE,
            state_class=SensorStateClass.MEASUREMENT,
        ),
        _consumption(coordinator, vin, "Lynk & Co Fuel avg consumption", "vehicle_record.fuel.averageConsumption"),
        _consumption(
            coordinator, vin, "Lynk & Co Fuel avg consumption latest cycle",
            "vehicle_record.fuel.averageConsumptionLatestDrivingCycle",
        ),
        # Replaced by the "Tank flap" binary sensor.
        diagnostic(coordinator, vin, "Lynk & Co Tank Flap Status", "vehicle_shadow.vls.tankFlapStatus"),
    ]
