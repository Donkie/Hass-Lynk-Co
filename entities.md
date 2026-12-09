# Entities

All entities belong to one device per car, named **Lynk & Co**. Entity names below are shown after the device name
(e.g. "Lynk & Co Odometer"). Data paths refer to the `vehicle_record` / `vehicle_shadow` API responses.

Diagnostic entities that are disabled by default can be enabled from the device page. Existing installs
keep whatever entities they already had enabled.

## Lock & location

| Name | Unit | Type | Data path | Notes |
|---|---|---|---|---|
| Doors |  |  | `vehicle_shadow.vls.doorLocksStatus` | Lock/unlock the car. |
| Location |  |  | `vehicle_record.position` | GPS position (device tracker). |

## Binary sensors

| Name | Unit | Type | Data path | Notes |
|---|---|---|---|---|
| Bulb failure |  | problem | `vehicle_shadow.vms.bulbStatus` | On if any bulb reports a fault. Per-bulb details are in the hidden Bulb Status sensors. |
| Charger plugged in |  | plug | `vehicle_shadow.evs.chargerStatusData.chargerConnectionStatus` |  |
| Charging |  | battery_charging | `vehicle_shadow.evs.chargerStatusData.chargerState` |  |
| Driver door |  | door | `vehicle_shadow.vls.doorOpenStatusDriver` |  |
| Driver rear door |  | door | `vehicle_shadow.vls.doorOpenStatusDriverRear` |  |
| Driver rear seatbelt |  |  | `vehicle_shadow.vrs.seatBeltStatus.driverRear.fastened` |  |
| Driver rear window |  | window | `vehicle_shadow.vls.windowStatusDriverRear` |  |
| Driver seatbelt |  |  | `vehicle_shadow.vrs.seatBeltStatus.driver.fastened` |  |
| Driver window |  | window | `vehicle_shadow.vls.windowStatusDriver` |  |
| Hood |  | door | `vehicle_shadow.vls.engineHoodStatus` |  |
| Middle rear seatbelt |  |  | `vehicle_shadow.vrs.seatBeltStatus.midRear.fastened` |  |
| Passenger door |  | door | `vehicle_shadow.vls.doorOpenStatusPassenger` |  |
| Passenger rear door |  | door | `vehicle_shadow.vls.doorOpenStatusPassengerRear` |  |
| Passenger rear seatbelt |  |  | `vehicle_shadow.vrs.seatBeltStatus.passengerRear.fastened` |  |
| Passenger rear window |  | window | `vehicle_shadow.vls.windowStatusPassengerRear` |  |
| Passenger seatbelt |  |  | `vehicle_shadow.vrs.seatBeltStatus.passenger.fastened` |  |
| Passenger window |  | window | `vehicle_shadow.vls.windowStatusPassenger` |  |
| Pre climate active |  |  | `vehicle_record.climate.preClimateActive` |  |
| Service due |  | problem | `vehicle_record.maintenanceStatus.serviceWarningStatus` | On when the service warning is not normal. |
| Sunroof |  | window | `vehicle_shadow.vls.sunroofOpenStatus` |  |
| Tank flap |  | opening | `vehicle_shadow.vls.tankFlapStatus` |  |
| Trunk |  | door | `vehicle_shadow.vls.trunkOpenStatus` |  |
| Tyre pressure warning |  | problem | `vehicle_shadow.vrs.vehicleTyresStatus` | On if any tyre reports a pressure warning. The 01 reports warnings, not pressures. |
| Vehicle is running |  | running | `vehicle_shadow.bvs.engineStatus` |  |
| Washer fluid low |  | problem | `vehicle_record.maintenanceStatus.washerFluidLevelStatus` | On when the washer fluid level is low or very low. |

## Sensors

| Name | Unit | Type | Data path | Notes |
|---|---|---|---|---|
| Address |  |  | `vehicle_address` |  |
| Alarm status |  |  | `vehicle_shadow.vls.alarmStatusData` |  |
| Charge state |  |  | `vehicle_shadow.evs.chargerStatusData.chargerState` |  |
| Charger connection status |  |  | `vehicle_shadow.evs.chargerStatusData.chargerConnectionStatus` |  |
| Days To Service | d | duration | `vehicle_record.maintenanceStatus.daysToService` |  |
| Distance To Service | km | distance | `vehicle_record.maintenanceStatus.distanceToService` |  |
| Electric range | km | distance | `vehicle_record.electricStatus.distanceToEmptyOnBatteryOnly` |  |
| Engine Coolant Temperature | °C | temperature | `vehicle_record.maintenanceStatus.engineCoolantTemperature` |  |
| Engine Hours To Service | h | duration | `vehicle_record.maintenanceStatus.engineHoursToService` |  |
| Exterior temperature | °C | temperature | `vehicle_record.climate.exteriorTemp.temp` |  |
| Fuel avg consumption | L/100km |  | `vehicle_record.fuel.averageConsumption` |  |
| Fuel avg consumption latest cycle | L/100km |  | `vehicle_record.fuel.averageConsumptionLatestDrivingCycle` |  |
| Fuel Level | L | volume_storage | `vehicle_record.fuel.level` |  |
| Fuel range | km | distance | `vehicle_record.fuel.distanceToEmpty` |  |
| High-voltage battery | % | battery | `vehicle_record.electricStatus.chargeLevel` | Traction battery state of charge. |
| Interior Temperature | °C | temperature | `vehicle_record.climate.interiorTemp.temp` |  |
| Last trip average speed | km/h | speed | `vehicle_record.trip.avgSpeedLastDrivingCycle` |  |
| Odometer | km | distance | `vehicle_record.odometer.odometerKm` |  |
| Speed | km/h | speed | `vehicle_record.speed.speed` |  |
| Time until charged | min | duration | `vehicle_record.electricStatus.timeToFullyCharged` | Only has a value while charging; the car keeps a stale estimate otherwise. |
| Trip average speed | km/h | speed | `vehicle_record.trip.avgSpeed` |  |
| Trip meter 1 | km | distance | `vehicle_record.trip.tripMeter` |  |
| Trip meter 2 | km | distance | `vehicle_record.trip.tripMeter2` |  |

## Diagnostic (enabled by default)

| Name | Unit | Type | Data path | Notes |
|---|---|---|---|---|
| 12V Battery Voltage |  |  | `vehicle_record.battery.voltage` | Raw value from the car; unit unknown. |
| Engine Oil Level Status |  |  | `vehicle_record.maintenanceStatus.engineOilLevelStatus` |  |
| Engine Oil Pressure Status |  |  | `vehicle_record.maintenanceStatus.engineOilPressureStatus` |  |
| Last updated by car |  | timestamp | `vehicle_record.updatedAt` |  |
| Position is trusted |  |  | `vehicle_record.position.canBeTrusted` |  |
| SRS Status |  |  | `vehicle_shadow.vrs.airbagStatus.srsStatus` |  |

## Diagnostic (disabled by default)

| Name | Unit | Type | Data path | Notes |
|---|---|---|---|---|
| 12V Battery | % | battery | `vehicle_record.battery.chargeLevel` |  |
| 12V Battery Charge |  |  | `vehicle_record.battery.charge` |  |
| 12V Battery Energy level |  |  | `vehicle_record.battery.energyLevel` |  |
| 12V Battery Health |  |  | `vehicle_record.battery.health` |  |
| 12V Battery Power level |  |  | `vehicle_record.battery.powerLevel` |  |
| Address raw |  |  | `vehicle_address_raw` |  |
| Airbag Status Updated At |  | timestamp | `vehicle_shadow.vrs.airbagStatus.updatedAt` |  |
| Alarm Status Updated At |  | timestamp | `vehicle_shadow.vls.alarmStatusUpdatedAt` |  |
| Altitude | m | distance | `vehicle_record.position.altitude` |  |
| Bulb Status Day Running Any |  |  | `vehicle_shadow.vms.bulbStatus.dayRunningAny` |  |
| Bulb Status Fog Front Any |  |  | `vehicle_shadow.vms.bulbStatus.fogFrontAny` |  |
| Bulb Status Fog Rear Any |  |  | `vehicle_shadow.vms.bulbStatus.fogRearAny` |  |
| Bulb Status High Beam Any |  |  | `vehicle_shadow.vms.bulbStatus.highBeamAny` |  |
| Bulb Status High Beam Left |  |  | `vehicle_shadow.vms.bulbStatus.highBeamLeft` |  |
| Bulb Status High Beam Right |  |  | `vehicle_shadow.vms.bulbStatus.highBeamRight` |  |
| Bulb Status Left Turn Any |  |  | `vehicle_shadow.vms.bulbStatus.leftTurnAny` |  |
| Bulb Status Low Beam Any |  |  | `vehicle_shadow.vms.bulbStatus.lowBeamAny` |  |
| Bulb Status Low Beam Left |  |  | `vehicle_shadow.vms.bulbStatus.lowBeamLeft` |  |
| Bulb Status Low Beam Right |  |  | `vehicle_shadow.vms.bulbStatus.lowBeamRight` |  |
| Bulb Status Multiple |  |  | `vehicle_shadow.vms.bulbStatus.multiple` |  |
| Bulb Status Position Any |  |  | `vehicle_shadow.vms.bulbStatus.positionAny` |  |
| Bulb Status Right Turn Any |  |  | `vehicle_shadow.vms.bulbStatus.rightTurnAny` |  |
| Bulb Status Stop Any |  |  | `vehicle_shadow.vms.bulbStatus.stopAny` |  |
| Bulb Status Trailer El Failure |  |  | `vehicle_shadow.vms.bulbStatus.trailerElFailure` |  |
| Bulb Status Trailer Stop Any |  |  | `vehicle_shadow.vms.bulbStatus.trailerStopAny` |  |
| Bulb Status Trailer Turn Any |  |  | `vehicle_shadow.vms.bulbStatus.trailerTurnAny` |  |
| Bulb Status Trailer Turn Left Any |  |  | `vehicle_shadow.vms.bulbStatus.trailerTurnLeftAny` |  |
| Bulb Status Trailer Turn Right Any |  |  | `vehicle_shadow.vms.bulbStatus.trailerTurnRightAny` |  |
| Bulb Status Updated At |  | timestamp | `vehicle_shadow.vms.bulbStatus.updatedAt` |  |
| Central Locking Updated At |  | timestamp | `vehicle_shadow.vls.centralLockingUpdatedAt` |  |
| Charger Updated |  | timestamp | `vehicle_shadow.evs.chargerStatusData.updatedAt` |  |
| Climate Updated |  | timestamp | `vehicle_record.climate.vehicleUpdatedAt` |  |
| Door Engine Hood Status |  |  | `vehicle_shadow.vls.engineHoodStatus` |  |
| Door lock status |  |  | `vehicle_shadow.vls.doorLocksStatus` |  |
| Door Lock Status Driver |  |  | `vehicle_shadow.vls.doorLockStatusDriver` |  |
| Door Lock Status Driver Rear |  |  | `vehicle_shadow.vls.doorLockStatusDriverRear` |  |
| Door Lock Status Passenger |  |  | `vehicle_shadow.vls.doorLockStatusPassenger` |  |
| Door Lock Status Passenger Rear |  |  | `vehicle_shadow.vls.doorLockStatusPassengerRear` |  |
| Door lock Updated |  | timestamp | `vehicle_shadow.vls.doorLocksUpdatedAt` |  |
| Door Open Status Driver |  |  | `vehicle_shadow.vls.doorOpenStatusDriver` |  |
| Door Open Status Driver Rear |  |  | `vehicle_shadow.vls.doorOpenStatusDriverRear` |  |
| Door Open Status Passenger |  |  | `vehicle_shadow.vls.doorOpenStatusPassenger` |  |
| Door Open Status Passenger Rear |  |  | `vehicle_shadow.vls.doorOpenStatusPassengerRear` |  |
| Door Trunk Status |  |  | `vehicle_shadow.vls.trunkOpenStatus` |  |
| Driver front tyre pressure warning |  |  | `vehicle_shadow.vrs.vehicleTyresStatus.driverFrontTyre.pressure` |  |
| Driver Rear Seatbelt Status |  |  | `vehicle_shadow.vrs.seatBeltStatus.driverRear.fastened` |  |
| Driver rear tyre pressure warning |  |  | `vehicle_shadow.vrs.vehicleTyresStatus.driverRearTyre.pressure` |  |
| Driver Seatbelt Status |  |  | `vehicle_shadow.vrs.seatBeltStatus.driver.fastened` |  |
| Engine Hood Updated At |  | timestamp | `vehicle_shadow.vls.engineHoodUpdatedAt` |  |
| Engine status updated |  | timestamp | `vehicle_shadow.bvs.engineStatusUpdatedAt` |  |
| Exterior Temperature Quality |  |  | `vehicle_record.climate.exteriorTemp.Quality` |  |
| Exterior Temperature Unit |  |  | `vehicle_record.climate.exteriorTemp.Unit` |  |
| Fuel Level status |  |  | `vehicle_record.fuel.levelStatus` |  |
| Fuel Type |  |  | `vehicle_record.fuel.fuelType` |  |
| Fuel Updated |  | timestamp | `vehicle_record.fuel.vehicleUpdatedAt` |  |
| High-voltage battery updated |  | timestamp | `vehicle_record.electricStatus.vehicleUpdatedAt` |  |
| Interior Temperature Quality |  |  | `vehicle_record.climate.interiorTemp.Quality` |  |
| Interior Temperature Unit |  |  | `vehicle_record.climate.interiorTemp.Unit` |  |
| Latitude |  |  | `vehicle_record.position.latitude` |  |
| Longitude |  |  | `vehicle_record.position.longitude` |  |
| Maintenance Status Updated |  | timestamp | `vehicle_record.maintenanceStatus.vehicleUpdatedAt` |  |
| Mid Rear Seatbelt Status |  |  | `vehicle_shadow.vrs.seatBeltStatus.midRear.fastened` |  |
| Odometer miles | mi | distance | `vehicle_record.odometer.odometerMile` |  |
| Odometer Updated |  | timestamp | `vehicle_record.odometer.vehicleUpdatedAt` |  |
| Passenger front tyre pressure warning |  |  | `vehicle_shadow.vrs.vehicleTyresStatus.passengerFrontTyre.pressure` |  |
| Passenger Rear Seatbelt Status |  |  | `vehicle_shadow.vrs.seatBeltStatus.passengerRear.fastened` |  |
| Passenger rear tyre pressure warning |  |  | `vehicle_shadow.vrs.vehicleTyresStatus.passengerRearTyre.pressure` |  |
| Passenger Seatbelt Status |  |  | `vehicle_shadow.vrs.seatBeltStatus.passenger.fastened` |  |
| Position Updated |  | timestamp | `vehicle_record.position.vehicleUpdatedAt` |  |
| Seatbelt Status Updated At |  | timestamp | `vehicle_shadow.vrs.seatBeltStatus.updatedAt` |  |
| Service Warning Status |  |  | `vehicle_record.maintenanceStatus.serviceWarningStatus` |  |
| Speed Direction |  |  | `vehicle_record.speed.direction` |  |
| Speed Unit |  |  | `vehicle_record.speed.speedUnit` |  |
| Speed Updated |  | timestamp | `vehicle_record.speed.vehicleUpdatedAt` |  |
| Sunroof Updated At |  | timestamp | `vehicle_shadow.vls.sunroofUpdatedAt` |  |
| Tank Flap Status |  |  | `vehicle_shadow.vls.tankFlapStatus` |  |
| Tank Flap Updated At |  | timestamp | `vehicle_shadow.vls.tankFlapUpdatedAt` |  |
| Trip Updated |  | timestamp | `vehicle_record.trip.vehicleUpdatedAt` |  |
| Trunk Open Updated At |  | timestamp | `vehicle_shadow.vls.trunkOpenUpdatedAt` |  |
| Tyres Status Updated At |  | timestamp | `vehicle_shadow.vrs.vehicleTyresStatus.updatedAt` |  |
| Washer Fluid Level Status |  |  | `vehicle_record.maintenanceStatus.washerFluidLevelStatus` |  |
| Window Status Driver |  |  | `vehicle_shadow.vls.windowStatusDriver` |  |
| Window Status Driver Rear |  |  | `vehicle_shadow.vls.windowStatusDriverRear` |  |
| Window Status Passenger |  |  | `vehicle_shadow.vls.windowStatusPassenger` |  |
| Window Status Passenger Rear |  |  | `vehicle_shadow.vls.windowStatusPassengerRear` |  |
| Window Status Sunroof |  |  | `vehicle_shadow.vls.sunroofOpenStatus` |  |
| Window Status Updated |  | timestamp | `vehicle_shadow.vls.windowStatusDriverUpdatedAt` |  |

