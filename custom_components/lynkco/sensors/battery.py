from homeassistant.components.sensor import SensorDeviceClass
from homeassistant.const import PERCENTAGE

from .lynk_co_sensor import diagnostic


# The 01's backend reports 0/UNSPECIFIED for most 12V fields, so they're hidden by default.
def create_sensors(coordinator, vin):
    return [
        diagnostic(
            coordinator, vin, "Lynk & Co 12V Battery", "vehicle_record.battery.chargeLevel", PERCENTAGE,
            device_class=SensorDeviceClass.BATTERY,
        ),
        diagnostic(coordinator, vin, "Lynk & Co 12V Battery Charge", "vehicle_record.battery.charge"),
        diagnostic(coordinator, vin, "Lynk & Co 12V Battery Health", "vehicle_record.battery.health"),
        diagnostic(coordinator, vin, "Lynk & Co 12V Battery Power level", "vehicle_record.battery.powerLevel"),
        diagnostic(coordinator, vin, "Lynk & Co 12V Battery Energy level", "vehicle_record.battery.energyLevel"),
        # Unit unknown (reads e.g. 148), so left unitless.
        diagnostic(coordinator, vin, "Lynk & Co 12V Battery Voltage", "vehicle_record.battery.voltage", enabled=True),
    ]
