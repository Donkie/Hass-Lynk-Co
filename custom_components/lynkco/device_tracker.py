from homeassistant.components.device_tracker import SourceType, TrackerEntity  # pyright: ignore[reportPrivateImportUsage]

from .const import COORDINATOR, DOMAIN
from .entity import MISSING, LynkCoEntity, get_path

LATITUDE = "vehicle_record.position.latitude".split(".")
LONGITUDE = "vehicle_record.position.longitude".split(".")


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id][COORDINATOR]
    vin = entry.data.get("vin")
    async_add_entities([LynkCoDeviceTracker(coordinator, vin)])


class LynkCoDeviceTracker(LynkCoEntity, TrackerEntity):
    _attr_source_type = SourceType.GPS

    def __init__(self, coordinator, vin):
        super().__init__(
            coordinator, vin, "Lynk & Co Vehicle Tracker", "vehicle_record.position", display_name="Location",
        )

    def _coord(self, path):
        value = get_path(self.coordinator.data, path)
        return None if value is MISSING else value

    @property
    def latitude(self):
        return self._coord(LATITUDE)

    @property
    def longitude(self):
        return self._coord(LONGITUDE)

    @property
    def available(self):
        return super().available and self.latitude is not None and self.longitude is not None
