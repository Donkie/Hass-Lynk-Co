from .lynk_co_sensor import diagnostic, updated_at


def create_sensors(coordinator, vin):
    sensors = [
        diagnostic(coordinator, vin, "Lynk & Co Door lock status", "vehicle_shadow.vls.doorLocksStatus"),
        diagnostic(coordinator, vin, "Lynk & Co Door Trunk Status", "vehicle_shadow.vls.trunkOpenStatus"),
        diagnostic(coordinator, vin, "Lynk & Co Door Engine Hood Status", "vehicle_shadow.vls.engineHoodStatus"),
        updated_at(coordinator, vin, "Lynk & Co Door lock Updated", "vehicle_shadow.vls.doorLocksUpdatedAt"),
        diagnostic(coordinator, vin, "Lynk & Co Door Open Status Driver", "vehicle_shadow.vls.doorOpenStatusDriver"),
        diagnostic(coordinator, vin, "Lynk & Co Door Open Status Driver Rear", "vehicle_shadow.vls.doorOpenStatusDriverRear"),
        diagnostic(coordinator, vin, "Lynk & Co Door Open Status Passenger", "vehicle_shadow.vls.doorOpenStatusPassenger"),
        diagnostic(coordinator, vin, "Lynk & Co Door Open Status Passenger Rear", "vehicle_shadow.vls.doorOpenStatusPassengerRear"),
        diagnostic(coordinator, vin, "Lynk & Co Door Lock Status Driver", "vehicle_shadow.vls.doorLockStatusDriver"),
        diagnostic(coordinator, vin, "Lynk & Co Door Lock Status Driver Rear", "vehicle_shadow.vls.doorLockStatusDriverRear"),
        diagnostic(coordinator, vin, "Lynk & Co Door Lock Status Passenger", "vehicle_shadow.vls.doorLockStatusPassenger"),
        diagnostic(coordinator, vin, "Lynk & Co Door Lock Status Passenger Rear", "vehicle_shadow.vls.doorLockStatusPassengerRear"),
        updated_at(coordinator, vin, "Lynk & Co Central Locking Updated At", "vehicle_shadow.vls.centralLockingUpdatedAt"),
        updated_at(coordinator, vin, "Lynk & Co Sunroof Updated At", "vehicle_shadow.vls.sunroofUpdatedAt"),
        updated_at(coordinator, vin, "Lynk & Co Tank Flap Updated At", "vehicle_shadow.vls.tankFlapUpdatedAt"),
        updated_at(coordinator, vin, "Lynk & Co Alarm Status Updated At", "vehicle_shadow.vls.alarmStatusUpdatedAt"),
        updated_at(coordinator, vin, "Lynk & Co Trunk Open Updated At", "vehicle_shadow.vls.trunkOpenUpdatedAt"),
        updated_at(coordinator, vin, "Lynk & Co Engine Hood Updated At", "vehicle_shadow.vls.engineHoodUpdatedAt"),
    ]
    return sensors
