from homeassistant.components.sensor import SensorDeviceClass

from .lynk_co_sensor import LynkCoSensor, diagnostic, updated_at


def create_sensors(coordinator, vin):
    return [
        updated_at(coordinator, vin, "Lynk & Co Last updated by car", "vehicle_record.updatedAt", enabled=True),
        LynkCoSensor(
            coordinator, vin, "Vehicle is running updated", "vehicle_shadow.bvs.engineStatusUpdatedAt",
            display_name="Engine status updated",
            device_class=SensorDeviceClass.TIMESTAMP, diagnostic=True, enabled=False,
        ),
        LynkCoSensor(
            coordinator, vin, "Vehicle Alarm Status", "vehicle_shadow.vls.alarmStatusData",
            display_name="Alarm status", icon="mdi:alarm-light",
        ),
        diagnostic(coordinator, vin, "Lynk & Co SRS Status", "vehicle_shadow.vrs.airbagStatus.srsStatus", enabled=True),
        updated_at(coordinator, vin, "Lynk & Co Airbag Status Updated At", "vehicle_shadow.vrs.airbagStatus.updatedAt"),
    ]
