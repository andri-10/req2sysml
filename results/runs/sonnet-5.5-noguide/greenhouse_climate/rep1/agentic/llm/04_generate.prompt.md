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
  "normalized_text": "The system shall keep the greenhouse air temperature at the grower-chosen setpoint for day and night.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The roof vents shall open when the humidity is too high.",
  "normalized_text": "The system shall open the roof vents when the humidity is too high.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The energy screen shall close at night to reduce heat loss.",
  "normalized_text": "The system shall close the energy screen at night to reduce heat loss.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2",
  "original_text": "CO2 shall be dosed during daylight when the vents are closed.",
  "normalized_text": "The system shall dose CO2 during daylight when the vents are closed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-2",
  "original_text": "The grower shall be able to change setpoints from the office PC.",
  "normalized_text": "The system shall allow the grower to change setpoints from the office PC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-3",
  "original_text": "The system should use as little energy as possible.",
  "normalized_text": "The system should use as little energy as possible.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "If the climate computer fails, the vents shall move to a safe position.",
  "normalized_text": "If the climate computer fails, the system shall move the vents to a safe position.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "The screens of the software should be clear and not overloaded.",
  "normalized_text": "The system's software screens should be clear and not overloaded.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "GreenhouseClimateControlSystem",
 "description": "A minimal logical architecture for greenhouse climate control. A central ClimateController reads air temperature, humidity and outdoor light from sensors and receives grower setpoints from a SetpointUi used at the office PC. It commands the heating, roof vents, energy screen and CO2 doser to hold the temperature setpoint day and night, vent on high humidity, close the screen at night and dose CO2 in daylight with closed vents. An independent VentFailsafeMonitor supervises a heartbeat from the controller and drives the vents to a safe position if the controller fails. Energy use is minimised inside the controller's control strategy rather than by a separate component.",
 "boundary": [
  "Inside: SetpointUi, ClimateController, VentFailsafeMonitor, AirTemperatureSensor, HumiditySensor, LightSensor, HeatingActuator, VentActuator, ScreenActuator, Co2Doser.",
  "Outside: the Grower (external actor), the physical greenhouse environment (air, crop, weather, sunlight), and the energy and CO2 supply infrastructure (boiler/heat source, CO2 supply), which are treated as given.",
  "The office PC is treated as the hosting platform for SetpointUi and is not modelled as a separate component."
 ],
 "components": [
  {
   "name": "Grower",
   "usage_name": "grower",
   "description": "External actor who chooses and changes setpoints from the office PC.",
   "ports": [
    {
     "name": "uiPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "GrowerInput",
      "DisplayContent"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SetpointUi",
   "usage_name": "setpointUi",
   "description": "Office PC software through which the grower views and changes setpoints. Screens are kept clear and uncluttered, showing only the setpoints and status the grower needs.",
   "ports": [
    {
     "name": "growerPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "GrowerInput",
      "DisplayContent"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "SetpointSet"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxItemsPerScreen",
     "type": "Integer",
     "source_requirement": "R-008"
    }
   ],
   "external": false
  },
  {
   "name": "ClimateController",
   "usage_name": "climateController",
   "description": "The climate computer. Runs the control logic for temperature, humidity venting, energy screen scheduling and CO2 dosing, uses the energy-minimising strategy, and emits a heartbeat for supervision.",
   "ports": [
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "SetpointSet"
     ]
    },
    {
     "name": "temperatureIn",
     "port_type": "SensorSignalPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "humidityIn",
     "port_type": "SensorSignalPort",
     "direction": "in",
     "items": [
      "HumidityReading"
     ]
    },
    {
     "name": "lightIn",
     "port_type": "SensorSignalPort",
     "direction": "in",
     "items": [
      "LightLevelReading"
     ]
    },
    {
     "name": "heatOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "HeatCommand"
     ]
    },
    {
     "name": "ventOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "VentCommand"
     ]
    },
    {
     "name": "screenOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ScreenCommand"
     ]
    },
    {
     "name": "co2Out",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "Co2DoseCommand"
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
     "name": "airTemperatureSetpointDay",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "airTemperatureSetpointNight",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "humidityHighLimit",
     "type": "Real",
     "unit": "percent",
     "source_requirement": "R-002"
    },
    {
     "name": "daylightThreshold",
     "type": "Real",
     "unit": "W/m2",
     "source_requirement": "CO2"
    },
    {
     "name": "nightThreshold",
     "type": "Real",
     "unit": "W/m2",
     "source_requirement": "R-003"
    },
    {
     "name": "heartbeatPeriod",
     "type": "DurationValue",
     "unit": "s",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "VentFailsafeMonitor",
   "usage_name": "ventFailsafeMonitor",
   "description": "Independent supervisor that monitors the controller heartbeat. On loss of heartbeat it commands the vents to the safe position, independent of the climate computer.",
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
     "name": "safeOut",
     "port_type": "SafeCommandPort",
     "direction": "out",
     "items": [
      "SafePositionCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "heartbeatTimeout",
     "type": "DurationValue",
     "unit": "s",
     "source_requirement": "R-007"
    },
    {
     "name": "safeVentPosition",
     "type": "String",
     "value": "Closed",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "AirTemperatureSensor",
   "usage_name": "airTemperatureSensor",
   "description": "Measures greenhouse air temperature.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "SensorSignalPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "HumiditySensor",
   "usage_name": "humiditySensor",
   "description": "Measures greenhouse relative humidity.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "SensorSignalPort",
     "direction": "out",
     "items": [
      "HumidityReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LightSensor",
   "usage_name": "lightSensor",
   "description": "Measures outdoor light level, used to distinguish day from night.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "SensorSignalPort",
     "direction": "out",
     "items": [
      "LightLevelReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "HeatingActuator",
   "usage_name": "heatingActuator",
   "description": "Supplies heat to the greenhouse air on command (for example, a heating valve or pipe-rail).",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "HeatCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VentActuator",
   "usage_name": "ventActuator",
   "description": "Drives the roof vents. Normally follows controller commands. A safe-position command from the failsafe monitor takes priority.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "VentCommand"
     ]
    },
    {
     "name": "safeIn",
     "port_type": "SafeCommandPort",
     "direction": "in",
     "items": [
      "SafePositionCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ScreenActuator",
   "usage_name": "screenActuator",
   "description": "Opens and closes the energy screen on command.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ScreenCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Co2Doser",
   "usage_name": "co2Doser",
   "description": "Injects CO2 into the greenhouse air on command.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "Co2DoseCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  }
 ],
 "port_types": [
  "UserInteractionPort",
  "SetpointPort",
  "SensorSignalPort",
  "ActuatorCommandPort",
  "HeartbeatPort",
  "SafeCommandPort"
 ],
 "interfaces": [
  "UserInteractionInterface",
  "SetpointInterface",
  "SensorSignalInterface",
  "ActuatorCommandInterface",
  "HeartbeatInterface",
  "SafeCommandInterface"
 ],
 "connections": [
  {
   "name": "growerToUi",
   "source": "grower.uiPort",
   "target": "setpointUi.growerPort",
   "interface": "UserInteractionInterface",
   "description": "Grower enters setpoints and sees status on the office PC."
  },
  {
   "name": "uiToController",
   "source": "setpointUi.setpointOut",
   "target": "climateController.setpointIn",
   "interface": "SetpointInterface",
   "description": "Setpoints are sent to the climate controller."
  },
  {
   "name": "temperatureToController",
   "source": "airTemperatureSensor.readingOut",
   "target": "climateController.temperatureIn",
   "interface": "SensorSignalInterface",
   "description": "Air temperature measurement."
  },
  {
   "name": "humidityToController",
   "source": "humiditySensor.readingOut",
   "target": "climateController.humidityIn",
   "interface": "SensorSignalInterface",
   "description": "Humidity measurement."
  },
  {
   "name": "lightToController",
   "source": "lightSensor.readingOut",
   "target": "climateController.lightIn",
   "interface": "SensorSignalInterface",
   "description": "Light level for day/night determination."
  },
  {
   "name": "controllerToHeating",
   "source": "climateController.heatOut",
   "target": "heatingActuator.commandIn",
   "interface": "ActuatorCommandInterface",
   "description": "Heating command."
  },
  {
   "name": "controllerToVents",
   "source": "climateController.ventOut",
   "target": "ventActuator.commandIn",
   "interface": "ActuatorCommandInterface",
   "description": "Vent position command."
  },
  {
   "name": "controllerToScreen",
   "source": "climateController.screenOut",
   "target": "screenActuator.commandIn",
   "interface": "ActuatorCommandInterface",
   "description": "Energy screen command."
  },
  {
   "name": "controllerToCo2",
   "source": "climateController.co2Out",
   "target": "co2Doser.commandIn",
   "interface": "ActuatorCommandInterface",
   "description": "CO2 dosing command."
  },
  {
   "name": "controllerHeartbeat",
   "source": "climateController.heartbeatOut",
   "target": "ventFailsafeMonitor.heartbeatIn",
   "interface": "HeartbeatInterface",
   "description": "Liveness signal supervised by the failsafe monitor."
  },
  {
   "name": "failsafeToVents",
   "source": "ventFailsafeMonitor.safeOut",
   "target": "ventActuator.safeIn",
   "interface": "SafeCommandInterface",
   "description": "Safe-position override for the vents."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "climateController",
    "airTemperatureSensor",
    "heatingActuator"
   ],
   "rationale": "The controller regulates air temperature to the setpoint (day and night) using the temperature measurement and heating actuation."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "climateController",
    "humiditySensor",
    "ventActuator"
   ],
   "rationale": "The controller compares measured humidity with the limit and commands the vents open."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "climateController",
    "lightSensor",
    "screenActuator"
   ],
   "rationale": "The controller determines night from the light level and commands the energy screen closed."
  },
  {
   "requirement_id": "CO2",
   "components": [
    "climateController",
    "co2Doser"
   ],
   "rationale": "The controller doses CO2 only in daylight with the vents closed. The doser performs the dosing."
  },
  {
   "requirement_id": "CO2-2",
   "components": [
    "setpointUi"
   ],
   "rationale": "The office PC software lets the grower change setpoints and forwards them to the controller."
  },
  {
   "requirement_id": "CO2-3",
   "components": [
    "climateController"
   ],
   "rationale": "The control strategy (screen use, avoiding simultaneous heating and venting, and dosing only when useful) minimises energy use."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "ventFailsafeMonitor",
    "ventActuator"
   ],
   "rationale": "An independent monitor detects controller failure and overrides the vent actuator to the safe position, so the safety function does not depend on the failed computer."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "setpointUi"
   ],
   "rationale": "Screen design is a property of the user interface software."
  }
 ],
 "verifications": [
  {
   "name": "verifyTemperatureHolding",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Apply day and night setpoints with disturbances (outdoor temperature changes) and check that air temperature stays within the agreed tolerance of the setpoint."
  },
  {
   "name": "verifyHumidityVenting",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Raise the humidity signal above the limit and check that the vent command opens the vents."
  },
  {
   "name": "verifyNightScreen",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Simulate light level falling below the night threshold and check that the screen closes."
  },
  {
   "name": "verifyCo2Dosing",
   "requirement_ids": [
    "CO2"
   ],
   "method": "test",
   "description": "Check that CO2 is dosed only when it is daylight and the vents are closed, and not in the other combinations of light and vent state."
  },
  {
   "name": "verifySetpointChange",
   "requirement_ids": [
    "CO2-2"
   ],
   "method": "demonstration",
   "description": "Grower changes a setpoint at the office PC and the new value is seen to take effect in the controller."
  },
  {
   "name": "verifyEnergyUse",
   "requirement_ids": [
    "CO2-3"
   ],
   "method": "analysis",
   "description": "Compare the energy consumption of the control strategy with a baseline strategy in simulation or on logged data, for the same climate outcome."
  },
  {
   "name": "verifyFailsafeVents",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Stop the controller heartbeat (power off or hang the controller) and check that the vents reach the safe position within the timeout."
  },
  {
   "name": "verifyScreenUsability",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review screens against a usability checklist and with grower feedback sessions, checking for clear layout and limited items per screen."
  }
 ],
 "assumptions": [
  "The greenhouse has a single climate zone, so one set of sensors and actuators is used.",
  "Day and night are determined from a light sensor with thresholds. A clock or sunrise/sunset schedule could be used instead.",
  "Air temperature is raised by heating and lowered by venting. No active cooling is included because none is required.",
  "Humidity is controlled only by opening the vents. No dehumidifier is included.",
  "CO2 is dosed with an on/off or rate command and no CO2 concentration sensor is included, because the requirements give no CO2 target. Adding one would be an extension.",
  "The controller knows the vent state from its own commands, so no vent position feedback sensor is modelled.",
  "The safe vent position is 'Closed', which protects against rain and cold. The actual position needs confirmation by the grower.",
  "The failsafe monitor is independent of the climate computer (a separate watchdog) so that R-007 still holds when the computer fails. Its heartbeat timeout is not specified.",
  "Numeric thresholds (humidity limit, daylight and night light thresholds, heartbeat timeout, temperature tolerance) are not given and are left as null, to be set during detailed design or commissioning.",
  "Minimising energy (CO2-3) is a non-functional goal realised in the controller's strategy, as a 'should' without a numeric target. The verification is therefore comparative.",
  "The office PC is treated as the platform hosting SetpointUi and is not a separate component. The link between the office PC and the climate computer is an abstract setpoint interface, with no network or protocol chosen.",
  "Heat and CO2 supply sources are outside the boundary and always available."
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

