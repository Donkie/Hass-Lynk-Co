from .lynk_co_sensor import diagnostic, updated_at

# These report a warning status (e.g. NO_WARNING), not a pressure. The "Tyre pressure warning"
# binary sensor summarises them.
TYRES = {
    "Driver Front": "driverFrontTyre",
    "Driver Rear": "driverRearTyre",
    "Passenger Front": "passengerFrontTyre",
    "Passenger Rear": "passengerRearTyre",
}


def create_sensors(coordinator, vin):
    return [
        diagnostic(
            coordinator, vin, f"Lynk & Co {label} Tyre Pressure",
            f"vehicle_shadow.vrs.vehicleTyresStatus.{key}.pressure",
            display_name=f"{label.capitalize()} tyre pressure warning",
        )
        for label, key in TYRES.items()
    ] + [
        updated_at(coordinator, vin, "Lynk & Co Tyres Status Updated At", "vehicle_shadow.vrs.vehicleTyresStatus.updatedAt"),
    ]
