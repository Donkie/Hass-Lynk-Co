from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.const import EntityCategory

from .const import COORDINATOR, DOMAIN
from .entity import MISSING, LynkCoEntity

UNKNOWN_MARKERS = ("UNKNOWN", "UNSPECIFIED", "DO_NOT_USE", "NO_INFO")


def _known(value):
    return isinstance(value, str) and not any(m in value for m in UNKNOWN_MARKERS)


def is_open(value):
    """*_CLOSED -> off, anything else concrete (OPEN, AJAR, TILTED...) -> on."""
    return not value.endswith("CLOSED") if _known(value) else None


def not_equal(ok_value):
    """On (problem) when the status differs from its 'all good' value."""
    return lambda value: value != ok_value if _known(value) else None


def _any_problem(statuses, ok_value):
    known = [s for s in statuses if _known(s)]
    return any(s != ok_value for s in known) if known else None


def tyre_warning(value):
    # {"driverFrontTyre": {"pressure": "NO_WARNING", ...}, ..., "updatedAt": "..."}
    if not isinstance(value, dict):
        return None
    return _any_problem([t.get("pressure") for t in value.values() if isinstance(t, dict)], "NO_WARNING")


def bulb_failure(value):
    # {"leftTurnAny": "BULB_STATUS_NO_FAULT", ..., "updatedAt": "..."}
    if not isinstance(value, dict):
        return None
    statuses = [v for v in value.values() if isinstance(v, str) and v.startswith("BULB_STATUS")]
    return _any_problem(statuses, "BULB_STATUS_NO_FAULT")


def engine_running(value):
    return {"ENGINE_RUNNING": True, "ENGINE_OFF": False}.get(value)


CHARGER_PLUGGED = {
    "CHARGER_CONNECTION_CONNECTED_WITHOUT_POWER": True,
    "CHARGER_CONNECTION_POWER_AVAILABLE_BUT_NOT_ACTIVATED": True,
    "CHARGER_CONNECTION_CONNECTED_WITH_POWER": True,
    "CHARGER_CONNECTION_DISCONNECTED": False,
}


def charger_plugged(value):
    return CHARGER_PLUGGED.get(value)


def charging(value):
    return value == "CHARGER_STATE_CHARGN" if _known(value) else None


def washer_fluid_low(value):
    return "LOW" in value if _known(value) else None


VLS = "vehicle_shadow.vls"
DOOR = BinarySensorDeviceClass.DOOR
WINDOW = BinarySensorDeviceClass.WINDOW
PROBLEM = BinarySensorDeviceClass.PROBLEM


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id][COORDINATOR]
    vin = entry.data.get("vin")

    def sensor(name, path, is_on_fn=bool, device_class=None, icon=None, diagnostic=False):
        return LynkCoBinarySensor(coordinator, vin, name, path, is_on_fn, device_class, icon, diagnostic)

    async_add_entities(
        [
            sensor("Pre climate active", "vehicle_record.climate.preClimateActive", icon="mdi:air-conditioner"),
            sensor(
                "Vehicle is running", "vehicle_shadow.bvs.engineStatus", engine_running,
                BinarySensorDeviceClass.RUNNING, "mdi:engine",
            ),
            sensor("Lynk & Co Position is trusted", "vehicle_record.position.canBeTrusted", diagnostic=True),
            # Openings
            sensor("Driver door", f"{VLS}.doorOpenStatusDriver", is_open, DOOR),
            sensor("Driver rear door", f"{VLS}.doorOpenStatusDriverRear", is_open, DOOR),
            sensor("Passenger door", f"{VLS}.doorOpenStatusPassenger", is_open, DOOR),
            sensor("Passenger rear door", f"{VLS}.doorOpenStatusPassengerRear", is_open, DOOR),
            sensor("Trunk", f"{VLS}.trunkOpenStatus", is_open, DOOR, "mdi:car-back"),
            sensor("Hood", f"{VLS}.engineHoodStatus", is_open, DOOR, "mdi:car-lifted-pickup"),
            sensor("Tank flap", f"{VLS}.tankFlapStatus", is_open, BinarySensorDeviceClass.OPENING, "mdi:gas-station"),
            sensor("Driver window", f"{VLS}.windowStatusDriver", is_open, WINDOW),
            sensor("Driver rear window", f"{VLS}.windowStatusDriverRear", is_open, WINDOW),
            sensor("Passenger window", f"{VLS}.windowStatusPassenger", is_open, WINDOW),
            sensor("Passenger rear window", f"{VLS}.windowStatusPassengerRear", is_open, WINDOW),
            sensor("Sunroof", f"{VLS}.sunroofOpenStatus", is_open, WINDOW),
            # Seatbelts (on = fastened)
            sensor("Driver seatbelt", "vehicle_shadow.vrs.seatBeltStatus.driver.fastened", icon="mdi:seatbelt"),
            sensor("Passenger seatbelt", "vehicle_shadow.vrs.seatBeltStatus.passenger.fastened", icon="mdi:seatbelt"),
            sensor("Driver rear seatbelt", "vehicle_shadow.vrs.seatBeltStatus.driverRear.fastened", icon="mdi:seatbelt"),
            sensor("Middle rear seatbelt", "vehicle_shadow.vrs.seatBeltStatus.midRear.fastened", icon="mdi:seatbelt"),
            sensor(
                "Passenger rear seatbelt", "vehicle_shadow.vrs.seatBeltStatus.passengerRear.fastened", icon="mdi:seatbelt",
            ),
            # Charging
            sensor(
                "Charger plugged in", "vehicle_shadow.evs.chargerStatusData.chargerConnectionStatus",
                charger_plugged, BinarySensorDeviceClass.PLUG,
            ),
            sensor(
                "Charging", "vehicle_shadow.evs.chargerStatusData.chargerState",
                charging, BinarySensorDeviceClass.BATTERY_CHARGING,
            ),
            # Problems
            sensor(
                "Tyre pressure warning", "vehicle_shadow.vrs.vehicleTyresStatus",
                tyre_warning, PROBLEM, "mdi:car-tire-alert",
            ),
            sensor(
                "Bulb failure", "vehicle_shadow.vms.bulbStatus",
                bulb_failure, PROBLEM, "mdi:car-light-alert",
            ),
            sensor(
                "Washer fluid low", "vehicle_record.maintenanceStatus.washerFluidLevelStatus",
                washer_fluid_low, PROBLEM, "mdi:wiper-wash-alert",
            ),
            sensor(
                "Service due", "vehicle_record.maintenanceStatus.serviceWarningStatus",
                not_equal("SERVICE_WARNING_STATUS_NORMAL"), PROBLEM, "mdi:wrench-clock",
            ),
        ]
    )


class LynkCoBinarySensor(LynkCoEntity, BinarySensorEntity):
    def __init__(self, coordinator, vin, name, data_path, is_on_fn, device_class, icon, diagnostic):
        super().__init__(coordinator, vin, name, data_path)
        self._is_on_fn = is_on_fn
        self._attr_device_class = device_class
        if icon:
            self._attr_icon = icon
        if diagnostic:
            self._attr_entity_category = EntityCategory.DIAGNOSTIC

    @property
    def is_on(self):
        value = self._raw()
        if value is MISSING or value is None:
            return None
        return self._is_on_fn(value)
