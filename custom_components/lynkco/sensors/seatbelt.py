from .lynk_co_sensor import diagnostic, updated_at


def create_sensors(coordinator, vin):
    sensors = [
        diagnostic(coordinator, vin, "Lynk & Co Driver Seatbelt Status", "vehicle_shadow.vrs.seatBeltStatus.driver.fastened"),
        diagnostic(coordinator, vin, "Lynk & Co Driver Rear Seatbelt Status", "vehicle_shadow.vrs.seatBeltStatus.driverRear.fastened"),
        diagnostic(coordinator, vin, "Lynk & Co Passenger Seatbelt Status", "vehicle_shadow.vrs.seatBeltStatus.passenger.fastened"),
        diagnostic(coordinator, vin, "Lynk & Co Passenger Rear Seatbelt Status", "vehicle_shadow.vrs.seatBeltStatus.passengerRear.fastened"),
        diagnostic(coordinator, vin, "Lynk & Co Mid Rear Seatbelt Status", "vehicle_shadow.vrs.seatBeltStatus.midRear.fastened"),
        updated_at(coordinator, vin, "Lynk & Co Seatbelt Status Updated At", "vehicle_shadow.vrs.seatBeltStatus.updatedAt"),
    ]
    return sensors
