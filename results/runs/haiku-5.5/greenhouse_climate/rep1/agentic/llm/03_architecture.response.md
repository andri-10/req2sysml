```json
{
  "system_name": "GreenhouseClimateSystem",
  "description": "The GreenhouseClimateSystem regulates greenhouse air temperature to grower-chosen day and night setpoints, controls humidity by opening roof vents, closes the energy screen at night to limit heat loss, and doses CO2 during daylight when the vents are closed. A climate computer hosts the control functions, a setpoint store holds the grower's day and night setpoints, and the grower changes these setpoints from an office PC interface whose screens are kept uncluttered. An independent fail-safe watchdog monitors the climate computer heartbeat and moves the roof vents to a safe position if the computer fails. Control actions are scheduled to minimise energy use. Sensing and actuation of the physical greenhouse, and the grower, are external to the system.",
  "boundary": [
    "Inside: climate computer and its control functions (temperature, ventilation, energy screen, CO2 dosing), setpoint store, fail-safe watchdog, office PC software interface.",
    "Outside: greenhouse physical environment (air, sensors), physical actuators (roof vent motors, energy screen motor, CO2 dosing valve), the grower as the human operator."
  ],
  "components": [
    {
      "name": "GreenhouseEnvironment",
      "usage_name": "greenhouseEnvironment",
      "description": "Physical greenhouse air and its sensors providing temperature, humidity and daylight readings.",
      "parent": null,
      "ports": [
        {"name": "environmentOut", "port_type": "EnvironmentDataPort", "direction": "out", "items": ["EnvironmentReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "GreenhouseActuators",
      "usage_name": "greenhouseActuators",
      "description": "Physical roof vent motors, energy screen motor and CO2 dosing valve that execute commands.",
      "parent": null,
      "ports": [
        {"name": "ventCommandIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]},
        {"name": "screenCommandIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]},
        {"name": "co2CommandIn", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Grower",
      "usage_name": "grower",
      "description": "Human grower who chooses day and night setpoints and monitors the greenhouse from the office PC.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ClimateComputer",
      "usage_name": "climateComputer",
      "description": "Central climate computer that hosts the control functions and their scheduling; it arbitrates actuation so that energy use is minimised and emits a heartbeat for failure detection.",
      "parent": null,
      "ports": [
        {"name": "heartbeatOut", "port_type": "HeartbeatPort", "direction": "out", "items": ["Heartbeat"]}
      ],
      "attributes": [
        {"name": "heartbeatPeriod", "type": "DurationValue", "value": null, "unit": "s", "source_requirement": "R-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SetpointStore",
      "usage_name": "setpointStore",
      "description": "Stores the grower-chosen day and night temperature setpoints and distributes them to the controllers.",
      "parent": "climateComputer",
      "ports": [
        {"name": "setpointIn", "port_type": "SetpointPort", "direction": "in", "items": ["Setpoint"]},
        {"name": "setpointOut", "port_type": "SetpointPort", "direction": "out", "items": ["Setpoint"]}
      ],
      "attributes": [
        {"name": "dayTemperatureSetpoint", "type": "Real", "value": null, "unit": "degC", "source_requirement": "R-001"},
        {"name": "nightTemperatureSetpoint", "type": "Real", "value": null, "unit": "degC", "source_requirement": "R-001"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TemperatureController",
      "usage_name": "temperatureController",
      "description": "Regulates air temperature to the active day or night setpoint by generating ventilation demand.",
      "parent": "climateComputer",
      "ports": [
        {"name": "environmentIn", "port_type": "EnvironmentDataPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "setpointIn", "port_type": "SetpointPort", "direction": "in", "items": ["Setpoint"]},
        {"name": "ventDemandOut", "port_type": "DemandPort", "direction": "out", "items": ["ControlDemand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VentController",
      "usage_name": "ventController",
      "description": "Opens and closes roof vents in response to humidity and temperature demand, and reports vent state.",
      "parent": "climateComputer",
      "ports": [
        {"name": "environmentIn", "port_type": "EnvironmentDataPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "temperatureDemandIn", "port_type": "DemandPort", "direction": "in", "items": ["ControlDemand"]},
        {"name": "ventStateOut", "port_type": "VentStatePort", "direction": "out", "items": ["VentState"]},
        {"name": "ventCommandOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]}
      ],
      "attributes": [
        {"name": "humidityLimit", "type": "Real", "value": null, "unit": "percent", "source_requirement": "R-002"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnergyScreenController",
      "usage_name": "energyScreenController",
      "description": "Closes the energy screen during night periods to reduce heat loss.",
      "parent": "climateComputer",
      "ports": [
        {"name": "environmentIn", "port_type": "EnvironmentDataPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "setpointIn", "port_type": "SetpointPort", "direction": "in", "items": ["Setpoint"]},
        {"name": "screenCommandOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Co2DosingController",
      "usage_name": "co2DosingController",
      "description": "Doses CO2 only during daylight and only while the roof vents are closed.",
      "parent": "climateComputer",
      "ports": [
        {"name": "environmentIn", "port_type": "EnvironmentDataPort", "direction": "in", "items": ["EnvironmentReading"]},
        {"name": "ventStateIn", "port_type": "VentStatePort", "direction": "in", "items": ["VentState"]},
        {"name": "co2CommandOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FailSafeWatchdog",
      "usage_name": "failSafeWatchdog",
      "description": "Independent watchdog outside the climate computer that monitors its heartbeat and commands the roof vents to a safe position on failure.",
      "parent": null,
      "ports": [
        {"name": "heartbeatIn", "port_type": "HeartbeatPort", "direction": "in", "items": ["Heartbeat"]},
        {"name": "safeCommandOut", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]}
      ],
      "attributes": [
        {"name": "safeVentPosition", "type": "Real", "value": null, "unit": "percent", "source_requirement": "R-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OfficeInterface",
      "usage_name": "officeInterface",
      "description": "Software running on the office PC through which the grower changes setpoints and views greenhouse status on clear, uncluttered screens.",
      "parent": null,
      "ports": [
        {"name": "setpointOut", "port_type": "SetpointPort", "direction": "out", "items": ["Setpoint"]},
        {"name": "statusIn", "port_type": "EnvironmentDataPort", "direction": "in", "items": ["EnvironmentReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    }
  ],
  "port_types": [
    "EnvironmentDataPort",
    "SetpointPort",
    "DemandPort",
    "VentStatePort",
    "ActuatorCommandPort",
    "HeartbeatPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "envTemperatureLink", "source": "greenhouseEnvironment.environmentOut", "target": "temperatureController.environmentIn", "interface": null, "description": "Air temperature and humidity readings to temperature control."},
    {"name": "envVentLink", "source": "greenhouseEnvironment.environmentOut", "target": "ventController.environmentIn", "interface": null, "description": "Humidity readings to vent control."},
    {"name": "envScreenLink", "source": "greenhouseEnvironment.environmentOut", "target": "energyScreenController.environmentIn", "interface": null, "description": "Readings for night detection and screen control."},
    {"name": "envCo2Link", "source": "greenhouseEnvironment.environmentOut", "target": "co2DosingController.environmentIn", "interface": null, "description": "Daylight reading for CO2 dosing."},
    {"name": "envOfficeLink", "source": "greenhouseEnvironment.environmentOut", "target": "officeInterface.statusIn", "interface": null, "description": "Status readings displayed to the grower."},
    {"name": "operatorSetpointLink", "source": "officeInterface.setpointOut", "target": "setpointStore.setpointIn", "interface": null, "description": "Grower-chosen day and night setpoints from the office PC."},
    {"name": "setpointTemperatureLink", "source": "setpointStore.setpointOut", "target": "temperatureController.setpointIn", "interface": null, "description": "Active temperature setpoint to temperature control."},
    {"name": "setpointScreenLink", "source": "setpointStore.setpointOut", "target": "energyScreenController.setpointIn", "interface": null, "description": "Day and night setpoint information for screen control."},
    {"name": "temperatureDemandLink", "source": "temperatureController.ventDemandOut", "target": "ventController.temperatureDemandIn", "interface": null, "description": "Ventilation demand from temperature control."},
    {"name": "ventStateLink", "source": "ventController.ventStateOut", "target": "co2DosingController.ventStateIn", "interface": null, "description": "Vent open or closed state, used to permit CO2 dosing."},
    {"name": "ventCommandLink", "source": "ventController.ventCommandOut", "target": "greenhouseActuators.ventCommandIn", "interface": null, "description": "Roof vent commands from normal control."},
    {"name": "screenCommandLink", "source": "energyScreenController.screenCommandOut", "target": "greenhouseActuators.screenCommandIn", "interface": null, "description": "Energy screen commands."},
    {"name": "co2CommandLink", "source": "co2DosingController.co2CommandOut", "target": "greenhouseActuators.co2CommandIn", "interface": null, "description": "CO2 dosing commands."},
    {"name": "heartbeatLink", "source": "climateComputer.heartbeatOut", "target": "failSafeWatchdog.heartbeatIn", "interface": null, "description": "Heartbeat from the climate computer to the independent watchdog."},
    {"name": "failSafeVentLink", "source": "failSafeWatchdog.safeCommandOut", "target": "greenhouseActuators.ventCommandIn", "interface": null, "description": "Safe-position vent command issued when the climate computer fails; overrides normal vent commands."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["temperatureController", "setpointStore"], "rationale": "Temperature controller regulates air temperature to the active setpoint; the setpoint store holds the day and night setpoints it tracks. Genuinely shared."},
    {"requirement_id": "R-002", "components": ["ventController"], "rationale": "Vent controller opens roof vents when humidity exceeds its limit."},
    {"requirement_id": "R-003", "components": ["energyScreenController"], "rationale": "Energy screen controller closes the screen at night to reduce heat loss."},
    {"requirement_id": "CO2", "components": ["co2DosingController"], "rationale": "CO2 dosing controller doses only in daylight and only when vents are reported closed."},
    {"requirement_id": "CO2-2", "components": ["officeInterface"], "rationale": "Office PC interface is the grower's means to change setpoints; the store receives them through the operatorSetpointLink."},
    {"requirement_id": "CO2-3", "components": ["climateComputer"], "rationale": "The climate computer schedules and arbitrates actuation (time-gated screen, daylight-only dosing, vent demand only when needed) to minimise energy use."},
    {"requirement_id": "R-007", "components": ["failSafeWatchdog"], "rationale": "Independent watchdog detects loss of the climate computer heartbeat and drives the vents to the safe position; independence keeps it working if the computer fails."},
    {"requirement_id": "R-008", "components": ["officeInterface"], "rationale": "Clarity and uncluttered layout of the software screens are properties of the office PC interface."}
  ],
  "verifications": [
    {"name": "setpointTrackingTest", "requirement_ids": ["R-001"], "method": "test", "description": "In a simulated greenhouse, verify that air temperature converges to the day setpoint in daytime and the night setpoint at night."},
    {"name": "humidityVentOpeningTest", "requirement_ids": ["R-002"], "method": "test", "description": "Inject humidity above the limit and verify that the roof vents open."},
    {"name": "nightScreenClosureTest", "requirement_ids": ["R-003"], "method": "test", "description": "Simulate the transition to night and verify the energy screen closes."},
    {"name": "daylightCo2DosingTest", "requirement_ids": ["CO2"], "method": "test", "description": "Verify CO2 is dosed only when daylight is detected and the vents are closed, and never while vents are open."},
    {"name": "officeSetpointDemonstration", "requirement_ids": ["CO2-2"], "method": "demonstration", "description": "From the office PC, change day and night setpoints and show the store and controllers adopt them."},
    {"name": "energyUseAnalysis", "requirement_ids": ["CO2-3"], "method": "analysis", "description": "Estimate and compare actuator energy use of the scheduling policy against a baseline over a representative day."},
    {"name": "computerFailureFaultInjectionTest", "requirement_ids": ["R-007"], "method": "test", "description": "Stop the climate computer heartbeat and verify the watchdog moves the vents to the safe position within the required time."},
    {"name": "screenUsabilityInspection", "requirement_ids": ["R-008"], "method": "inspection", "description": "Review office PC screens against a usability checklist for clarity and absence of overloading."}
  ],
  "assumptions": [
    "No heating actuator is specified; temperature is regulated only through roof vents and the energy screen.",
    "Daylight and night are detected from the greenhouse environment sensors (solar radiation or light level); the detection threshold is not specified.",
    "Setpoints are single values per period (day and night) for temperature; no separate CO2 setpoint is specified, so CO2 dosing is gated only by daylight and vent state.",
    "Humidity limit, safe vent position and heartbeat period are not specified and are left as attributes without values.",
    "The fail-safe watchdog is a separate hardware or firmware element independent of the climate computer software, so it can act when the computer fails.",
    "The safe-position vent command from the watchdog takes priority over normal vent commands on the shared actuator port.",
    "The office PC interface communicates with the climate computer over a local network; communication protocol and latency are not specified.",
    "The grower is the only user of the office PC interface; no multi-user access control is required.",
    "Energy minimisation is realised through scheduling and gating of actuation rather than through a dedicated energy model or optimisation algorithm.",
    "Sensor and actuator fault handling beyond the climate computer failure case is not in scope of the given requirements."
  ]
}
```