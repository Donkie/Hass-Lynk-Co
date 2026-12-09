from homeassistant.components.lock import LockEntity

from .const import COORDINATOR, DOMAIN
from .entity import MISSING, LynkCoEntity
from .remote_control_manager import lock_doors, unlock_doors

LOCKED_STATES = {"DOOR_LOCKS_STATUS_LOCKED", "DOOR_LOCKS_STATUS_SAFE_LOCKED"}


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id][COORDINATOR]
    vin = entry.data.get("vin")
    async_add_entities([LynkCoLock(coordinator, vin)])


class LynkCoLock(LynkCoEntity, LockEntity):
    def __init__(self, coordinator, vin):
        # Historical unique_id order is name_vin, kept so existing entities survive.
        super().__init__(
            coordinator, vin, "Lynk & Co Locks", "vehicle_shadow.vls.doorLocksStatus",
            unique_id=f"Lynk & Co Locks_{vin}", display_name="Doors",
        )

    @property
    def is_locked(self):
        value = self._raw()
        if value is MISSING or value is None:
            return None
        return value in LOCKED_STATES

    async def async_lock(self, **kwargs):
        await lock_doors(self.hass, self._vin)

    async def async_unlock(self, **kwargs):
        await unlock_doors(self.hass, self._vin)
