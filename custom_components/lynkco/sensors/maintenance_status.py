from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import UnitOfLength, UnitOfTemperature, UnitOfTime

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def create_sensors(coordinator, vin):
    return [
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Distance To Service", "vehicle_record.maintenanceStatus.distanceToService",
            UnitOfLength.KILOMETERS,
            device_class=SensorDeviceClass.DISTANCE,
            state_class=SensorStateClass.MEASUREMENT,
            icon="mdi:wrench-clock",
        ),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Days To Service", "vehicle_record.maintenanceStatus.daysToService",
            UnitOfTime.DAYS,
            device_class=SensorDeviceClass.DURATION,
            icon="mdi:wrench-clock",
        ),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Engine Hours To Service", "vehicle_record.maintenanceStatus.engineHoursToService",
            UnitOfTime.HOURS,
            device_class=SensorDeviceClass.DURATION,
            icon="mdi:wrench-clock",
        ),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Engine Coolant Temperature",
            "vehicle_record.maintenanceStatus.engineCoolantTemperature", UnitOfTemperature.CELSIUS,
            device_class=SensorDeviceClass.TEMPERATURE,
            state_class=SensorStateClass.MEASUREMENT,
        ),
        # Replaced by the "Service due" binary sensor.
        diagnostic(coordinator, vin, "Lynk & Co Service Warning Status", "vehicle_record.maintenanceStatus.serviceWarningStatus"),
        diagnostic(
            coordinator, vin, "Lynk & Co Engine Oil Level Status", "vehicle_record.maintenanceStatus.engineOilLevelStatus",
            enabled=True,
        ),
        diagnostic(
            coordinator, vin, "Lynk & Co Engine Oil Pressure Status", "vehicle_record.maintenanceStatus.engineOilPressureStatus",
            enabled=True,
        ),
        # Replaced by the "Washer fluid low" binary sensor.
        diagnostic(coordinator, vin, "Lynk & Co Washer Fluid Level Status", "vehicle_record.maintenanceStatus.washerFluidLevelStatus"),
        updated_at(coordinator, vin, "Lynk & Co Maintenance Status Updated", "vehicle_record.maintenanceStatus.vehicleUpdatedAt"),
    ]
