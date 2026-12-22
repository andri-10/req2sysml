```json
{
  "system_name": "ClimateControlSystem",
  "description": "The ClimateControlSystem regulates greenhouse air temperature to grower-selected day and night setpoints, controls roof vents for humidity, closes the energy screen at night, doses CO2 during daylight when vents are closed, and accepts setpoint changes from the grower's office PC. A central ClimateComputer coordinates the actuator drives and a separate FailsafeWatchdog moves the roof vents to a safe position if the climate computer fails. User screens are provided by a ClimateUserInterface running on the office PC. Greenhouse sensors, the grower, and the office PC are external to the system.",
  "boundary": [
    "Inside: climateComputer, ventDrive, energyScreenDrive, co2Doser, failsafeWatchdog, setpointEditor, userInterface",
    "Outside: grower (external actor), officePc (external host of the browser or client), greenhouseEnvironment (sensors and physical greenhouse)",
    "Outside: physical roof vents, energy screen motor, and CO2 supply hardware, which are reached only through the drive components"
  ],
  "components": [
    {
      "name": "ClimateComputer",
      "usage_name": "climateComputer",
      "description": "Central control logic. Reads greenhouse sensors and the active setpoints, decides vent, screen and CO2 commands, and emits a heartbeat to the failsafe watchdog. Chooses control actions that limit energy use.",
      "parent": null,
      "ports": [
        {"name": "sensorIn", "port_type": "SensorDataPort", "direction": "in", "items": ["SensorReading"]},
        {"name": "setpointIn", "port_type": "SetpointPort", "direction": "in", "items": ["Setpoint"]},
        {"name": "ventCmdOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]},
        {"name": "screenCmdOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]},
        {"name": "co2CmdOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]},
        {"name": "heartbeatOut", "port_type": "HeartbeatPort", "direction": "out", "items": ["Heartbeat"]}
      ],
      "attributes": [
        {"name": "dayTemperatureSetpoint", "type": "Real", "value": null, "unit": "degC", "source_requirement": "R-001"},
        {"name": "nightTemperatureSetpoint", "type": "Real", "value": null, "unit": "degC", "source_requirement": "R-001"},
        {"name": "humidityHighThreshold", "type": "Real", "value": null, "unit": "percent", "source_requirement": "R-002"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VentDrive",
      "usage_name": "ventDrive",
      "description": "Drives the roof vents open or closed on command from the climate computer. Overridden by the failsafe watchdog when a fault is detected.",
      "parent": null,
      "ports": [
        {"name": "cmdIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]},
        {"name": "failsafeIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnergyScreenDrive",
      "usage_name": "energyScreenDrive",
      "description": "Drives the energy screen. Closes it when the climate computer commands night operation.",
      "parent": null,
      "ports": [
        {"name": "cmdIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Co2Doser",
      "usage_name": "co2Doser",
      "description": "Controls CO2 injection. Doses only when commanded during daylight with vents closed.",
      "parent": null,
      "ports": [
        {"name": "cmdIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FailsafeWatchdog",
      "usage_name": "failsafeWatchdog",
      "description": "Independent supervisor. Monitors the climate computer heartbeat and, on timeout, commands the vents to the safe position through the vent drive.",
      "parent": null,
      "ports": [
        {"name": "heartbeatIn", "port_type": "HeartbeatPort", "direction": "in", "items": ["Heartbeat"]},
        {"name": "safeCmdOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]}
      ],
      "attributes": [
        {"name": "heartbeatTimeout", "type": "DurationValue", "value": null, "unit": "s", "source_requirement": "R-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SetpointEditor",
      "usage_name": "setpointEditor",
      "description": "Validates setpoint change requests received from the user interface and forwards accepted setpoints to the climate computer.",
      "parent": null,
      "ports": [
        {"name": "requestIn", "port_type": "SetpointRequestPort", "direction": "in", "items": ["SetpointRequest"]},
        {"name": "setpointOut", "port_type": "SetpointPort", "direction": "out", "items": ["Setpoint"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ClimateUserInterface",
      "usage_name": "userInterface",
      "description": "Software screens on the office PC for viewing status and entering setpoints. Presents a limited, uncluttered set of controls.",
      "parent": null,
      "ports": [
        {"name": "screenIn", "port_type": "UiRequestPort", "direction": "in", "items": ["UiRequest"]},
        {"name": "requestOut", "port_type": "SetpointRequestPort", "direction": "out", "items": ["SetpointRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Grower",
      "usage_name": "grower",
      "description": "External actor who selects setpoints and monitors the greenhouse.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "OfficePc",
      "usage_name": "officePc",
      "description": "External office computer on which the grower runs the user interface.",
      "parent": null,
      "ports": [
        {"name": "uiOut", "port_type": "UiRequestPort", "direction": "out", "items": ["UiRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "GreenhouseEnvironment",
      "usage_name": "greenhouseEnvironment",
      "description": "External physical greenhouse with temperature, humidity, CO2 and daylight sensors.",
      "parent": null,
      "ports": [
        {"name": "sensorOut", "port_type": "SensorDataPort", "direction": "out", "items": ["SensorReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "SensorDataPort",
    "ActuatorCommandPort",
    "SetpointPort",
    "HeartbeatPort",
    "UiRequestPort",
    "SetpointRequestPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "sensorFeed", "source": "greenhouseEnvironment.sensorOut", "target": "climateComputer.sensorIn", "interface": null, "description": "Sensor readings for temperature, humidity, CO2 and daylight."},
    {"name": "ventCommand", "source": "climateComputer.ventCmdOut", "target": "ventDrive.cmdIn", "interface": null, "description": "Normal vent open/close commands."},
    {"name": "screenCommand", "source": "climateComputer.screenCmdOut", "target": "energyScreenDrive.cmdIn", "interface": null, "description": "Energy screen close command at night."},
    {"name": "co2Command", "source": "climateComputer.co2CmdOut", "target": "co2Doser.cmdIn", "interface": null, "description": "CO2 dosing command during daylight with vents closed."},
    {"name": "heartbeatLink", "source": "climateComputer.heartbeatOut", "target": "failsafeWatchdog.heartbeatIn", "interface": null, "description": "Periodic alive signal from the climate computer."},
    {"name": "failsafeVentOverride", "source": "failsafeWatchdog.safeCmdOut", "target": "ventDrive.failsafeIn", "interface": null, "description": "Moves vents to the safe position on heartbeat timeout."},
    {"name": "uiToOffice", "source": "officePc.uiOut", "target": "userInterface.screenIn", "interface": null, "description": "Grower interaction from the office PC into the user screens."},
    {"name": "setpointRequest", "source": "userInterface.requestOut", "target": "setpointEditor.requestIn", "interface": null, "description": "Setpoint change requests entered on the screens."},
    {"name": "setpointUpdate", "source": "setpointEditor.setpointOut", "target": "climateComputer.setpointIn", "interface": null, "description": "Validated setpoints applied by the climate computer."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["climateComputer"], "rationale": "The climate computer holds the day and night temperature setpoints and computes actuator commands to hold them."},
    {"requirement_id": "R-002", "components": ["ventDrive"], "rationale": "Humidity-triggered vent opening is decided by the climate computer, but the vent drive is the component that physically opens the roof vents."},
    {"requirement_id": "R-003", "components": ["energyScreenDrive"], "rationale": "The energy screen drive closes the screen on the night command."},
    {"requirement_id": "CO2", "components": ["co2Doser"], "rationale": "The CO2 doser performs dosing. The daylight and vents-closed condition is enforced by the climate computer's commands."},
    {"requirement_id": "CO2-2", "components": ["setpointEditor"], "rationale": "The setpoint editor accepts and validates setpoint changes entered from the office PC."},
    {"requirement_id": "CO2-3", "components": ["climateComputer"], "rationale": "Energy-efficient control strategy such as setpoint scheduling and screen use lies in the climate computer's control logic."},
    {"requirement_id": "R-007", "components": ["failsafeWatchdog"], "rationale": "The watchdog runs independently of the climate computer, detects its failure through heartbeat loss, and commands the safe vent position."},
    {"requirement_id": "R-008", "components": ["userInterface"], "rationale": "The software user screens are provided by the climate user interface."}
  ],
  "verifications": [
    {"name": "verifyTemperatureSetpointTracking", "requirement_ids": ["R-001"], "method": "test", "description": "Simulate greenhouse thermal response and confirm air temperature stays within tolerance of day and night setpoints."},
    {"name": "verifyHumidityVentOpening", "requirement_ids": ["R-002"], "method": "test", "description": "Inject high humidity readings and confirm the vents open."},
    {"name": "verifyNightScreenClosure", "requirement_ids": ["R-003"], "method": "test", "description": "Trigger night mode and confirm the energy screen closes."},
    {"name": "verifyCo2DosingConditions", "requirement_ids": ["CO2"], "method": "test", "description": "Confirm CO2 is dosed only in daylight with vents closed and not otherwise."},
    {"name": "verifySetpointChangeFromOfficePc", "requirement_ids": ["CO2-2"], "method": "demonstration", "description": "From the office PC, change day and night setpoints and confirm the climate computer applies them."},
    {"name": "verifyEnergyConsumption", "requirement_ids": ["CO2-3"], "method": "analysis", "description": "Simulate a season with the control strategy and compare energy use against a baseline."},
    {"name": "verifyVentSafePositionOnFailure", "requirement_ids": ["R-007"], "method": "test", "description": "Stop the heartbeat and confirm the watchdog moves the vents to the safe position within the timeout."},
    {"name": "inspectUserScreenClarity", "requirement_ids": ["R-008"], "method": "inspection", "description": "Review the user screens against usability heuristics for clarity and uncluttered layout."}
  ],
  "assumptions": [
    "Greenhouse sensors (temperature, humidity, CO2, daylight) are provided externally and are not part of the system.",
    "Day and night periods are determined from the daylight sensor or a time schedule set by the grower; the mechanism is not specified in the requirements.",
    "The safe vent position is not defined in the requirements; it is assumed to be fully open for ventilation.",
    "A periodic heartbeat from the climate computer to the watchdog is the failure detection mechanism; the timeout value is not specified.",
    "The failsafe override takes priority over normal vent commands.",
    "The office PC connects to the climate computer through a network path that is not part of the requirements; the user interface is assumed to run on the office PC.",
    "Setpoint changes are validated before being applied; the validation rules are not specified.",
    "The humidity threshold for opening the vents is a configurable value whose default is not specified.",
    "Energy minimisation (CO2-3) is achieved through control strategy in the climate computer, such as setpoint scheduling and screen use, rather than through additional hardware.",
    "The CO2 dosing condition uses the vent state known to the climate computer from its own commands; no vent position feedback sensor is assumed.",
    "Physical actuators (vents, energy screen, CO2 supply) are assumed to report no feedback to the system beyond command acceptance."
  ]
}
```