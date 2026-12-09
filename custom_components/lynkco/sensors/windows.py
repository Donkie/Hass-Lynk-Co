from .lynk_co_sensor import diagnostic, updated_at


def create_sensors(coordinator, vin):
    sensors = [
        diagnostic(coordinator, vin, "Lynk & Co Window Status Driver", "vehicle_shadow.vls.windowStatusDriver"),
        diagnostic(coordinator, vin, "Lynk & Co Window Status Driver Rear", "vehicle_shadow.vls.windowStatusDriverRear"),
        diagnostic(coordinator, vin, "Lynk & Co Window Status Passenger", "vehicle_shadow.vls.windowStatusPassenger"),
        diagnostic(coordinator, vin, "Lynk & Co Window Status Passenger Rear", "vehicle_shadow.vls.windowStatusPassengerRear"),
        diagnostic(coordinator, vin, "Lynk & Co Window Status Sunroof", "vehicle_shadow.vls.sunroofOpenStatus"),
        updated_at(coordinator, vin, "Lynk & Co Window Status Updated", "vehicle_shadow.vls.windowStatusDriverUpdatedAt"),
    ]
    return sensors
