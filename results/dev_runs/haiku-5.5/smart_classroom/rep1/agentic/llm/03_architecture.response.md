```json
{
  "system_name": "SmartClassroomSystem",
  "description": "The SmartClassroomSystem is a building-automation and teaching-support system for a single classroom. It senses occupancy, daylight, temperature and CO2, and drives lighting, heating/cooling and ventilation accordingly. It records student attendance from ID cards and forwards it to the campus identity service after each lecture. It provides a lectern panel for projector control and room status, and a configuration service through which an authenticated facility manager sets schedules and set points remotely. Basic lighting control is designed to keep working without the campus network.",
  "boundary": [
    "Inside: occupancySensor, lightingControl, climateControl, airQualityControl, attendanceRecorder, attendanceSync, projectorControl, lecternPanel, roomController, configurationService (logical functions hosted on classroom-local controllers and their interfaces)",
    "Outside: physical sensors (presence, daylight, temperature, CO2, card reader hardware), actuators (luminaires, HVAC equipment, ventilation dampers, projector hardware), campus identity management service, campus network, facility manager's client device, lecturer and students as human actors"
  ],
  "components": [
    {
      "name": "OccupancySensor",
      "usage_name": "occupancySensor",
      "description": "Determines whether the classroom is occupied from presence sensor input and publishes the occupancy status.",
      "parent": null,
      "ports": [
        {"name": "occupancyOut", "port_type": "OccupancyPort", "direction": "out", "items": ["OccupancyStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LightingControl",
      "usage_name": "lightingControl",
      "description": "Switches luminaires on at occupancy, off after the unoccupied timeout, and adjusts intensity to measured daylight. Operates locally so basic lighting continues without network connectivity.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "OccupancyPort", "direction": "in", "items": ["OccupancyStatus"]},
        {"name": "daylightIn", "port_type": "DaylightPort", "direction": "in", "items": ["IlluminanceReading"]},
        {"name": "lightCommandOut", "port_type": "LightingCommandPort", "direction": "out", "items": ["LightCommand"]}
      ],
      "attributes": [
        {"name": "unoccupiedTimeout", "type": "DurationValue", "value": 10, "unit": "minutes", "source_requirement": "SC-F02"},
        {"name": "responseTimeLimit", "type": "DurationValue", "value": 2, "unit": "seconds", "source_requirement": "SC-N01"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ClimateControl",
      "usage_name": "climateControl",
      "description": "Regulates room temperature to the configured set point using temperature input and HVAC commands, and keeps the temperature within tolerance during lectures.",
      "parent": null,
      "ports": [
        {"name": "setpointIn", "port_type": "ClimateSetpointPort", "direction": "in", "items": ["TemperatureSetpoint"]},
        {"name": "temperatureIn", "port_type": "TemperaturePort", "direction": "in", "items": ["TemperatureReading"]},
        {"name": "temperatureOut", "port_type": "TemperaturePort", "direction": "out", "items": ["TemperatureReading"]},
        {"name": "hvacCommandOut", "port_type": "HvacPort", "direction": "out", "items": ["HvacCommand"]}
      ],
      "attributes": [
        {"name": "temperatureTolerance", "type": "Real", "value": 1, "unit": "°C", "source_requirement": "SC-N02"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AirQualityControl",
      "usage_name": "airQualityControl",
      "description": "Measures CO2 concentration, publishes the reading, and commands increased ventilation when the threshold is exceeded.",
      "parent": null,
      "ports": [
        {"name": "co2In", "port_type": "CO2Port", "direction": "in", "items": ["CO2Reading"]},
        {"name": "co2Out", "port_type": "CO2Port", "direction": "out", "items": ["CO2Reading"]},
        {"name": "ventilationOut", "port_type": "VentilationPort", "direction": "out", "items": ["VentilationCommand"]}
      ],
      "attributes": [
        {"name": "co2Threshold", "type": "Real", "value": 1000, "unit": "ppm", "source_requirement": "SC-F08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AttendanceRecorder",
      "usage_name": "attendanceRecorder",
      "description": "Reads student ID cards at the classroom entrance, creates attendance records, and holds them encrypted at rest until transfer.",
      "parent": null,
      "ports": [
        {"name": "cardIn", "port_type": "CardReaderPort", "direction": "in", "items": ["CardRead"]},
        {"name": "attendanceOut", "port_type": "AttendancePort", "direction": "out", "items": ["AttendanceRecord"]}
      ],
      "attributes": [
        {"name": "encryptionAtRest", "type": "Boolean", "value": true, "unit": null, "source_requirement": "SC-N03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AttendanceSync",
      "usage_name": "attendanceSync",
      "description": "Sends the lecture's attendance records to the campus identity management service at the end of each lecture over an encrypted channel.",
      "parent": null,
      "ports": [
        {"name": "attendanceIn", "port_type": "AttendancePort", "direction": "in", "items": ["AttendanceRecord"]},
        {"name": "identityLink", "port_type": "IdentityPort", "direction": "inout", "items": ["AttendanceRecord"]}
      ],
      "attributes": [
        {"name": "encryptionInTransit", "type": "Boolean", "value": true, "unit": null, "source_requirement": "SC-N03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ProjectorControl",
      "usage_name": "projectorControl",
      "description": "Starts the projector and selects the video input in response to lectern commands.",
      "parent": null,
      "ports": [
        {"name": "commandIn", "port_type": "ProjectorCommandPort", "direction": "in", "items": ["ProjectorCommand"]},
        {"name": "projectorOut", "port_type": "ProjectorDevicePort", "direction": "out", "items": ["ProjectorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LecternPanel",
      "usage_name": "lecternPanel",
      "description": "Touch control panel at the lectern. Provides projector control and displays current room status with a simple, guided interface usable without training.",
      "parent": null,
      "ports": [
        {"name": "lecternCommandOut", "port_type": "LecternPort", "direction": "out", "items": ["LecternCommand"]},
        {"name": "statusIn", "port_type": "RoomStatusPort", "direction": "in", "items": ["RoomStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RoomController",
      "usage_name": "roomController",
      "description": "Aggregates occupancy, temperature and CO2 readings into the room status, applies received configuration, and provides the system's local coordination point with the availability target.",
      "parent": null,
      "ports": [
        {"name": "occupancyIn", "port_type": "OccupancyPort", "direction": "in", "items": ["OccupancyStatus"]},
        {"name": "temperatureIn", "port_type": "TemperaturePort", "direction": "in", "items": ["TemperatureReading"]},
        {"name": "co2In", "port_type": "CO2Port", "direction": "in", "items": ["CO2Reading"]},
        {"name": "statusOut", "port_type": "RoomStatusPort", "direction": "out", "items": ["RoomStatus"]},
        {"name": "configIn", "port_type": "ConfigurationPort", "direction": "in", "items": ["SystemConfiguration"]}
      ],
      "attributes": [
        {"name": "availabilityTarget", "type": "Real", "value": 99.5, "unit": "%", "source_requirement": "SC-N06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ConfigurationService",
      "usage_name": "configurationService",
      "description": "Accepts authenticated facility manager requests to configure schedules and set points, and distributes the resulting configuration to the room controller and climate control.",
      "parent": null,
      "ports": [
        {"name": "managementIn", "port_type": "ManagementPort", "direction": "inout", "items": ["ConfigurationRequest"]},
        {"name": "configOut", "port_type": "ConfigurationPort", "direction": "out", "items": ["SystemConfiguration"]},
        {"name": "setpointOut", "port_type": "ClimateSetpointPort", "direction": "out", "items": ["TemperatureSetpoint"]}
      ],
      "attributes": [
        {"name": "authenticationRequired", "type": "Boolean", "value": true, "unit": null, "source_requirement": "SC-N04"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CampusIdentityService",
      "usage_name": "campusIdentityService",
      "description": "External campus identity management service that receives attendance records.",
      "parent": null,
      "ports": [
        {"name": "identityIn", "port_type": "IdentityPort", "direction": "inout", "items": ["AttendanceRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "FacilityManager",
      "usage_name": "facilityManager",
      "description": "External actor (facility manager) who configures schedules and set points remotely.",
      "parent": null,
      "ports": [
        {"name": "managementPort", "port_type": "ManagementPort", "direction": "inout", "items": ["ConfigurationRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "OccupancyPort",
    "DaylightPort",
    "LightingCommandPort",
    "ClimateSetpointPort",
    "TemperaturePort",
    "HvacPort",
    "CO2Port",
    "VentilationPort",
    "CardReaderPort",
    "AttendancePort",
    "IdentityPort",
    "ProjectorCommandPort",
    "ProjectorDevicePort",
    "LecternPort",
    "RoomStatusPort",
    "ConfigurationPort",
    "ManagementPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "occupancyToLighting",
      "source": "occupancySensor.occupancyOut",
      "target": "lightingControl.occupancyIn",
      "interface": null,
      "description": "Occupancy status drives light switching (SC-F01, SC-F02)."
    },
    {
      "name": "occupancyToRoom",
      "source": "occupancySensor.occupancyOut",
      "target": "roomController.occupancyIn",
      "interface": null,
      "description": "Occupancy status is included in the room status (SC-F09)."
    },
    {
      "name": "setpointToClimate",
      "source": "configurationService.setpointOut",
      "target": "climateControl.setpointIn",
      "interface": null,
      "description": "Facility manager set point delivered to temperature regulation (SC-F04, SC-F10)."
    },
    {
      "name": "temperatureToRoom",
      "source": "climateControl.temperatureOut",
      "target": "roomController.temperatureIn",
      "interface": null,
      "description": "Temperature reading included in the room status (SC-F09)."
    },
    {
      "name": "co2ToRoom",
      "source": "airQualityControl.co2Out",
      "target": "roomController.co2In",
      "interface": null,
      "description": "CO2 reading included in the room status (SC-F09)."
    },
    {
      "name": "configToRoom",
      "source": "configurationService.configOut",
      "target": "roomController.configIn",
      "interface": null,
      "description": "Schedules and set points delivered to the room controller (SC-F10)."
    },
    {
      "name": "statusToLectern",
      "source": "roomController.statusOut",
      "target": "lecternPanel.statusIn",
      "interface": null,
      "description": "Room status shown on the lectern panel (SC-F09)."
    },
    {
      "name": "lecternToProjector",
      "source": "lecternPanel.lecternCommandOut",
      "target": "projectorControl.commandIn",
      "interface": null,
      "description": "Lecturer's projector start and input selection commands (SC-F07)."
    },
    {
      "name": "attendanceToSync",
      "source": "attendanceRecorder.attendanceOut",
      "target": "attendanceSync.attendanceIn",
      "interface": null,
      "description": "Attendance records passed for end-of-lecture transfer (SC-F05, SC-F06)."
    },
    {
      "name": "syncToIdentity",
      "source": "attendanceSync.identityLink",
      "target": "campusIdentityService.identityIn",
      "interface": null,
      "description": "Encrypted transfer of attendance records to the campus identity service (SC-F06, SC-N03)."
    },
    {
      "name": "managerToConfig",
      "source": "facilityManager.managementPort",
      "target": "configurationService.managementIn",
      "interface": null,
      "description": "Authenticated remote configuration requests from the facility manager (SC-F10, SC-N04)."
    }
  ],
  "allocations": [
    {
      "requirement_id": "SC-F01",
      "components": ["occupancySensor"],
      "rationale": "Presence detection is the sole responsibility of the occupancy sensing function."
    },
    {
      "requirement_id": "SC-F02",
      "components": ["lightingControl"],
      "rationale": "Light switching on occupancy change and after the 10-minute unoccupied timeout is lighting logic."
    },
    {
      "requirement_id": "SC-F03",
      "components": ["lightingControl"],
      "rationale": "Daylight-based intensity adjustment is lighting logic using the daylight input."
    },
    {
      "requirement_id": "SC-F04",
      "components": ["climateControl"],
      "rationale": "Temperature regulation to the set point is the climate control function."
    },
    {
      "requirement_id": "SC-F05",
      "components": ["attendanceRecorder"],
      "rationale": "Card reading at the entrance and record creation are attendance recorder functions."
    },
    {
      "requirement_id": "SC-F06",
      "components": ["attendanceSync"],
      "rationale": "End-of-lecture transfer to the identity service is the attendance sync function."
    },
    {
      "requirement_id": "SC-F07",
      "components": ["projectorControl", "lecternPanel"],
      "rationale": "The lectern panel provides the lecturer's control input, and the projector control function executes start and input selection."
    },
    {
      "requirement_id": "SC-F08",
      "components": ["airQualityControl"],
      "rationale": "CO2 measurement and threshold-based ventilation commands are air quality control functions."
    },
    {
      "requirement_id": "SC-F09",
      "components": ["lecternPanel", "roomController"],
      "rationale": "The room controller aggregates occupancy, temperature and CO2 into room status; the lectern panel displays it."
    },
    {
      "requirement_id": "SC-F10",
      "components": ["configurationService"],
      "rationale": "Remote schedule and set point management is the configuration service function."
    },
    {
      "requirement_id": "SC-N01",
      "components": ["lightingControl"],
      "rationale": "The 2-second lighting response is a timing property of the lighting control function, which reacts to occupancy input locally."
    },
    {
      "requirement_id": "SC-N02",
      "components": ["climateControl"],
      "rationale": "Temperature tolerance during lectures is a property of the climate control regulation loop."
    },
    {
      "requirement_id": "SC-N03",
      "components": ["attendanceRecorder", "attendanceSync"],
      "rationale": "Attendance data is stored by the recorder (at rest) and transmitted by the sync function (in transit); both are genuinely involved."
    },
    {
      "requirement_id": "SC-N04",
      "components": ["configurationService"],
      "rationale": "Authentication of configuration changes is enforced at the configuration service entry point."
    },
    {
      "requirement_id": "SC-N05",
      "components": ["lecternPanel"],
      "rationale": "Usability without training is a property of the lectern panel user interface."
    },
    {
      "requirement_id": "SC-N06",
      "components": ["roomController"],
      "rationale": "Availability during teaching hours is governed by the central room controller, which the other functions depend on."
    },
    {
      "requirement_id": "SC-N07",
      "components": ["lightingControl"],
      "rationale": "Basic lighting is designed to run locally on occupancy and daylight inputs, independent of campus network connectivity."
    },
    {
      "requirement_id": "SC-N08",
      "components": ["roomController"],
      "rationale": "Maintainability is addressed by keeping the room controller as the single coordination point with a modular, decoupled component structure."
    }
  ],
  "verifications": [
    {
      "name": "verifyOccupancyDetection",
      "requirement_ids": ["SC-F01"],
      "method": "test",
      "description": "Enter and leave the room with the presence sensor and confirm the occupancy status changes accordingly."
    },
    {
      "name": "verifyLightSwitchingAndTiming",
      "requirement_ids": ["SC-F02", "SC-N01"],
      "method": "test",
      "description": "Measure light switch-on within 2 s of occupancy and switch-off after 10 minutes of vacancy, using timed occupancy stimuli."
    },
    {
      "name": "verifyDaylightDimming",
      "requirement_ids": ["SC-F03"],
      "method": "test",
      "description": "Vary the daylight level and verify the luminaire intensity follows it."
    },
    {
      "name": "verifyTemperatureRegulation",
      "requirement_ids": ["SC-F04", "SC-N02"],
      "method": "test",
      "description": "Set a set point, run a simulated lecture thermal load, and verify temperature stays within ±1 °C of the set point."
    },
    {
      "name": "verifyAttendanceCapture",
      "requirement_ids": ["SC-F05"],
      "method": "demonstration",
      "description": "Present student ID cards at the entrance and confirm each read produces an attendance record."
    },
    {
      "name": "verifyAttendanceTransferAndEncryption",
      "requirement_ids": ["SC-F06", "SC-N03"],
      "method": "test",
      "description": "Confirm records are sent to the identity service at lecture end, and inspect that records are encrypted in transit and at rest."
    },
    {
      "name": "verifyProjectorControl",
      "requirement_ids": ["SC-F07", "SC-N05"],
      "method": "demonstration",
      "description": "Have first-time lecturers without training start the projector and select a video input from the lectern panel."
    },
    {
      "name": "verifyVentilationResponse",
      "requirement_ids": ["SC-F08"],
      "method": "test",
      "description": "Inject CO2 values above and below 1000 ppm and verify ventilation increases only above the threshold."
    },
    {
      "name": "verifyRoomStatusDisplay",
      "requirement_ids": ["SC-F09"],
      "method": "inspection",
      "description": "Inspect the lectern panel display and confirm occupancy, temperature and CO2 values are shown and match the sensor readings."
    },
    {
      "name": "verifyRemoteConfiguration",
      "requirement_ids": ["SC-F10", "SC-N04"],
      "method": "test",
      "description": "Change schedules and set points remotely as an authenticated facility manager, and confirm unauthenticated or unauthorised changes are rejected."
    },
    {
      "name": "verifyAvailability",
      "requirement_ids": ["SC-N06"],
      "analysis": null,
      "method": "analysis",
      "description": "Compute expected availability from component MTBF/MTTR and redundancy, and confirm it meets 99.5 % during teaching hours; validate with operational monitoring data."
    },
    {
      "name": "verifyOfflineLighting",
      "requirement_ids": ["SC-N07"],
      "method": "test",
      "description": "Disconnect the campus network and confirm occupancy-based and daylight-based lighting control still operates."
    },
    {
      "name": "verifyMaintainability",
      "requirement_ids": ["SC-N08"],
      "method": "inspection",
      "description": "Review the architecture and documentation to confirm components are modular, interfaces are documented, and configuration is centralised."
    }
  ],
  "assumptions": [
    "Physical sensors (presence, daylight, temperature, CO2) and the card reader hardware are outside the modelled components and feed the corresponding input ports; their interfaces are not specified in the requirements.",
    "Physical actuators (luminaires, HVAC equipment, ventilation dampers, projector hardware) are outside the modelled components and receive the command outputs; no output connections are modelled for them.",
    "Presence sensing is assumed to be implemented by a dedicated occupancy function, which is then shared with lighting and the room controller.",
    "The 10-minute unoccupied timeout is applied as a single fixed value; it is not stated to be configurable and is therefore not exposed through the configuration service.",
    "Schedules configured remotely (SC-F10) are assumed to apply to the room controller and climate set points; lighting is assumed to remain occupancy- and daylight-driven.",
    "Ventilation is assumed to be commanded directly by air quality control to ventilation actuators, independent of the climate control loop.",
    "Basic lighting (SC-N07) is assumed to be defined as occupancy-based switching and daylight-based dimming, executed locally without campus network connectivity.",
    "The room controller is assumed to be hosted on classroom-local hardware so that the room status and availability target can be met without depending on the campus network.",
    "Attendance records are assumed to be buffered locally until the end-of-lecture transfer succeeds, so that records are not lost during network outage.",
    "Facility manager authentication is assumed to be delegated to the campus identity infrastructure; the mechanism is not specified in the requirements.",
    "The lectern panel is assumed to be the sole lecturer interface; no other control devices are considered.",
    "SC-N08 (maintainability) is treated as a system-wide quality attribute and allocated to the room controller as the central, modular coordination point; no specific maintainability mechanism is required by the source."
  ]
}
```