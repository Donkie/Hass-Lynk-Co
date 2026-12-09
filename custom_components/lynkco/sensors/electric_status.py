from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.const import PERCENTAGE, UnitOfLength, UnitOfTime

from ..entity import get_path
from .lynk_co_sensor import LynkCoSensor

CHARGER_STATE_PATH = "vehicle_shadow.evs.chargerStatusData.chargerState".split(".")
TIME_TO_CHARGED_PATH = "vehicle_record.electricStatus.timeToFullyCharged".split(".")


def _time_until_charged(data):
    # The car keeps reporting a stale estimate when not charging; only show it while charging.
    if get_path(data, CHARGER_STATE_PATH) != "CHARGER_STATE_CHARGN":
        return None
    value = get_path(data, TIME_TO_CHARGED_PATH)
    return value if isinstance(value, (int, float)) else None


def create_sensors(coordinator, vin):
    return [
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Battery Updated", "vehicle_record.electricStatus.vehicleUpdatedAt",
            display_name="High-voltage battery updated",
            device_class=SensorDeviceClass.TIMESTAMP, diagnostic=True, enabled=False,
        ),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Time until charged", "vehicle_record.electricStatus.timeToFullyCharged",
            UnitOfTime.MINUTES,
            device_class=SensorDeviceClass.DURATION,
            value_fn=_time_until_charged,
        ),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Battery", "vehicle_record.electricStatus.chargeLevel", PERCENTAGE,
            display_name="High-voltage battery",
            device_class=SensorDeviceClass.BATTERY,
            state_class=SensorStateClass.MEASUREMENT,
        ),
        LynkCoSensor(
            coordinator, vin, "Lynk & Co Battery distance",
            "vehicle_record.electricStatus.distanceToEmptyOnBatteryOnly", UnitOfLength.KILOMETERS,
            display_name="Electric range",
            device_class=SensorDeviceClass.DISTANCE,
            state_class=SensorStateClass.MEASUREMENT,
        ),
    ]
