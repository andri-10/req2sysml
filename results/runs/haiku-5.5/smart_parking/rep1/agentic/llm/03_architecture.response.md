```json
{
  "system_name": "SmartCarParkSystem",
  "description": "The SmartCarParkSystem manages a multi-level car park. Space sensors detect occupancy per parking space, and an occupancy controller aggregates these states into free-space counts per level. Level displays show the counts at each level entrance, and a mobile app service gives drivers the same counts before they arrive. A plate camera reads licence plates of vehicles entering and leaving. An access controller uses the occupancy counts and season-ticket status from the city payment platform to command an entry barrier, which stays closed when the car park is full unless the vehicle holds a valid season ticket. A parking session manager computes each vehicle's parking duration on departure and transmits it to the city payment platform, and a plate data retention manager deletes plate data 24 hours after departure unless payment is outstanding.",
  "boundary": [
    "INSIDE: SpaceSensor, OccupancyController, LevelDisplay, PlateCamera, AccessController, EntryBarrier, MobileAppService, ParkingSessionManager, PlateDataRetentionManager",
    "OUTSIDE: DriverDevice (driver's smartphone running the app), CityPaymentPlatform (city payment and season-ticket platform), vehicles and drivers, the physical car park structure"
  ],
  "components": [
    {
      "name": "SpaceSensor",
      "usage_name": "spaceSensor",
      "description": "Per-space occupancy sensor that detects whether a vehicle occupies its parking space and reports the state. Must operate between -20 °C and 50 °C.",
      "parent": null,
      "ports": [
        {"name": "occupancyOut", "port_type": "SensorReadingPort", "direction": "out", "items": ["OccupancyState"]}
      ],
      "attributes": [
        {"name": "operatingTempMin", "type": "Real", "value": -20, "unit": "°C", "source_requirement": "REQ-009"},
        {"name": "operatingTempMax", "type": "Real", "value": 50, "unit": "°C", "source_requirement": "REQ-009"}
      ],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "OccupancyController",
      "usage_name": "occupancyController",
      "description": "Aggregates per-space occupancy states into free-space counts per level and car park total, and distributes the counts to displays, the access controller and the mobile app service.",
      "parent": null,
      "ports": [
        {"name": "sensorIn", "port_type": "SensorReadingPort", "direction": "in", "items": ["OccupancyState"]},
        {"name": "displayOut", "port_type": "OccupancyDataPort", "direction": "out", "items": ["OccupancyCount"]},
        {"name": "accessOut", "port_type": "OccupancyDataPort", "direction": "out", "items": ["OccupancyCount"]},
        {"name": "appOut", "port_type": "OccupancyDataPort", "direction": "out", "items": ["OccupancyCount"]}
      ],
      "attributes": [
        {"name": "maxUpdateDelay", "type": "DurationValue", "value": 5, "unit": "s", "source_requirement": "REQ-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LevelDisplay",
      "usage_name": "levelDisplay",
      "description": "Display mounted at the entrance of each level showing the number of free spaces on that level.",
      "parent": null,
      "ports": [
        {"name": "displayIn", "port_type": "OccupancyDataPort", "direction": "in", "items": ["OccupancyCount"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "PlateCamera",
      "usage_name": "plateCamera",
      "description": "Camera with licence plate recognition at the car park entrance and exit that reads the plate of each passing vehicle.",
      "parent": null,
      "ports": [
        {"name": "plateOut", "port_type": "PlateReadPort", "direction": "out", "items": ["PlateRead"]}
      ],
      "attributes": [
        {"name": "minRecognitionRate", "type": "Real", "value": 98, "unit": "percent", "source_requirement": "REQ-008"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AccessController",
      "usage_name": "accessController",
      "description": "Decides whether the entry barrier opens. Keeps it closed when the car park is full unless the plate belongs to a valid season ticket. Emits vehicle entry and exit events.",
      "parent": null,
      "ports": [
        {"name": "plateIn", "port_type": "PlateReadPort", "direction": "in", "items": ["PlateRead"]},
        {"name": "occupancyIn", "port_type": "OccupancyDataPort", "direction": "in", "items": ["OccupancyCount"]},
        {"name": "seasonIn", "port_type": "SeasonTicketPort", "direction": "in", "items": ["SeasonTicketStatus"]},
        {"name": "barrierOut", "port_type": "BarrierCommandPort", "direction": "out", "items": ["BarrierCommand"]},
        {"name": "eventsOut", "port_type": "VehicleEventPort", "direction": "out", "items": ["VehicleEvent"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EntryBarrier",
      "usage_name": "entryBarrier",
      "description": "Physical barrier at the car park entry that opens or stays closed according to the access controller command.",
      "parent": null,
      "ports": [
        {"name": "commandIn", "port_type": "BarrierCommandPort", "direction": "in", "items": ["BarrierCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "MobileAppService",
      "usage_name": "mobileAppService",
      "description": "Back-end service that provides current free-space counts to the driver's mobile app before arrival.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "OccupancyDataPort", "direction": "in", "items": ["OccupancyCount"]},
        {"name": "driverOut", "port_type": "DriverAppPort", "direction": "out", "items": ["OccupancyCount"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ParkingSessionManager",
      "usage_name": "parkingSessionManager",
      "description": "Tracks entry and exit of each vehicle, computes its parking duration on departure and transmits the duration to the city payment platform. Forwards departure records to the retention manager.",
      "parent": null,
      "ports": [
        {"name": "eventsIn", "port_type": "VehicleEventPort", "direction": "in", "items": ["VehicleEvent"]},
        {"name": "paymentOut", "port_type": "PaymentPort", "direction": "out", "items": ["ParkingDuration"]},
        {"name": "departureOut", "port_type": "VehicleEventPort", "direction": "out", "items": ["VehicleEvent"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PlateDataRetentionManager",
      "usage_name": "plateDataRetentionManager",
      "description": "Holds licence plate data after departure and deletes it 24 hours after departure unless payment is outstanding.",
      "parent": null,
      "ports": [
        {"name": "eventsIn", "port_type": "VehicleEventPort", "direction": "in", "items": ["VehicleEvent"]},
        {"name": "statusIn", "port_type": "PaymentStatusPort", "direction": "in", "items": ["PaymentStatus"]}
      ],
      "attributes": [
        {"name": "retentionPeriod", "type": "DurationValue", "value": 24, "unit": "hours", "source_requirement": "REQ-010"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DriverDevice",
      "usage_name": "driverDevice",
      "description": "Driver's smartphone running the car park mobile app. External to the system.",
      "parent": null,
      "ports": [
        {"name": "appIn", "port_type": "DriverAppPort", "direction": "in", "items": ["OccupancyCount"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "CityPaymentPlatform",
      "usage_name": "cityPaymentPlatform",
      "description": "City payment platform that receives parking durations, reports payment status and holds season-ticket validity. External to the system.",
      "parent": null,
      "ports": [
        {"name": "paymentIn", "port_type": "PaymentPort", "direction": "in", "items": ["ParkingDuration"]},
        {"name": "statusOut", "port_type": "PaymentStatusPort", "direction": "out", "items": ["PaymentStatus"]},
        {"name": "seasonOut", "port_type": "SeasonTicketPort", "direction": "out", "items": ["SeasonTicketStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "SensorReadingPort",
    "OccupancyDataPort",
    "PlateReadPort",
    "BarrierCommandPort",
    "SeasonTicketPort",
    "VehicleEventPort",
    "PaymentPort",
    "PaymentStatusPort",
    "DriverAppPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "sensorReadings", "source": "spaceSensor.occupancyOut", "target": "occupancyController.sensorIn", "interface": null, "description": "Per-space occupancy states to the occupancy controller."},
    {"name": "displayFeed", "source": "occupancyController.displayOut", "target": "levelDisplay.displayIn", "interface": null, "description": "Free-space count per level to the level display."},
    {"name": "accessOccupancyFeed", "source": "occupancyController.accessOut", "target": "accessController.occupancyIn", "interface": null, "description": "Free-space counts used for the car-park-full decision."},
    {"name": "appOccupancyFeed", "source": "occupancyController.appOut", "target": "mobileAppService.occupancyIn", "interface": null, "description": "Free-space counts for the mobile app service."},
    {"name": "plateReads", "source": "plateCamera.plateOut", "target": "accessController.plateIn", "interface": null, "description": "Recognised licence plates of entering and leaving vehicles."},
    {"name": "barrierCommand", "source": "accessController.barrierOut", "target": "entryBarrier.commandIn", "interface": null, "description": "Open or keep-closed command for the entry barrier."},
    {"name": "vehicleEvents", "source": "accessController.eventsOut", "target": "parkingSessionManager.eventsIn", "interface": null, "description": "Vehicle entry and exit events with plate identifier."},
    {"name": "durationTransmission", "source": "parkingSessionManager.paymentOut", "target": "cityPaymentPlatform.paymentIn", "interface": null, "description": "Parking duration of a departing vehicle to the city payment platform."},
    {"name": "departureRecords", "source": "parkingSessionManager.departureOut", "target": "plateDataRetentionManager.eventsIn", "interface": null, "description": "Departure records starting the 24-hour retention timer."},
    {"name": "paymentStatusFeed", "source": "cityPaymentPlatform.statusOut", "target": "plateDataRetentionManager.statusIn", "interface": null, "description": "Payment status used to decide whether deletion is blocked."},
    {"name": "seasonTicketCheck", "source": "cityPaymentPlatform.seasonOut", "target": "accessController.seasonIn", "interface": null, "description": "Season-ticket validity for a given plate."},
    {"name": "driverOccupancyView", "source": "mobileAppService.driverOut", "target": "driverDevice.appIn", "interface": null, "description": "Free-space counts shown to the driver before arrival."}
  ],
  "allocations": [
    {"requirement_id": "REQ-001", "components": ["spaceSensor"], "rationale": "Each space sensor detects occupancy of its own parking space."},
    {"requirement_id": "REQ-002", "components": ["levelDisplay"], "rationale": "The level display shows the free-space count of its level; the count itself is computed by the occupancy controller."},
    {"requirement_id": "REQ-003", "components": ["plateCamera"], "rationale": "The plate camera reads licence plates of vehicles entering and leaving."},
    {"requirement_id": "REQ-004", "components": ["accessController", "entryBarrier"], "rationale": "Shared: the access controller decides on season-ticket and full-car-park status, and the entry barrier physically remains closed on command."},
    {"requirement_id": "REQ-005", "components": ["mobileAppService"], "rationale": "The mobile app service provides current free-space counts to drivers before arrival."},
    {"requirement_id": "REQ-006", "components": ["parkingSessionManager"], "rationale": "The session manager computes parking duration at departure and transmits it to the city payment platform."},
    {"requirement_id": "REQ-007", "components": ["occupancyController"], "rationale": "The occupancy controller aggregates and distributes state changes and bounds the update delay to 5 s."},
    {"requirement_id": "REQ-008", "components": ["plateCamera"], "rationale": "Recognition accuracy is a property of the plate camera."},
    {"requirement_id": "REQ-009", "components": ["spaceSensor"], "rationale": "The environmental operating range applies to the space sensors."},
    {"requirement_id": "REQ-010", "components": ["plateDataRetentionManager"], "rationale": "The retention manager enforces 24-hour deletion of plate data unless payment is outstanding."}
  ],
  "verifications": [
    {"name": "verifySpaceDetection", "requirement_ids": ["REQ-001"], "method": "test", "description": "Park and remove test vehicles in each space type and confirm that each sensor reports the correct occupancy state."},
    {"name": "verifyLevelDisplayCounts", "requirement_ids": ["REQ-002"], "method": "demonstration", "description": "Compare the free-space count shown on each level display with the actual number of free spaces on that level."},
    {"name": "verifyPlateCapture", "requirement_ids": ["REQ-003"], "method": "test", "description": "Drive test vehicles through entry and exit and confirm that every passage produces a plate read."},
    {"name": "verifyBarrierControl", "requirement_ids": ["REQ-004"], "method": "test", "description": "Simulate full and not-full car park states with and without valid season tickets and confirm the barrier response."},
    {"name": "verifyAppOccupancy", "requirement_ids": ["REQ-005"], "method": "demonstration", "description": "From a driver device before arrival, confirm that the app shows the current free-space count."},
    {"name": "verifyDurationTransmission", "requirement_ids": ["REQ-006"], "method": "test", "description": "Check that the transmitted duration equals the time between entry and exit for each test vehicle."},
    {"name": "verifyUpdateLatency", "requirement_ids": ["REQ-007"], "method": "test", "description": "Toggle space states and measure the time until the displayed count changes; it must be no more than 5 s."},
    {"name": "verifyPlateRecognitionRate", "requirement_ids": ["REQ-008"], "method": "test", "description": "Run a daylight field trial with a statistically significant number of passages and confirm at least 98 percent correct reads."},
    {"name": "verifySensorTemperature", "requirement_ids": ["REQ-009"], "method": "test", "description": "Operate sensors in an environmental chamber at -20 °C and 50 °C and confirm correct function."},
    {"name": "verifyPlateRetention", "requirement_ids": ["REQ-010"], "method": "inspection", "description": "Inspect the retention configuration and deletion logic, and check by analysis that deletion happens 24 hours after departure unless payment is outstanding."}
  ],
  "assumptions": [
    "Season-ticket validity is held and checked by the city payment platform, and the access controller queries it per plate.",
    "Payment status (outstanding or settled) is reported by the city payment platform for each departed vehicle.",
    "Only the entry barrier is required by the requirements; no exit barrier is modelled.",
    "The plate camera covers both entry and exit passages, and departure is detected from its plate reads.",
    "The car park is full when the total free-space count is zero.",
    "Each level has one level display at its entrance.",
    "The mobile app is served by a back-end MobileAppService, and the driver's device is external.",
    "Occupancy counts are computed per level from per-space sensor states, and the controller is a single logical node.",
    "Plate data is held only by the access controller and session manager until deletion, and is not transmitted outside the system except as the parking duration.",
    "Communication links between sensors, controllers, displays and the payment platform are available and their latency is included in the 5 s update budget.",
    "Daylight is defined by the test environment as the time between sunrise and sunset under natural light.",
    "Requirements do not specify sensor technology, camera technology or communication protocols, so these are left open."
  ]
}
```