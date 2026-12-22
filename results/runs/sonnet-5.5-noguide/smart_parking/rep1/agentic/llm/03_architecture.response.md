```json
{
  "system_name": "SmartCarParkSystem",
  "description": "A sensor-based car park management system. Each parking space has an occupancy sensor. An occupancy controller aggregates the sensor states into free-space counts per level, shows them on level-entrance displays and publishes them to a mobile app. Plate readers at the entry and exit lanes identify vehicles. An access controller keeps the entry barrier closed when the car park is full, unless the plate belongs to a valid season ticket. A session manager records parking sessions, sends each vehicle's parking duration to the external city payment platform on exit, and deletes plate data 24 hours after departure unless payment is outstanding.",
  "boundary": [
    "Inside: space occupancy sensors, occupancy controller, level displays, plate readers, entry barrier, access controller, session manager, mobile app.",
    "Outside (external): Driver (reads the mobile app, drives through the barrier), CityPaymentPlatform (receives parking durations and handles payment), vehicles."
  ],
  "components": [
    {
      "name": "SpaceOccupancySensor",
      "usage_name": "spaceSensor",
      "description": "Detects whether a vehicle occupies one parking space. One instance per space.",
      "parent": null,
      "ports": [
        {"name": "stateOut", "port_type": "SpaceStatePort", "direction": "out", "items": ["SpaceStateReport"]}
      ],
      "attributes": [
        {"name": "minOperatingTemperature", "type": "Real", "value": "-20", "unit": "°C", "source_requirement": "R-009"},
        {"name": "maxOperatingTemperature", "type": "Real", "value": "50", "unit": "°C", "source_requirement": "R-009"}
      ],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "OccupancyController",
      "usage_name": "occupancyController",
      "description": "Aggregates space states into free-space counts per level and total, and distributes them to the level displays, the mobile app and the access controller.",
      "parent": null,
      "ports": [
        {"name": "sensorIn", "port_type": "SpaceStatePort", "direction": "in", "items": ["SpaceStateReport"]},
        {"name": "levelCountsOut", "port_type": "FreeSpaceCountPort", "direction": "out", "items": ["LevelFreeSpaceCount"]},
        {"name": "appOut", "port_type": "FreeSpaceCountPort", "direction": "out", "items": ["LevelFreeSpaceCount"]},
        {"name": "fullStatusOut", "port_type": "FullStatusPort", "direction": "out", "items": ["CarParkFullStatus"]}
      ],
      "attributes": [
        {"name": "maxDisplayUpdateDelay", "type": "DurationValue", "value": "5", "unit": "s", "source_requirement": "R-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LevelDisplay",
      "usage_name": "levelDisplay",
      "description": "Display at the entrance of a level showing the number of free spaces on that level. One instance per level.",
      "parent": null,
      "ports": [
        {"name": "countsIn", "port_type": "FreeSpaceCountPort", "direction": "in", "items": ["LevelFreeSpaceCount"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "MobileApp",
      "usage_name": "mobileApp",
      "description": "Mobile application that lets drivers check the current number of free spaces before arriving.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "FreeSpaceCountPort", "direction": "in", "items": ["LevelFreeSpaceCount"]},
        {"name": "userPort", "port_type": "DriverInfoPort", "direction": "out", "items": ["FreeSpaceInfo"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PlateReader",
      "usage_name": "plateReader",
      "description": "Camera with plate recognition that reads the licence plate of each vehicle entering or leaving. One at the entry lane and one at the exit lane.",
      "parent": null,
      "ports": [
        {"name": "plateOut", "port_type": "PlateEventPort", "direction": "out", "items": ["PlateReadEvent"]}
      ],
      "attributes": [
        {"name": "minDaylightRecognitionRate", "type": "Real", "value": "98", "unit": "percent", "source_requirement": "R-008"}
      ],
      "multiplicity": "2",
      "external": false
    },
    {
      "name": "AccessController",
      "usage_name": "accessController",
      "description": "Decides whether the entry barrier opens. Keeps it closed when the car park is full unless the plate has a valid season ticket.",
      "parent": null,
      "ports": [
        {"name": "plateIn", "port_type": "PlateEventPort", "direction": "in", "items": ["PlateReadEvent"]},
        {"name": "fullStatusIn", "port_type": "FullStatusPort", "direction": "in", "items": ["CarParkFullStatus"]},
        {"name": "seasonQuery", "port_type": "SeasonTicketPort", "direction": "inout", "items": ["SeasonTicketQuery", "SeasonTicketResult"]},
        {"name": "barrierCmdOut", "port_type": "BarrierCommandPort", "direction": "out", "items": ["BarrierCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EntryBarrier",
      "usage_name": "entryBarrier",
      "description": "Physical barrier at the car park entry that opens or closes on command.",
      "parent": null,
      "ports": [
        {"name": "cmdIn", "port_type": "BarrierCommandPort", "direction": "in", "items": ["BarrierCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SessionManager",
      "usage_name": "sessionManager",
      "description": "Maintains parking sessions and the season ticket register from plate events. Computes parking duration, reports it to the city payment platform on exit, and deletes plate data 24 hours after departure unless payment is outstanding.",
      "parent": null,
      "ports": [
        {"name": "plateIn", "port_type": "PlateEventPort", "direction": "in", "items": ["PlateReadEvent"]},
        {"name": "seasonService", "port_type": "SeasonTicketPort", "direction": "inout", "items": ["SeasonTicketQuery", "SeasonTicketResult"]},
        {"name": "paymentOut", "port_type": "DurationReportPort", "direction": "out", "items": ["ParkingDurationReport"]}
      ],
      "attributes": [
        {"name": "plateDataRetention", "type": "DurationValue", "value": "24", "unit": "hours", "source_requirement": "R-010"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CityPaymentPlatform",
      "usage_name": "cityPaymentPlatform",
      "description": "External city platform that receives parking durations and handles payment.",
      "parent": null,
      "ports": [
        {"name": "durationIn", "port_type": "DurationReportPort", "direction": "in", "items": ["ParkingDurationReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Driver",
      "usage_name": "driver",
      "description": "External actor who checks free spaces in the app before arrival.",
      "parent": null,
      "ports": [
        {"name": "appIn", "port_type": "DriverInfoPort", "direction": "in", "items": ["FreeSpaceInfo"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "SpaceStatePort",
    "FreeSpaceCountPort",
    "FullStatusPort",
    "PlateEventPort",
    "SeasonTicketPort",
    "BarrierCommandPort",
    "DurationReportPort",
    "DriverInfoPort"
  ],
  "interfaces": [
    "SpaceStateInterface",
    "FreeSpaceCountInterface",
    "FullStatusInterface",
    "PlateEventInterface",
    "SeasonTicketInterface",
    "BarrierCommandInterface",
    "DurationReportInterface",
    "DriverInfoInterface"
  ],
  "connections": [
    {"name": "sensorToController", "source": "spaceSensor.stateOut", "target": "occupancyController.sensorIn", "interface": "SpaceStateInterface", "description": "Space state changes reach the occupancy controller."},
    {"name": "controllerToDisplay", "source": "occupancyController.levelCountsOut", "target": "levelDisplay.countsIn", "interface": "FreeSpaceCountInterface", "description": "Free-space count per level to the matching level display."},
    {"name": "controllerToApp", "source": "occupancyController.appOut", "target": "mobileApp.occupancyIn", "interface": "FreeSpaceCountInterface", "description": "Current free-space counts to the mobile app."},
    {"name": "controllerToAccess", "source": "occupancyController.fullStatusOut", "target": "accessController.fullStatusIn", "interface": "FullStatusInterface", "description": "Car park full/not-full status for the barrier decision."},
    {"name": "plateToAccess", "source": "plateReader.plateOut", "target": "accessController.plateIn", "interface": "PlateEventInterface", "description": "Plate reads for the barrier decision."},
    {"name": "plateToSession", "source": "plateReader.plateOut", "target": "sessionManager.plateIn", "interface": "PlateEventInterface", "description": "Entry and exit plate events for session tracking."},
    {"name": "accessToSession", "source": "accessController.seasonQuery", "target": "sessionManager.seasonService", "interface": "SeasonTicketInterface", "description": "Season ticket validity lookup by plate."},
    {"name": "accessToBarrier", "source": "accessController.barrierCmdOut", "target": "entryBarrier.cmdIn", "interface": "BarrierCommandInterface", "description": "Open or close command to the entry barrier."},
    {"name": "sessionToPayment", "source": "sessionManager.paymentOut", "target": "cityPaymentPlatform.durationIn", "interface": "DurationReportInterface", "description": "Parking duration sent on vehicle exit."},
    {"name": "appToDriver", "source": "mobileApp.userPort", "target": "driver.appIn", "interface": "DriverInfoInterface", "description": "Free-space information presented to the driver."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["spaceSensor"], "rationale": "The sensor detects occupancy of each space."},
    {"requirement_id": "R-002", "components": ["levelDisplay"], "rationale": "The display at each level entrance shows the free-space count."},
    {"requirement_id": "R-003", "components": ["plateReader"], "rationale": "Plate readers at entry and exit read the plates."},
    {"requirement_id": "R-004", "components": ["accessController", "entryBarrier"], "rationale": "The access controller decides, the barrier physically stays closed or opens."},
    {"requirement_id": "R-005", "components": ["mobileApp"], "rationale": "The app presents the current free-space count to drivers."},
    {"requirement_id": "R-006", "components": ["sessionManager"], "rationale": "The session manager computes the parking duration and sends it to the payment platform."},
    {"requirement_id": "R-007", "components": ["occupancyController", "levelDisplay"], "rationale": "The delay budget covers aggregation in the controller and refresh of the display, which are the shared path."},
    {"requirement_id": "R-008", "components": ["plateReader"], "rationale": "Recognition accuracy is a property of the plate reader."},
    {"requirement_id": "R-009", "components": ["spaceSensor"], "rationale": "The temperature range applies to the space sensors."},
    {"requirement_id": "R-010", "components": ["sessionManager"], "rationale": "The session manager holds the plate data and enforces retention."}
  ],
  "verifications": [
    {"name": "verifySpaceDetection", "requirement_ids": ["R-001"], "method": "test", "description": "Park and remove a vehicle in sample spaces and check that every sensor reports the correct state."},
    {"name": "verifyLevelDisplay", "requirement_ids": ["R-002"], "method": "demonstration", "description": "Change the occupancy of a level and check that its entrance display shows the correct free-space count."},
    {"name": "verifyPlateReading", "requirement_ids": ["R-003"], "method": "demonstration", "description": "Drive vehicles through the entry and exit lanes and check that a plate event is produced for each passage."},
    {"name": "verifyFullBarrierBehaviour", "requirement_ids": ["R-004"], "method": "test", "description": "With the car park full, check that the barrier stays closed for a non-season vehicle and opens for a valid season ticket plate."},
    {"name": "verifyMobileAppCount", "requirement_ids": ["R-005"], "method": "demonstration", "description": "Check that the mobile app shows the current free-space count from a remote location."},
    {"name": "verifyDurationTransmission", "requirement_ids": ["R-006"], "method": "test", "description": "Let a vehicle enter and leave and check that the platform receives the correct parking duration."},
    {"name": "verifyDisplayLatency", "requirement_ids": ["R-007"], "method": "test", "description": "Timestamp a space state change and the resulting display update, and check that the delay is at most 5 s."},
    {"name": "verifyPlateRecognitionRate", "requirement_ids": ["R-008"], "method": "test", "description": "Run a daylight passage campaign and check that at least 98 percent of plates are read correctly."},
    {"name": "verifySensorTemperatureRange", "requirement_ids": ["R-009"], "method": "test", "description": "Test sensors in a climatic chamber from -20 °C to 50 °C."},
    {"name": "verifyPlateDataDeletion", "requirement_ids": ["R-010"], "method": "test", "description": "Check that plate data is deleted 24 hours after departure, and kept when payment is outstanding."}
  ],
  "assumptions": [
    "The 'car park full' state is derived from the sum of free spaces over all levels being zero.",
    "Season tickets are linked to licence plates, so the plate reader identifies the ticket holder, and the season ticket register is held in the SessionManager.",
    "Only the entry has a barrier component. The requirements do not mention an exit barrier, so none is modelled.",
    "One plate reader at the entry lane and one at the exit lane (multiplicity 2).",
    "The mobile app gets its data from the OccupancyController through an unspecified backend or network link, which is not modelled separately.",
    "The parking duration is the time between the entry and exit plate events of the same plate.",
    "Payment itself and payment status are handled by the CityPaymentPlatform. The SessionManager is told when payment is outstanding, which determines whether plate data is retained.",
    "The 5 s update bound in R-007 also covers the mobile app figures, since it applies to 'displayed occupancy figures'.",
    "The 98 percent plate recognition rate applies to daylight only. No night-time target is defined.",
    "One sensor per space and one display per level, as the requirements state. The number of levels and spaces is not specified, hence the 1..* multiplicities."
  ]
}
```