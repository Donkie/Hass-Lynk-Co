"""Shared base for all Lynk & Co entities."""
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN

MISSING = object()
LEGACY_PREFIX = "Lynk & Co "


def get_path(data, path):
    """Walk a dotted path (list of keys) into nested dicts; MISSING if absent."""
    for key in path:
        if not isinstance(data, dict) or key not in data:
            return MISSING
        data = data[key]
    return data


class LynkCoEntity(CoordinatorEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, vin, name, data_path, unique_id=None, display_name=None):
        super().__init__(coordinator)
        self._vin = vin
        self._path = data_path.split(".") if data_path else []
        # unique_id is derived from the historical name; changing it would orphan existing entities.
        self._attr_unique_id = unique_id or f"{vin}_{name}"
        self._attr_name = display_name or name.removeprefix(LEGACY_PREFIX)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"lynk_co_{vin}")},
            manufacturer="Lynk & Co",
            model="01",
            name="Lynk & Co",
            serial_number=vin,
        )

    def _raw(self):
        return get_path(self.coordinator.data, self._path)

    @property
    def available(self):
        return super().available and self._raw() is not MISSING
