# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "R-001",
  "original_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
  "normalized_text": "The climate control system shall keep the greenhouse air temperature at the day and night setpoints chosen by the grower.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The roof vents shall open when the humidity is too high.",
  "normalized_text": "The climate control system shall open the roof vents when humidity is too high.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The energy screen shall close at night to reduce heat loss.",
  "normalized_text": "The climate control system shall close the energy screen at night.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2",
  "original_text": "CO2 shall be dosed during daylight when the vents are closed.",
  "normalized_text": "The climate control system shall dose CO2 during daylight when the vents are closed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-2",
  "original_text": "The grower shall be able to change setpoints from the office PC.",
  "normalized_text": "The climate control system shall allow the grower to change setpoints from the office PC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-3",
  "original_text": "The system should use as little energy as possible.",
  "normalized_text": "The climate control system should minimise its energy consumption.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "If the climate computer fails, the vents shall move to a safe position.",
  "normalized_text": "The climate control system shall move the vents to a safe position if the climate computer fails.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "The screens of the software should be clear and not overloaded.",
  "normalized_text": "The climate control software user screens should be clear and not overloaded.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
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
   "ports": [
    {
     "name": "sensorIn",
     "port_type": "SensorDataPort",
     "direction": "in",
     "items": [
      "SensorReading"
     ]
    },
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "Setpoint"
     ]
    },
    {
     "name": "ventCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "screenCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "co2CmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "heartbeatOut",
     "port_type": "HeartbeatPort",
     "direction": "out",
     "items": [
      "Heartbeat"
     ]
    }
   ],
   "attributes": [
    {
     "name": "dayTemperatureSetpoint",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "nightTemperatureSetpoint",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "humidityHighThreshold",
     "type": "Real",
     "unit": "percent",
     "source_requirement": "R-002"
    }
   ],
   "external": false
  },
  {
   "name": "VentDrive",
   "usage_name": "ventDrive",
   "description": "Drives the roof vents open or closed on command from the climate computer. Overridden by the failsafe watchdog when a fault is detected.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "failsafeIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EnergyScreenDrive",
   "usage_name": "energyScreenDrive",
   "description": "Drives the energy screen. Closes it when the climate computer commands night operation.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Co2Doser",
   "usage_name": "co2Doser",
   "description": "Controls CO2 injection. Doses only when commanded during daylight with vents closed.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FailsafeWatchdog",
   "usage_name": "failsafeWatchdog",
   "description": "Independent supervisor. Monitors the climate computer heartbeat and, on timeout, commands the vents to the safe position through the vent drive.",
   "ports": [
    {
     "name": "heartbeatIn",
     "port_type": "HeartbeatPort",
     "direction": "in",
     "items": [
      "Heartbeat"
     ]
    },
    {
     "name": "safeCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "heartbeatTimeout",
     "type": "DurationValue",
     "unit": "s",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "SetpointEditor",
   "usage_name": "setpointEditor",
   "description": "Validates setpoint change requests received from the user interface and forwards accepted setpoints to the climate computer.",
   "ports": [
    {
     "name": "requestIn",
     "port_type": "SetpointRequestPort",
     "direction": "in",
     "items": [
      "SetpointRequest"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "Setpoint"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ClimateUserInterface",
   "usage_name": "userInterface",
   "description": "Software screens on the office PC for viewing status and entering setpoints. Presents a limited, uncluttered set of controls.",
   "ports": [
    {
     "name": "screenIn",
     "port_type": "UiRequestPort",
     "direction": "in",
     "items": [
      "UiRequest"
     ]
    },
    {
     "name": "requestOut",
     "port_type": "SetpointRequestPort",
     "direction": "out",
     "items": [
      "SetpointRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Grower",
   "usage_name": "grower",
   "description": "External actor who selects setpoints and monitors the greenhouse.",
   "ports": [],
   "attributes": [],
   "external": true
  },
  {
   "name": "OfficePc",
   "usage_name": "officePc",
   "description": "External office computer on which the grower runs the user interface.",
   "ports": [
    {
     "name": "uiOut",
     "port_type": "UiRequestPort",
     "direction": "out",
     "items": [
      "UiRequest"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "GreenhouseEnvironment",
   "usage_name": "greenhouseEnvironment",
   "description": "External physical greenhouse with temperature, humidity, CO2 and daylight sensors.",
   "ports": [
    {
     "name": "sensorOut",
     "port_type": "SensorDataPort",
     "direction": "out",
     "items": [
      "SensorReading"
     ]
    }
   ],
   "attributes": [],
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
  {
   "name": "sensorFeed",
   "source": "greenhouseEnvironment.sensorOut",
   "target": "climateComputer.sensorIn",
   "description": "Sensor readings for temperature, humidity, CO2 and daylight."
  },
  {
   "name": "ventCommand",
   "source": "climateComputer.ventCmdOut",
   "target": "ventDrive.cmdIn",
   "description": "Normal vent open/close commands."
  },
  {
   "name": "screenCommand",
   "source": "climateComputer.screenCmdOut",
   "target": "energyScreenDrive.cmdIn",
   "description": "Energy screen close command at night."
  },
  {
   "name": "co2Command",
   "source": "climateComputer.co2CmdOut",
   "target": "co2Doser.cmdIn",
   "description": "CO2 dosing command during daylight with vents closed."
  },
  {
   "name": "heartbeatLink",
   "source": "climateComputer.heartbeatOut",
   "target": "failsafeWatchdog.heartbeatIn",
   "description": "Periodic alive signal from the climate computer."
  },
  {
   "name": "failsafeVentOverride",
   "source": "failsafeWatchdog.safeCmdOut",
   "target": "ventDrive.failsafeIn",
   "description": "Moves vents to the safe position on heartbeat timeout."
  },
  {
   "name": "uiToOffice",
   "source": "officePc.uiOut",
   "target": "userInterface.screenIn",
   "description": "Grower interaction from the office PC into the user screens."
  },
  {
   "name": "setpointRequest",
   "source": "userInterface.requestOut",
   "target": "setpointEditor.requestIn",
   "description": "Setpoint change requests entered on the screens."
  },
  {
   "name": "setpointUpdate",
   "source": "setpointEditor.setpointOut",
   "target": "climateComputer.setpointIn",
   "description": "Validated setpoints applied by the climate computer."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "climateComputer"
   ],
   "rationale": "The climate computer holds the day and night temperature setpoints and computes actuator commands to hold them."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "ventDrive"
   ],
   "rationale": "Humidity-triggered vent opening is decided by the climate computer, but the vent drive is the component that physically opens the roof vents."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "energyScreenDrive"
   ],
   "rationale": "The energy screen drive closes the screen on the night command."
  },
  {
   "requirement_id": "CO2",
   "components": [
    "co2Doser"
   ],
   "rationale": "The CO2 doser performs dosing. The daylight and vents-closed condition is enforced by the climate computer's commands."
  },
  {
   "requirement_id": "CO2-2",
   "components": [
    "setpointEditor"
   ],
   "rationale": "The setpoint editor accepts and validates setpoint changes entered from the office PC."
  },
  {
   "requirement_id": "CO2-3",
   "components": [
    "climateComputer"
   ],
   "rationale": "Energy-efficient control strategy such as setpoint scheduling and screen use lies in the climate computer's control logic."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "failsafeWatchdog"
   ],
   "rationale": "The watchdog runs independently of the climate computer, detects its failure through heartbeat loss, and commands the safe vent position."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "userInterface"
   ],
   "rationale": "The software user screens are provided by the climate user interface."
  }
 ],
 "verifications": [
  {
   "name": "verifyTemperatureSetpointTracking",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Simulate greenhouse thermal response and confirm air temperature stays within tolerance of day and night setpoints."
  },
  {
   "name": "verifyHumidityVentOpening",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Inject high humidity readings and confirm the vents open."
  },
  {
   "name": "verifyNightScreenClosure",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Trigger night mode and confirm the energy screen closes."
  },
  {
   "name": "verifyCo2DosingConditions",
   "requirement_ids": [
    "CO2"
   ],
   "method": "test",
   "description": "Confirm CO2 is dosed only in daylight with vents closed and not otherwise."
  },
  {
   "name": "verifySetpointChangeFromOfficePc",
   "requirement_ids": [
    "CO2-2"
   ],
   "method": "demonstration",
   "description": "From the office PC, change day and night setpoints and confirm the climate computer applies them."
  },
  {
   "name": "verifyEnergyConsumption",
   "requirement_ids": [
    "CO2-3"
   ],
   "method": "analysis",
   "description": "Simulate a season with the control strategy and compare energy use against a baseline."
  },
  {
   "name": "verifyVentSafePositionOnFailure",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Stop the heartbeat and confirm the watchdog moves the vents to the safe position within the timeout."
  },
  {
   "name": "inspectUserScreenClarity",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review the user screens against usability heuristics for clarity and uncluttered layout."
  }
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

Model requirements:
- One `requirement <'ID'> name { doc /* original text */ ... }` usage per requirement listed above, using
  exactly these IDs (no additions, no omissions).
- Part definitions, part usages, ports, items, connections/interfaces and attributes from the architecture.
- One `satisfy <requirement> by <system>.<part>;` statement for every allocation in the architecture.
- Verification cases (`verification ... { subject ...; objective { verify <requirement>; } }`) covering
  every requirement according to the architecture's verification entries.
- Measurable constraints from the requirements as attributes / `require constraint` where the subject
  attribute exists. Do not invent values that are not in the requirements.

Return ONLY the SysML v2 model in a single ```sysml code block.

