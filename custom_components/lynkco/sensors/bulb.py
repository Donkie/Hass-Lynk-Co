from .lynk_co_sensor import diagnostic, updated_at


def create_sensors(coordinator, vin):
    sensors = [
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Left Turn Any", "vehicle_shadow.vms.bulbStatus.leftTurnAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Right Turn Any", "vehicle_shadow.vms.bulbStatus.rightTurnAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Low Beam Any", "vehicle_shadow.vms.bulbStatus.lowBeamAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Low Beam Left", "vehicle_shadow.vms.bulbStatus.lowBeamLeft"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Low Beam Right", "vehicle_shadow.vms.bulbStatus.lowBeamRight"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status High Beam Any", "vehicle_shadow.vms.bulbStatus.highBeamAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status High Beam Left", "vehicle_shadow.vms.bulbStatus.highBeamLeft"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status High Beam Right", "vehicle_shadow.vms.bulbStatus.highBeamRight"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Fog Front Any", "vehicle_shadow.vms.bulbStatus.fogFrontAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Fog Rear Any", "vehicle_shadow.vms.bulbStatus.fogRearAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Stop Any", "vehicle_shadow.vms.bulbStatus.stopAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Position Any", "vehicle_shadow.vms.bulbStatus.positionAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Day Running Any", "vehicle_shadow.vms.bulbStatus.dayRunningAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Trailer Turn Any", "vehicle_shadow.vms.bulbStatus.trailerTurnAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Trailer Turn Left Any", "vehicle_shadow.vms.bulbStatus.trailerTurnLeftAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Trailer Turn Right Any", "vehicle_shadow.vms.bulbStatus.trailerTurnRightAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Trailer Stop Any", "vehicle_shadow.vms.bulbStatus.trailerStopAny"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Trailer El Failure", "vehicle_shadow.vms.bulbStatus.trailerElFailure"),
        diagnostic(coordinator, vin, "Lynk & Co Bulb Status Multiple", "vehicle_shadow.vms.bulbStatus.multiple"),
        updated_at(coordinator, vin, "Lynk & Co Bulb Status Updated At", "vehicle_shadow.vms.bulbStatus.updatedAt"),
    ]
    return sensors
