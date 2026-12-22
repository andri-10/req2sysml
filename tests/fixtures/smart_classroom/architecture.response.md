```json
{
  "system_name": "SmartClassroomSystem",
  "description": "The SmartClassroomSystem is a room-level control system for a teaching space. It detects occupancy, controls lighting according to occupancy and daylight, regulates temperature and CO2-driven ventilation, records student attendance from ID cards and forwards it to the campus identity management service, and supports lecturer control of the projector through a lectern panel. A room edge controller aggregates room state, distributes facility-manager configuration, and keeps lighting control running locally when the campus network is unavailable. The architecture uses separate, single-purpose components so that each requirement maps to a clear owner.",
  "boundary": [
    "Inside: presence sensor array, environment sensor unit (daylight, temperature, CO2), lighting controller, HVAC controller, ventilation controller, attendance reader, attendance manager, lectern control panel, projector controller, room configuration service, room edge controller",
    "Outside: physical luminaires, HVAC plant, ventilation fans or dampers, projector hardware, student ID cards, lecturer and student users, facility manager users, campus identity management service, campus network",
    "The boundary includes the command ports that drive the external actuators, but not the actuators themselves",
    "The facility manager reaches the system through the remote interface of the room configuration service, which is authenticated"
  ],
  "components": [
    {
      "name": "PresenceSensorArray",
      "usage_name": "presenceSensorArray",
      "description": "Array of presence sensors in the classroom that determines whether the room is occupied and publishes the occupancy state.",
      "parent": null,
      "ports": [
        {"name": "occupancyOut", "port_type": "OccupancyPort", "direction": "out", "items": ["OccupancyState"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnvironmentSensorUnit",
      "usage_name": "environmentSensorUnit",
      "description": "Measures daylight level, room temperature and CO2 concentration and publishes the readings to consumers.",
      "parent": null,
      "ports": [
        {"name": "readingOut", "port_type": "EnvironmentReadingPort", "direction": "out", "items": ["EnvironmentReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LightingController",
      "usage_name": "lightingController",
      "description": "Switches lights on at occupancy, off after 10 minutes of vacancy, and adjusts intensity from the daylight reading. It runs its logic locally so basic lighting continues without the campus network.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "OccupancyPort", "direction": "in", "items": ["OccupancyState"]},
        {"name": "daylightIn", "port_type": "EnvironmentReadingPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "lightCmdOut", "port_type": "LightCommandPort", "direction": "out", "items": ["LightCommand"]}
      ],
      "attributes": [
        {"name": "unoccupiedTimeout", "type": "DurationValue", "value": "10", "unit": "minutes", "source_requirement": "SC-F02"},
        {"name": "occupancyResponseLimit", "type": "DurationValue", "value": "2", "unit": "seconds", "source_requirement": "SC-N01"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HvacController",
      "usage_name": "hvacController",
      "description": "Regulates room temperature to the configured set point by commanding the HVAC plant.",
      "parent": null,
      "ports": [
        {"name": "readingIn", "port_type": "EnvironmentReadingPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "setPointIn", "port_type": "ConfigPort", "direction": "in", "items": ["ConfigurationSet"]},
        {"name": "climateCmdOut", "port_type": "ClimateCommandPort", "direction": "out", "items": ["ClimateCommand"]}
      ],
      "attributes": [
        {"name": "temperatureTolerance", "type": "Real", "value": "1", "unit": "°C", "source_requirement": "SC-N02"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VentilationController",
      "usage_name": "ventilationController",
      "description": "Increases ventilation when the measured CO2 concentration exceeds the 1000 ppm threshold.",
      "parent": null,
      "ports": [
        {"name": "readingIn", "port_type": "EnvironmentReadingPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "ventCmdOut", "port_type": "VentilationCommandPort", "direction": "out", "items": ["VentilationCommand"]}
      ],
      "attributes": [
        {"name": "co2ThresholdPpm", "type": "Real", "value": "1000", "unit": "ppm", "source_requirement": "SC-F08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AttendanceReader",
      "usage_name": "attendanceReader",
      "description": "Reads student ID cards at the classroom entrance and emits attendance events.",
      "parent": null,
      "ports": [
        {"name": "cardOut", "port_type": "CardReadPort", "direction": "out", "items": ["AttendanceEvent"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AttendanceManager",
      "usage_name": "attendanceManager",
      "description": "Collects attendance events for the lecture, protects them in transit and at rest, and sends the records to the campus identity management service at the end of each lecture.",
      "parent": null,
      "ports": [
        {"name": "scanIn", "port_type": "CardReadPort", "direction": "in", "items": ["AttendanceEvent"]},
        {"name": "recordOut", "port_type": "AttendanceUploadPort", "direction": "out", "items": ["AttendanceRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LecternControlPanel",
      "usage_name": "lecternControlPanel",
      "description": "Lecturer-facing touch panel that starts the projector, selects the video input, and displays room status. It is designed for use without training.",
      "parent": null,
      "ports": [
        {"name": "projectorCmdOut", "port_type": "ProjectorCommandPort", "direction": "out", "items": ["ProjectorCommand"]},
        {"name": "statusIn", "port_type": "StatusPort", "direction": "in", "items": ["RoomStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ProjectorController",
      "usage_name": "projectorController",
      "description": "Executes projector power and video-input commands issued from the lectern panel.",
      "parent": null,
      "ports": [
        {"name": "projCmdIn", "port_type": "ProjectorCommandPort", "direction": "in", "items": ["ProjectorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RoomConfigurationService",
      "usage_name": "roomConfigurationService",
      "description": "Remote, authenticated service through which the facility manager configures schedules and set points, and which distributes the configuration to the room edge controller.",
      "parent": null,
      "ports": [
        {"name": "managerIn", "port_type": "ConfigPort", "direction": "in", "items": ["ConfigurationSet"]},
        {"name": "configOut", "port_type": "ConfigPort", "direction": "out", "items": ["ConfigurationSet"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RoomEdgeController",
      "usage_name": "roomEdgeController",
      "description": "Local room controller that aggregates occupancy and environment data, builds the room status, applies configuration to the controllers, and provides a single point for diagnostics and maintenance.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "OccupancyPort", "direction": "in", "items": ["OccupancyState"]},
        {"name": "readingIn", "port_type": "EnvironmentReadingPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "configIn", "port_type": "ConfigPort", "direction": "in", "items": ["ConfigurationSet"]},
        {"name": "setPointOut", "port_type": "ConfigPort", "direction": "out", "items": ["ConfigurationSet"]},
        {"name": "statusOut", "port_type": "StatusPort", "direction": "out", "items": ["RoomStatus"]}
      ],
      "attributes": [
        {"name": "availabilityTarget", "type": "Real", "value": "99.5", "unit": "%", "source_requirement": "SC-N06"}
      ],
      "multiplicity": null,
      "external": false
    }
  ],
  "port_types": [
    "OccupancyPort",
    "EnvironmentReadingPort",
    "LightCommandPort",
    "ClimateCommandPort",
    "VentilationCommandPort",
    "CardReadPort",
    "AttendanceUploadPort",
    "ProjectorCommandPort",
    "StatusPort",
    "ConfigPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "occupancyToLighting",
      "source": "presenceSensorArray.occupancyOut",
      "target": "lightingController.occupancyIn",
      "interface": null,
      "description": "Direct occupancy feed so lights respond within 2 seconds without depending on the edge controller."
    },
    {
      "name": "occupancyToEdge",
      "source": "presenceSensorArray.occupancyOut",
      "target": "roomEdgeController.occupancyIn",
      "interface": null,
      "description": "Occupancy feed used to build the room status shown on the lectern panel."
    },
    {
      "name": "daylightToLighting",
      "source": "environmentSensorUnit.readingOut",
      "target": "lightingController.daylightIn",
      "interface": null,
      "description": "Daylight level used for intensity adjustment."
    },
    {
      "name": "environmentToHvac",
      "source": "environmentSensorUnit.readingOut",
      "target": "hvacController.readingIn",
      "interface": null,
      "description": "Temperature reading used for set-point regulation."
    },
    {
      "name": "environmentToVentilation",
      "source": "environmentSensorUnit.readingOut",
      "target": "ventilationController.readingIn",
      "interface": null,
      "description": "CO2 reading used for the ventilation threshold check."
    },
    {
      "name": "environmentToEdge",
      "source": "environmentSensorUnit.readingOut",
      "target": "roomEdgeController.readingIn",
      "interface": null,
      "description": "Environment readings used for room status."
    },
    {
      "name": "cardToAttendance",
      "source": "attendanceReader.cardOut",
      "target": "attendanceManager.scanIn",
      "interface": null,
      "description": "Attendance events from card reads at the entrance."
    },
    {
      "name": "projectorCommand",
      "source": "lecternControlPanel.projectorCmdOut",
      "target": "projectorController.projCmdIn",
      "interface": null,
      "description": "Lecturer commands to start the projector and select the video input."
    },
    {
      "name": "statusToPanel",
      "source": "roomEdgeController.statusOut",
      "target": "lecternControlPanel.statusIn",
      "interface": null,
      "description": "Room status (occupancy, temperature, CO2) shown on the lectern panel."
    },
    {
      "name": "configToEdge",
      "source": "roomConfigurationService.configOut",
      "target": "roomEdgeController.configIn",
      "interface": null,
      "description": "Schedules and set points set by the facility manager."
    },
    {
      "name": "setPointToHvac",
      "source": "roomEdgeController.setPointOut",
      "target": "hvacController.setPointIn",
      "interface": null,
      "description": "Temperature set point distributed to the HVAC controller."
    }
  ],
  "allocations": [
    {
      "requirement_id": "SC-F01",
      "components": ["presenceSensorArray"],
      "rationale": "The presence sensor array is the only component that detects occupancy."
    },
    {
      "requirement_id": "SC-F02",
      "components": ["lightingController"],
      "rationale": "The lighting controller implements on/off switching and the 10-minute vacancy timer."
    },
    {
      "requirement_id": "SC-F03",
      "components": ["lightingController"],
      "rationale": "The lighting controller adjusts intensity using the daylight reading it receives."
    },
    {
      "requirement_id": "SC-F04",
      "components": ["hvacController"],
      "rationale": "The HVAC controller regulates temperature to the configured set point."
    },
    {
      "requirement_id": "SC-F05",
      "components": ["attendanceReader"],
      "rationale": "The attendance reader performs ID card reads at the entrance."
    },
    {
      "requirement_id": "SC-F06",
      "components": ["attendanceManager"],
      "rationale": "The attendance manager batches records per lecture and sends them to the identity service."
    },
    {
      "requirement_id": "SC-F07",
      "components": ["lecternControlPanel", "projectorController"],
      "rationale": "The panel is the lecturer's input point and the projector controller executes the command; the function is genuinely shared."
    },
    {
      "requirement_id": "SC-F08",
      "components": ["ventilationController", "environmentSensorUnit"],
      "rationale": "The environment sensor unit measures CO2 and the ventilation controller acts on the threshold; the function is genuinely shared."
    },
    {
      "requirement_id": "SC-F09",
      "components": ["lecternControlPanel", "roomEdgeController"],
      "rationale": "The room edge controller builds the room status and the lectern panel displays it."
    },
    {
      "requirement_id": "SC-F10",
      "components": ["roomConfigurationService"],
      "rationale": "The room configuration service provides remote configuration of schedules and set points."
    },
    {
      "requirement_id": "SC-N01",
      "components": ["lightingController"],
      "rationale": "The lighting controller receives occupancy directly and commands the lights, so the 2-second response limit applies to it."
    },
    {
      "requirement_id": "SC-N02",
      "components": ["hvacController"],
      "rationale": "The HVAC controller holds the set-point regulation that must stay within ±1 °C."
    },
    {
      "requirement_id": "SC-N03",
      "components": ["attendanceManager"],
      "rationale": "The attendance manager stores and transmits attendance records and is responsible for their encryption."
    },
    {
      "requirement_id": "SC-N04",
      "components": ["roomConfigurationService"],
      "rationale": "The room configuration service is the only entry point for configuration changes and enforces authentication."
    },
    {
      "requirement_id": "SC-N05",
      "components": ["lecternControlPanel"],
      "rationale": "Usability without training is a property of the lectern panel user interface."
    },
    {
      "requirement_id": "SC-N06",
      "components": ["roomEdgeController"],
      "rationale": "The room edge controller is the central coordinator whose availability determines the room availability target."
    },
    {
      "requirement_id": "SC-N07",
      "components": ["lightingController"],
      "rationale": "The lighting controller runs its control logic locally, with no dependency on the campus network."
    },
    {
      "requirement_id": "SC-N08",
      "components": ["roomEdgeController"],
      "rationale": "The room edge controller provides a single, modular point for diagnostics and maintenance."
    }
  ],
  "verifications": [
    {
      "name": "verifyOccupancyDetection",
      "requirement_ids": ["SC-F01"],
      "method": "test",
      "description": "Enter and leave the room with the sensors and confirm the published occupancy state changes correctly."
    },
    {
      "name": "verifyLightingSwitching",
      "requirement_ids": ["SC-F02", "SC-N01"],
      "method": "test",
      "description": "Trigger occupancy changes and confirm lights switch on immediately, switch off after 10 minutes of vacancy, and respond within 2 seconds."
    },
    {
      "name": "verifyDaylightDimming",
      "requirement_ids": ["SC-F03"],
      "method": "test",
      "description": "Vary the daylight input over its range and confirm the light intensity follows the measured level."
    },
    {
      "name": "verifyTemperatureRegulation",
      "requirement_ids": ["SC-F04", "SC-N02"],
      "method": "test",
      "description": "Set a set point, run a lecture-length temperature profile, and confirm the room stays within ±1 °C of the set point."
    },
    {
      "name": "verifyAttendanceCapture",
      "requirement_ids": ["SC-F05"],
      "method": "demonstration",
      "description": "Present student ID cards at the entrance and confirm each read produces one attendance event."
    },
    {
      "name": "verifyAttendanceUpload",
      "requirement_ids": ["SC-F06", "SC-N03"],
      "method": "test",
      "description": "End a lecture and confirm the records reach the identity service, and inspect that the data is encrypted in transit and at rest."
    },
    {
      "name": "verifyProjectorControl",
      "requirement_ids": ["SC-F07"],
      "method": "demonstration",
      "description": "From the lectern panel, start the projector and select each video input."
    },
    {
      "name": "verifyVentilationControl",
      "requirement_ids": ["SC-F08"],
      "method": "test",
      "description": "Raise the CO2 level above and below 1000 ppm and confirm ventilation increases only above the threshold."
    },
    {
      "name": "verifyRoomStatusDisplay",
      "requirement_ids": ["SC-F09"],
      "method": "demonstration",
      "description": "Observe the lectern panel and confirm occupancy, temperature and CO2 values match the room state."
    },
    {
      "name": "verifyRemoteConfiguration",
      "requirement_ids": ["SC-F10", "SC-N04"],
      "method": "test",
      "description": "Change schedules and set points remotely as an authenticated facility manager and confirm unauthenticated or unauthorised changes are rejected."
    },
    {
      "name": "verifyLecternUsability",
      "requirement_ids": ["SC-N05"],
      "method": "demonstration",
      "description": "Run a usability trial in which first-time lecturers start a lecture with the panel and no training."
    },
    {
      "name": "verifyAvailability",
      "requirement_ids": ["SC-N06"],
      "method": "analysis",
      "description": "Analyse component reliability and failover to show predicted availability of at least 99.5% during teaching hours, then confirm with operational monitoring."
    },
    {
      "name": "verifyOfflineLighting",
      "requirement_ids": ["SC-N07"],
      "method": "test",
      "description": "Disconnect the campus network and confirm occupancy-based lighting control keeps working."
    },
    {
      "name": "verifyMaintainability",
      "requirement_ids": ["SC-N08"],
      "method": "inspection",
      "description": "Review the component structure, interfaces and diagnostic provisions to confirm the system can be maintained with reasonable effort."
    }
  ],
  "assumptions": [
    "Each classroom has its own room edge controller and its own sensors and controllers; no sharing between rooms",
    "Presence sensors provide a binary occupancy state that is valid when the room is occupied",
    "Lighting is switched on or off, with intensity adjusted only by the daylight reading",
    "The 10-minute vacancy timer starts when the last occupancy is cleared and runs on the lighting controller",
    "Physical actuators (luminaires, HVAC plant, ventilation fans or dampers, projector hardware) are external and are driven through the controllers' command ports",
    "The CO2 threshold action is a binary increase in ventilation; the proportional control law is not specified",
    "Student ID cards are read by a contactless reader that yields a student identifier",
    "Attendance records are buffered locally during identity-service outages until the next successful transmission",
    "Encryption at rest and in transit uses standard protocols and key management that are managed by the campus, which is not specified here",
    "Facility manager authentication is delegated to the campus identity service",
    "Schedules are defined in the room configuration service and distributed to the room edge controller",
    "The room edge controller runs on a single device per room; redundancy is not specified and is assumed to be handled by the availability analysis",
    "Teaching hours and the times of day they apply are defined outside this architecture",
    "The usability target for SC-N05 is judged by a first-time-user trial and is not further quantified",
    "Maintainability (SC-N08) is addressed through modularity and diagnostics in the room edge controller and is verified by inspection"
  ]
}
```