```json
{
  "system_name": "SmartClassroomSystem",
  "description": "SmartClassroomSystem is a room-level automation system for one classroom. Local sensors and a dedicated lighting controller handle occupancy-based and daylight-adaptive lighting, so basic lighting control keeps working without the campus network. A climate controller regulates temperature and CO2-driven ventilation. A card reader and attendance recorder capture student attendance and forward it, encrypted, to the campus identity management service after each lecture. A lectern control panel lets the lecturer start the projector, select the video input and see the room status. A configuration gateway gives authenticated facility managers remote access to schedules and set points and distributes them to the local controllers.",
  "boundary": [
    "Inside: occupancy sensors, daylight sensor, luminaires with dimming drivers, lighting controller, temperature/CO2 sensor unit, climate controller, HVAC/ventilation actuation interface, ID card reader, attendance recorder, lectern control panel, configuration gateway.",
    "Outside (external actors/systems): FacilityManager, Lecturer, Student, CampusIdentityService (campus identity management service), Projector (existing AV equipment controlled by the system).",
    "Outside: the campus network and the internal workings of the building HVAC plant and the projector hardware; only their command interfaces are in scope."
  ],
  "components": [
    {
      "name": "OccupancySensor", "usage_name": "occupancySensor",
      "description": "Presence sensor(s) that detect whether people are in the classroom and report occupancy readings.",
      "parent": null,
      "ports": [
        {"name": "occupancyOut", "port_type": "OccupancyPort", "direction": "out", "items": ["OccupancyReading"]}
      ],
      "attributes": [],
      "multiplicity": "1..*", "external": false
    },
    {
      "name": "DaylightSensor", "usage_name": "daylightSensor",
      "description": "Measures the daylight level (illuminance) in the classroom.",
      "parent": null,
      "ports": [
        {"name": "daylightOut", "port_type": "DaylightPort", "direction": "out", "items": ["DaylightReading"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "Luminaire", "usage_name": "luminaires",
      "description": "Dimmable luminaires with drivers that switch on/off and set intensity on command.",
      "parent": null,
      "ports": [
        {"name": "lightingCmdIn", "port_type": "LightingCommandPort", "direction": "in", "items": ["LightingCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*", "external": false
    },
    {
      "name": "LightingController", "usage_name": "lightingController",
      "description": "Local controller that switches the lights on when the room becomes occupied, off after the unoccupied delay, and adjusts intensity to the daylight level. It runs autonomously without campus connectivity and caches the last received configuration.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "OccupancyPort", "direction": "in", "items": ["OccupancyReading"]},
        {"name": "daylightIn", "port_type": "DaylightPort", "direction": "in", "items": ["DaylightReading"]},
        {"name": "lightingCmdOut", "port_type": "LightingCommandPort", "direction": "out", "items": ["LightingCommand"]},
        {"name": "configIn", "port_type": "ConfigurationPort", "direction": "in", "items": ["ConfigurationData"]},
        {"name": "statusOut", "port_type": "RoomStatusPort", "direction": "out", "items": ["OccupancyStatus"]}
      ],
      "attributes": [
        {"name": "unoccupiedDelay", "type": "DurationValue", "value": "10", "unit": "min", "source_requirement": "SC-F02"},
        {"name": "maxLightingResponseTime", "type": "DurationValue", "value": "2", "unit": "s", "source_requirement": "SC-N01"},
        {"name": "availabilityTarget", "type": "Real", "value": "99.5", "unit": "%", "source_requirement": "SC-N06"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "EnvironmentSensorUnit", "usage_name": "environmentSensor",
      "description": "Measures room air temperature and CO2 concentration.",
      "parent": null,
      "ports": [
        {"name": "environmentOut", "port_type": "EnvironmentPort", "direction": "out", "items": ["EnvironmentReading"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "ClimateController", "usage_name": "climateController",
      "description": "Regulates room temperature to the configured set point (within tolerance during lectures) and increases ventilation when CO2 exceeds the threshold.",
      "parent": null,
      "ports": [
        {"name": "environmentIn", "port_type": "EnvironmentPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "hvacCmdOut", "port_type": "HvacCommandPort", "direction": "out", "items": ["HvacCommand"]},
        {"name": "configIn", "port_type": "ConfigurationPort", "direction": "in", "items": ["ConfigurationData"]},
        {"name": "statusOut", "port_type": "RoomStatusPort", "direction": "out", "items": ["ClimateStatus"]}
      ],
      "attributes": [
        {"name": "temperatureSetPoint", "type": "Real", "value": null, "unit": "°C", "source_requirement": "SC-F04"},
        {"name": "temperatureTolerance", "type": "Real", "value": "1", "unit": "°C", "source_requirement": "SC-N02"},
        {"name": "co2VentilationThreshold", "type": "Real", "value": "1000", "unit": "ppm", "source_requirement": "SC-F08"},
        {"name": "availabilityTarget", "type": "Real", "value": "99.5", "unit": "%", "source_requirement": "SC-N06"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "HvacActuatorInterface", "usage_name": "hvacUnit",
      "description": "Actuation interface to the heating/cooling and ventilation equipment serving the classroom.",
      "parent": null,
      "ports": [
        {"name": "hvacCmdIn", "port_type": "HvacCommandPort", "direction": "in", "items": ["HvacCommand"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "IdCardReader", "usage_name": "cardReader",
      "description": "Reads student ID cards presented at the classroom entrance.",
      "parent": null,
      "ports": [
        {"name": "cardPresentationIn", "port_type": "CardPresentationPort", "direction": "in", "items": ["IdCardCredential"]},
        {"name": "cardReadOut", "port_type": "CardReadPort", "direction": "out", "items": ["CardRead"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "AttendanceRecorder", "usage_name": "attendanceRecorder",
      "description": "Builds attendance records per lecture from card reads, stores them encrypted at rest, and sends them encrypted to the campus identity management service at the end of each lecture, buffering if the network is down.",
      "parent": null,
      "ports": [
        {"name": "cardReadIn", "port_type": "CardReadPort", "direction": "in", "items": ["CardRead"]},
        {"name": "configIn", "port_type": "ConfigurationPort", "direction": "in", "items": ["ConfigurationData"]},
        {"name": "attendanceOut", "port_type": "AttendanceUploadPort", "direction": "out", "items": ["AttendanceRecordBatch"]}
      ],
      "attributes": [
        {"name": "encryptionEnabled", "type": "Boolean", "value": "true", "unit": null, "source_requirement": "SC-N03"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "LecternControlPanel", "usage_name": "lecternPanel",
      "description": "Touch panel at the lectern with a simple UI to start the projector, select the video input and view occupancy, temperature and CO2.",
      "parent": null,
      "ports": [
        {"name": "userInterface", "port_type": "UserInteractionPort", "direction": "inout", "items": ["PanelCommand", "StatusDisplay"]},
        {"name": "projectorCmdOut", "port_type": "ProjectorCommandPort", "direction": "out", "items": ["ProjectorCommand"]},
        {"name": "lightingStatusIn", "port_type": "RoomStatusPort", "direction": "in", "items": ["OccupancyStatus"]},
        {"name": "climateStatusIn", "port_type": "RoomStatusPort", "direction": "in", "items": ["ClimateStatus"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "ConfigurationGateway", "usage_name": "configurationGateway",
      "description": "Remote access point for facility managers: authenticates users, stores schedules and set points, and distributes them to the local controllers and the attendance recorder.",
      "parent": null,
      "ports": [
        {"name": "managerAccess", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["ConfigurationRequest", "ConfigurationResponse"]},
        {"name": "lightingConfigOut", "port_type": "ConfigurationPort", "direction": "out", "items": ["ConfigurationData"]},
        {"name": "climateConfigOut", "port_type": "ConfigurationPort", "direction": "out", "items": ["ConfigurationData"]},
        {"name": "attendanceConfigOut", "port_type": "ConfigurationPort", "direction": "out", "items": ["ConfigurationData"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "FacilityManager", "usage_name": "facilityManager",
      "description": "External actor who configures schedules and set points remotely.",
      "parent": null,
      "ports": [
        {"name": "remoteAccess", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["ConfigurationRequest", "ConfigurationResponse"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "Lecturer", "usage_name": "lecturer",
      "description": "External actor who operates the lectern panel.",
      "parent": null,
      "ports": [
        {"name": "panelInteraction", "port_type": "UserInteractionPort", "direction": "inout", "items": ["PanelCommand", "StatusDisplay"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "Student", "usage_name": "student",
      "description": "External actor who presents an ID card at the entrance.",
      "parent": null,
      "ports": [
        {"name": "cardPresentationOut", "port_type": "CardPresentationPort", "direction": "out", "items": ["IdCardCredential"]}
      ],
      "attributes": [],
      "multiplicity": "0..*", "external": true
    },
    {
      "name": "CampusIdentityService", "usage_name": "campusIdentityService",
      "description": "External campus identity management service receiving attendance records.",
      "parent": null,
      "ports": [
        {"name": "attendanceIn", "port_type": "AttendanceUploadPort", "direction": "in", "items": ["AttendanceRecordBatch"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "Projector", "usage_name": "projector",
      "description": "Existing classroom projector, controlled via its command interface.",
      "parent": null,
      "ports": [
        {"name": "projectorCmdIn", "port_type": "ProjectorCommandPort", "direction": "in", "items": ["ProjectorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    }
  ],
  "port_types": [
    "OccupancyPort", "DaylightPort", "LightingCommandPort", "EnvironmentPort", "HvacCommandPort",
    "CardPresentationPort", "CardReadPort", "AttendanceUploadPort", "UserInteractionPort",
    "ProjectorCommandPort", "RoomStatusPort", "RemoteAccessPort", "ConfigurationPort"
  ],
  "interfaces": [
    "OccupancyInterface", "DaylightInterface", "LightingCommandInterface", "EnvironmentInterface",
    "HvacCommandInterface", "CardPresentationInterface", "CardReadInterface", "AttendanceUploadInterface",
    "LecturerInteractionInterface", "ProjectorCommandInterface", "RoomStatusInterface",
    "RemoteAccessInterface", "ConfigurationDistributionInterface"
  ],
  "connections": [
    {"name": "occupancyToLighting", "source": "occupancySensor.occupancyOut", "target": "lightingController.occupancyIn", "interface": "OccupancyInterface", "description": "Occupancy readings to the lighting controller."},
    {"name": "daylightToLighting", "source": "daylightSensor.daylightOut", "target": "lightingController.daylightIn", "interface": "DaylightInterface", "description": "Daylight level to the lighting controller."},
    {"name": "lightingToLuminaires", "source": "lightingController.lightingCmdOut", "target": "luminaires.lightingCmdIn", "interface": "LightingCommandInterface", "description": "On/off and dimming commands."},
    {"name": "environmentToClimate", "source": "environmentSensor.environmentOut", "target": "climateController.environmentIn", "interface": "EnvironmentInterface", "description": "Temperature and CO2 readings."},
    {"name": "climateToHvac", "source": "climateController.hvacCmdOut", "target": "hvacUnit.hvacCmdIn", "interface": "HvacCommandInterface", "description": "Heating/cooling and ventilation commands."},
    {"name": "studentToReader", "source": "student.cardPresentationOut", "target": "cardReader.cardPresentationIn", "interface": "CardPresentationInterface", "description": "Student presents ID card."},
    {"name": "readerToRecorder", "source": "cardReader.cardReadOut", "target": "attendanceRecorder.cardReadIn", "interface": "CardReadInterface", "description": "Card read events."},
    {"name": "recorderToCampus", "source": "attendanceRecorder.attendanceOut", "target": "campusIdentityService.attendanceIn", "interface": "AttendanceUploadInterface", "description": "Encrypted attendance records sent at end of lecture."},
    {"name": "lecturerToPanel", "source": "lecturer.panelInteraction", "target": "lecternPanel.userInterface", "interface": "LecturerInteractionInterface", "description": "Lecturer commands and status display."},
    {"name": "panelToProjector", "source": "lecternPanel.projectorCmdOut", "target": "projector.projectorCmdIn", "interface": "ProjectorCommandInterface", "description": "Power and input-select commands."},
    {"name": "lightingStatusToPanel", "source": "lightingController.statusOut", "target": "lecternPanel.lightingStatusIn", "interface": "RoomStatusInterface", "description": "Occupancy status for display."},
    {"name": "climateStatusToPanel", "source": "climateController.statusOut", "target": "lecternPanel.climateStatusIn", "interface": "RoomStatusInterface", "description": "Temperature and CO2 for display."},
    {"name": "managerToGateway", "source": "facilityManager.remoteAccess", "target": "configurationGateway.managerAccess", "interface": "RemoteAccessInterface", "description": "Authenticated remote configuration access."},
    {"name": "configToLighting", "source": "configurationGateway.lightingConfigOut", "target": "lightingController.configIn", "interface": "ConfigurationDistributionInterface", "description": "Lighting schedules/settings."},
    {"name": "configToClimate", "source": "configurationGateway.climateConfigOut", "target": "climateController.configIn", "interface": "ConfigurationDistributionInterface", "description": "Set points and schedules."},
    {"name": "configToAttendance", "source": "configurationGateway.attendanceConfigOut", "target": "attendanceRecorder.configIn", "interface": "ConfigurationDistributionInterface", "description": "Lecture schedule (start/end times)."}
  ],
  "allocations": [
    {"requirement_id": "SC-F01", "components": ["occupancySensor"], "rationale": "Presence sensors detect occupancy."},
    {"requirement_id": "SC-F02", "components": ["lightingController", "luminaires"], "rationale": "Controller applies on/off logic with the 10-minute delay; luminaires execute switching."},
    {"requirement_id": "SC-F03", "components": ["daylightSensor", "lightingController", "luminaires"], "rationale": "Daylight is measured, the controller computes intensity, luminaires dim."},
    {"requirement_id": "SC-F04", "components": ["climateController", "environmentSensor", "hvacUnit"], "rationale": "Closed-loop temperature control: sensing, control, actuation."},
    {"requirement_id": "SC-F05", "components": ["cardReader", "attendanceRecorder"], "rationale": "Reader reads cards; recorder records attendance."},
    {"requirement_id": "SC-F06", "components": ["attendanceRecorder"], "rationale": "Recorder sends records to the campus service at lecture end."},
    {"requirement_id": "SC-F07", "components": ["lecternPanel"], "rationale": "Panel provides projector start and input selection and issues commands."},
    {"requirement_id": "SC-F08", "components": ["environmentSensor", "climateController", "hvacUnit"], "rationale": "CO2 measured, threshold logic in controller, ventilation increased by HVAC."},
    {"requirement_id": "SC-F09", "components": ["lecternPanel"], "rationale": "Panel displays occupancy, temperature and CO2."},
    {"requirement_id": "SC-F10", "components": ["configurationGateway"], "rationale": "Gateway offers remote configuration of schedules and set points."},
    {"requirement_id": "SC-N01", "components": ["occupancySensor", "lightingController"], "rationale": "The 2 s end-to-end response budget is met by local sensing and local control logic."},
    {"requirement_id": "SC-N02", "components": ["climateController", "environmentSensor", "hvacUnit"], "rationale": "Control accuracy depends on sensing, control loop and actuation."},
    {"requirement_id": "SC-N03", "components": ["attendanceRecorder", "cardReader"], "rationale": "The recorder encrypts stored and transmitted data; the reader-to-recorder link is protected."},
    {"requirement_id": "SC-N04", "components": ["configurationGateway"], "rationale": "Gateway authenticates and authorises facility managers before any change."},
    {"requirement_id": "SC-N05", "components": ["lecternPanel"], "rationale": "Panel UI must be self-explanatory."},
    {"requirement_id": "SC-N06", "components": ["lightingController", "climateController", "lecternPanel"], "rationale": "Core room-operation functions run locally and must meet the availability target."},
    {"requirement_id": "SC-N07", "components": ["lightingController"], "rationale": "Lighting logic runs locally with cached configuration, independent of campus services."},
    {"requirement_id": "SC-N08", "components": ["occupancySensor", "daylightSensor", "luminaires", "lightingController", "environmentSensor", "climateController", "hvacUnit", "cardReader", "attendanceRecorder", "lecternPanel", "configurationGateway"], "rationale": "Maintainability results from modular components with defined interfaces so each can be replaced or updated independently."}
  ],
  "verifications": [
    {"name": "verifyOccupancyDetection", "requirement_ids": ["SC-F01"], "method": "test", "description": "Enter/leave the room and check that occupancy state changes accordingly."},
    {"name": "verifyLightingLogic", "requirement_ids": ["SC-F02", "SC-F03"], "method": "test", "description": "Check on at occupancy, off after 10 min vacancy, and intensity versus simulated daylight levels."},
    {"name": "verifyLightingResponseTime", "requirement_ids": ["SC-N01"], "method": "test", "description": "Measure the delay from occupancy change to light switching over repeated trials; require 2 s or less."},
    {"name": "verifyTemperatureControl", "requirement_ids": ["SC-F04", "SC-N02"], "method": "test", "description": "Configure set points and log room temperature during a lecture; check deviation within ±1 °C."},
    {"name": "verifyCo2Ventilation", "requirement_ids": ["SC-F08"], "method": "test", "description": "Inject CO2 above 1000 ppm and check that ventilation increases."},
    {"name": "verifyAttendanceCapture", "requirement_ids": ["SC-F05", "SC-F06"], "method": "demonstration", "description": "Present test cards, end the lecture and check records arrive at a campus service stub."},
    {"name": "verifyAttendanceEncryption", "requirement_ids": ["SC-N03"], "method": "analysis", "description": "Review cryptographic design and inspect stored and transmitted data for encryption."},
    {"name": "verifyLecternFunctions", "requirement_ids": ["SC-F07", "SC-F09"], "method": "demonstration", "description": "Start the projector, select the input and check the status display against reference values."},
    {"name": "verifyLecternUsability", "requirement_ids": ["SC-N05"], "method": "test", "description": "Usability test with first-time lecturers without training; measure task completion."},
    {"name": "verifyRemoteConfiguration", "requirement_ids": ["SC-F10"], "method": "test", "description": "Change schedules and set points remotely and check that controllers apply them."},
    {"name": "verifyConfigurationAccessControl", "requirement_ids": ["SC-N04"], "method": "test", "description": "Attempt configuration changes with and without valid facility-manager credentials."},
    {"name": "verifyAvailability", "requirement_ids": ["SC-N06"], "method": "analysis", "description": "Reliability analysis and field monitoring of uptime during teaching hours against 99.5 %."},
    {"name": "verifyOfflineLighting", "requirement_ids": ["SC-N07"], "method": "test", "description": "Disconnect the campus network and check that occupancy-based lighting still works."},
    {"name": "verifyMaintainability", "requirement_ids": ["SC-N08"], "method": "inspection", "description": "Inspect modularity, interface documentation and replacement procedures."}
  ],
  "assumptions": [
    "One classroom is the scope; a fleet of rooms is out of scope.",
    "Lighting and climate control are separate local controllers so lighting can stay available independent of other functions and of the network (SC-N07).",
    "Lecture start/end times come from a schedule configured via the configuration gateway (SC-F10); the attendance recorder uses it to detect the end of each lecture.",
    "Attendance records are buffered locally in encrypted form and sent when the network is available again.",
    "Temperature and CO2 are measured by one sensor unit; the HVAC actuator interface only exposes commands (heating/cooling setpoint, ventilation level) to existing building equipment.",
    "The projector is existing equipment outside the boundary, controlled via a command interface; the lectern panel contains the logic for projector power and input selection.",
    "The 10 minute vacancy delay is a fixed default of the lighting controller.",
    "'Teaching hours' for availability are taken from the configured schedule.",
    "Authentication of facility managers is handled inside the configuration gateway; a campus identity provider may be used but is not required by these requirements.",
    "Card-to-student identity resolution is done by the campus identity management service; the system only stores the credential identifier and timestamp.",
    "Port conjugation is implied where an out port connects to an in port of the same port type; inout ports connect to inout ports.",
    "Maintainability (SC-N08) is addressed architecturally by modularity and standard interfaces, with no quantitative target given.",
    "Daylight dimming is applied only while the room is occupied."
  ]
}
```