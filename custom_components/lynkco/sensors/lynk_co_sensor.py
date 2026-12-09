from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.const import EntityCategory
from homeassistant.util import dt as dt_util

from ..entity import MISSING, LynkCoEntity


class LynkCoSensor(LynkCoEntity, SensorEntity):
    def __init__(
        self,
        coordinator,
        vin,
        name,
        data_path,
        unit_of_measurement=None,
        state_mapping=None,
        *,
        display_name=None,
        device_class=None,
        state_class=None,
        precision=None,
        diagnostic=False,
        enabled=True,
        icon=None,
        value_fn=None,
    ):
        super().__init__(coordinator, vin, name, data_path, display_name=display_name)
        self._state_mapping = state_mapping
        self._value_fn = value_fn
        self._attr_native_unit_of_measurement = unit_of_measurement
        self._attr_device_class = device_class
        self._attr_state_class = state_class
        self._attr_suggested_display_precision = precision
        self._attr_entity_registry_enabled_default = enabled
        if diagnostic:
            self._attr_entity_category = EntityCategory.DIAGNOSTIC
        if icon:
            self._attr_icon = icon

    @property
    def native_value(self):
        if self._value_fn:
            return self._value_fn(self.coordinator.data)
        data = self._raw()
        if data is MISSING:
            return None
        if self._state_mapping:
            return self._state_mapping.get(data, data)
        if self.device_class == SensorDeviceClass.TIMESTAMP:
            return dt_util.parse_datetime(data) if isinstance(data, str) else None
        return data


def updated_at(coordinator, vin, name, data_path, enabled=False):
    """Diagnostic 'last updated' timestamp sensor, hidden by default."""
    return LynkCoSensor(
        coordinator,
        vin,
        name,
        data_path,
        device_class=SensorDeviceClass.TIMESTAMP,
        diagnostic=True,
        enabled=enabled,
    )


def diagnostic(coordinator, vin, name, data_path, unit=None, **kwargs):
    """Raw-status sensor kept for automations, hidden by default on new installs."""
    kwargs.setdefault("enabled", False)
    return LynkCoSensor(coordinator, vin, name, data_path, unit, diagnostic=True, **kwargs)
