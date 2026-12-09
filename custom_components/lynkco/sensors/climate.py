from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import UnitOfTemperature

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def _temp(coordinator, vin, name, data_path):
    return LynkCoSensor(
        coordinator, vin, name, data_path, UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
        precision=1,
    )


def create_sensors(coordinator, vin):
    return [
        _temp(coordinator, vin, "Lynk & Co Interior Temperature", "vehicle_record.climate.interiorTemp.temp"),
        diagnostic(coordinator, vin, "Lynk & Co Interior Temperature Quality", "vehicle_record.climate.interiorTemp.Quality"),
        diagnostic(coordinator, vin, "Lynk & Co Interior Temperature Unit", "vehicle_record.climate.interiorTemp.Unit"),
        updated_at(coordinator, vin, "Lynk & Co Climate Updated", "vehicle_record.climate.vehicleUpdatedAt"),
        _temp(coordinator, vin, "Lynk & Co Exterior temperature", "vehicle_record.climate.exteriorTemp.temp"),
        diagnostic(coordinator, vin, "Lynk & Co Exterior Temperature Quality", "vehicle_record.climate.exteriorTemp.Quality"),
        diagnostic(coordinator, vin, "Lynk & Co Exterior Temperature Unit", "vehicle_record.climate.exteriorTemp.Unit"),
    ]
