```json
{
  "system_name": "ThemasSystem",
  "description": "THEMAS is a thermostat-based heating and cooling control system that runs on Microsoft Windows NT. It reads temperatures from field thermostats, validates them against a valid range and a 3 degree Fahrenheit deviation bound, and raises alarms for invalid or overtemperature readings. It controls a bounded set of heating and cooling units, starting from an all-off state at initialization and enforcing a maximum number of simultaneously active units. Denied unit requests are logged as events. A supervisor can change thermostat setpoints and request a twelve-month operational history or a monthly statistical summary.",
  "boundary": [
    "Inside: themas root (Windows NT runtime), thermostatRegistry, temperatureMonitor, hvacController, heatingCoolingUnit, eventLogger, supervisorConsole",
    "Outside: thermostat field devices (external, reporting temperatures and identified by the registry), supervisor (external human actor who operates the console)",
    "Outside: the Windows NT operating system itself, which hosts THEMAS but is not designed by it"
  ],
  "components": [
    {
      "name": "ThemasSystem",
      "usage_name": "themas",
      "description": "Root system of interest. Represents the THEMAS software deployed on Microsoft Windows NT and owns all internal subcomponents.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "operatingSystem", "type": "String", "value": "Microsoft Windows NT", "unit": null, "source_requirement": "R-001"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ThermostatRegistry",
      "usage_name": "thermostatRegistry",
      "description": "Holds the unique identifier and current temperature setpoint of every thermostat defined in THEMAS. Accepts setpoint changes and exposes thermostat records to the controller.",
      "parent": "themas",
      "ports": [
        {"name": "setpointIn", "port_type": "SetpointPort", "direction": "in", "items": ["TemperatureSetpoint"]},
        {"name": "registryPort", "port_type": "RegistryPort", "direction": "out", "items": ["ThermostatRecord"]}
      ],
      "attributes": [
        {"name": "thermostatId", "type": "String", "value": null, "unit": null, "source_requirement": "R-003"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TemperatureMonitor",
      "usage_name": "temperatureMonitor",
      "description": "Receives raw thermostat readings, rejects readings outside the valid range, checks the deviation bound, detects overtemperature, and raises alarms for invalid or out-of-limit values.",
      "parent": "themas",
      "ports": [
        {"name": "sensorIn", "port_type": "SensorFeedPort", "direction": "in", "items": ["TemperatureReading"]},
        {"name": "validatedOut", "port_type": "ValidReadingPort", "direction": "out", "items": ["TemperatureReading"]},
        {"name": "alarmOut", "port_type": "EventPort", "direction": "out", "items": ["AlarmCondition"]}
      ],
      "attributes": [
        {"name": "maxDeviation", "type": "Real", "value": 3, "unit": "degrees Fahrenheit", "source_requirement": "R-005"},
        {"name": "validRangeLimit", "type": "Real", "value": null, "unit": "degrees Fahrenheit", "source_requirement": "R-007"},
        {"name": "overtemperatureLimit", "type": "Real", "value": null, "unit": "degrees Fahrenheit", "source_requirement": "R-008"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HvacController",
      "usage_name": "hvacController",
      "description": "Controls heating and cooling units. On initialization it turns all units off, then scans thermostat settings and activates units as needed. It enforces the maximum number of simultaneously active units, activates units when temperature exceeds setpoint by a predefined amount, and emits an event when a unit request is denied.",
      "parent": "themas",
      "ports": [
        {"name": "validatedIn", "port_type": "ValidReadingPort", "direction": "in", "items": ["TemperatureReading"]},
        {"name": "registryIn", "port_type": "RegistryPort", "direction": "in", "items": ["ThermostatRecord"]},
        {"name": "unitLink", "port_type": "ActuatorCommandPort", "direction": "inout", "items": ["UnitCommand", "CommandResponse"]},
        {"name": "eventOut", "port_type": "EventPort", "direction": "out", "items": ["SystemEvent"]}
      ],
      "attributes": [
        {"name": "maxUnitsOn", "type": "Integer", "value": null, "unit": null, "source_requirement": "R-004"},
        {"name": "activationDelta", "type": "Real", "value": null, "unit": "degrees Fahrenheit", "source_requirement": "R-009"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HeatingCoolingUnit",
      "usage_name": "heatingCoolingUnit",
      "description": "A heating or cooling unit defined as part of THEMAS. Accepts on and off commands and reports whether each command was accepted.",
      "parent": "themas",
      "ports": [
        {"name": "controlLink", "port_type": "ActuatorCommandPort", "direction": "inout", "items": ["UnitCommand", "CommandResponse"]}
      ],
      "attributes": [],
      "multiplicity": "*",
      "external": false
    },
    {
      "name": "EventLogger",
      "usage_name": "eventLogger",
      "description": "Records system events and alarm conditions. Maintains the operational history for the past twelve months and produces the statistical summary for a selected month.",
      "parent": "themas",
      "ports": [
        {"name": "eventIn", "port_type": "EventPort", "direction": "in", "items": ["SystemEvent", "AlarmCondition"]},
        {"name": "reportPort", "port_type": "ReportPort", "direction": "inout", "items": ["ReportRequest", "OperationalHistory", "StatisticalSummary"]}
      ],
      "attributes": [
        {"name": "historyPeriod", "type": "Integer", "value": 12, "unit": "months", "source_requirement": "R-014"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SupervisorConsole",
      "usage_name": "supervisorConsole",
      "description": "Supervisor-facing interface. Lets the supervisor change any thermostat setpoint and select between the operational history report and the monthly statistical summary.",
      "parent": "themas",
      "ports": [
        {"name": "supervisorLink", "port_type": "SupervisorCommandPort", "direction": "inout", "items": ["SetpointChangeRequest", "ReportRequest"]},
        {"name": "setpointOut", "port_type": "SetpointPort", "direction": "out", "items": ["TemperatureSetpoint"]},
        {"name": "reportLink", "port_type": "ReportPort", "direction": "inout", "items": ["ReportRequest", "OperationalHistory", "StatisticalSummary"]}
      ],
      "attributes": [
        {"name": "reportTypeCount", "type": "Integer", "value": 2, "unit": null, "source_requirement": "R-014"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ThermostatDevice",
      "usage_name": "thermostat",
      "description": "External field thermostat that reports measured temperature to THEMAS. Its setpoint is changed through THEMAS.",
      "parent": null,
      "ports": [
        {"name": "reportOut", "port_type": "SensorFeedPort", "direction": "out", "items": ["TemperatureReading"]}
      ],
      "attributes": [],
      "multiplicity": "*",
      "external": true
    },
    {
      "name": "Supervisor",
      "usage_name": "supervisor",
      "description": "Human operator who changes thermostat setpoints and requests reports.",
      "parent": null,
      "ports": [
        {"name": "interaction", "port_type": "SupervisorCommandPort", "direction": "inout", "items": ["SetpointChangeRequest", "ReportRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "SensorFeedPort",
    "ValidReadingPort",
    "SetpointPort",
    "RegistryPort",
    "ActuatorCommandPort",
    "EventPort",
    "ReportPort",
    "SupervisorCommandPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "thermostatReadings",
      "source": "thermostat.reportOut",
      "target": "temperatureMonitor.sensorIn",
      "interface": null,
      "description": "Raw temperature readings from field thermostats enter the monitor for validation."
    },
    {
      "name": "validatedReadings",
      "source": "temperatureMonitor.validatedOut",
      "target": "hvacController.validatedIn",
      "interface": null,
      "description": "Only readings within the valid range are forwarded to the controller."
    },
    {
      "name": "registryLink",
      "source": "thermostatRegistry.registryPort",
      "target": "hvacController.registryIn",
      "interface": null,
      "description": "Thermostat identifiers and setpoints are provided to the controller for the initialization scan and control decisions."
    },
    {
      "name": "unitControl",
      "source": "hvacController.unitLink",
      "target": "heatingCoolingUnit.controlLink",
      "interface": null,
      "description": "On and off commands to heating and cooling units, with accept or deny responses."
    },
    {
      "name": "alarmEvents",
      "source": "temperatureMonitor.alarmOut",
      "target": "eventLogger.eventIn",
      "interface": null,
      "description": "Invalid-value and overtemperature alarm conditions are recorded."
    },
    {
      "name": "controllerEvents",
      "source": "hvacController.eventOut",
      "target": "eventLogger.eventIn",
      "interface": null,
      "description": "Denied unit requests are recorded as system events."
    },
    {
      "name": "setpointChange",
      "source": "supervisorConsole.setpointOut",
      "target": "thermostatRegistry.setpointIn",
      "interface": null,
      "description": "Supervisor-initiated setpoint changes are applied to the registry."
    },
    {
      "name": "reportRequests",
      "source": "supervisorConsole.reportLink",
      "target": "eventLogger.reportPort",
      "interface": null,
      "description": "Report selection is passed to the logger, which returns the requested report."
    },
    {
      "name": "supervisorInteraction",
      "source": "supervisor.interaction",
      "target": "supervisorConsole.supervisorLink",
      "interface": null,
      "description": "Supervisor commands and report selections enter THEMAS through the console."
    }
  ],
  "allocations": [
    {
      "requirement_id": "R-001",
      "components": ["themas"],
      "rationale": "Platform portability is a property of the system as a whole, so it is allocated to the root system that runs on Windows NT."
    },
    {
      "requirement_id": "R-002",
      "components": ["hvacController"],
      "rationale": "The controller is the component that commands the heating and cooling units."
    },
    {
      "requirement_id": "R-003",
      "components": ["thermostatRegistry"],
      "rationale": "The registry owns thermostat identity and ensures each thermostat has a unique identifier."
    },
    {
      "requirement_id": "R-004",
      "components": ["hvacController"],
      "rationale": "The controller decides which units may be on and enforces the maximum simultaneous active count."
    },
    {
      "requirement_id": "R-005",
      "components": ["temperatureMonitor"],
      "rationale": "The monitor checks that reported temperatures stay within the 3 degree Fahrenheit deviation bound."
    },
    {
      "requirement_id": "R-006",
      "components": ["hvacController"],
      "rationale": "The controller performs the initialization sequence: all units off, then a scan of thermostat settings to decide activations."
    },
    {
      "requirement_id": "R-007",
      "components": ["temperatureMonitor"],
      "rationale": "Range validation of reported temperatures happens in the monitor before any value reaches control."
    },
    {
      "requirement_id": "R-008",
      "components": ["temperatureMonitor"],
      "rationale": "The monitor evaluates reported temperatures against the overtemperature limits."
    },
    {
      "requirement_id": "R-009",
      "components": ["hvacController"],
      "rationale": "The controller compares current temperature with setpoint and activates the appropriate unit when the predefined threshold is exceeded."
    },
    {
      "requirement_id": "R-010",
      "components": ["hvacController", "eventLogger"],
      "rationale": "Shared: the controller generates the event when a request is denied, and the event logger records it."
    },
    {
      "requirement_id": "R-011",
      "components": ["temperatureMonitor"],
      "rationale": "The monitor detects invalid reported values and raises the alarm condition."
    },
    {
      "requirement_id": "R-012",
      "components": ["temperatureMonitor"],
      "rationale": "The monitor detects reported temperatures beyond the defined limits and raises the alarm condition."
    },
    {
      "requirement_id": "R-013",
      "components": ["supervisorConsole", "thermostatRegistry"],
      "rationale": "Shared: the console provides the supervisor mechanism to change a setpoint, and the registry applies the change to the thermostat record."
    },
    {
      "requirement_id": "R-014",
      "components": ["eventLogger", "supervisorConsole"],
      "rationale": "Shared: the logger produces the twelve-month history and monthly summary, and the console lets the supervisor select between them."
    }
  ],
  "verifications": [
    {
      "name": "verifyWindowsNtDeployment",
      "requirement_ids": ["R-001"],
      "method": "inspection",
      "description": "Inspect the build and deployment configuration to confirm the system targets and runs on Microsoft Windows NT."
    },
    {
      "name": "verifyUnitControl",
      "requirement_ids": ["R-002"],
      "method": "test",
      "description": "Command each defined heating and cooling unit on and off through the controller and confirm the unit state changes."
    },
    {
      "name": "verifyUniqueThermostatIds",
      "requirement_ids": ["R-003"],
      "method": "test",
      "description": "Register multiple thermostats, including an attempted duplicate, and confirm each identifier is unique and the duplicate is rejected."
    },
    {
      "name": "verifyMaxActiveUnits",
      "requirement_ids": ["R-004"],
      "method": "test",
      "description": "Request more units than the configured maximum and confirm that no more than the maximum are active at any time."
    },
    {
      "name": "verifyTemperatureDeviation",
      "requirement_ids": ["R-005"],
      "method": "test",
      "description": "Inject reference temperatures and confirm the reported value deviates by no more than 3 degrees Fahrenheit."
    },
    {
      "name": "verifyInitializationSequence",
      "requirement_ids": ["R-006"],
      "method": "demonstration",
      "description": "Power-cycle THEMAS and confirm all units are turned off first, then thermostat settings are checked and the required units are activated."
    },
    {
      "name": "verifyValidRangeFilter",
      "requirement_ids": ["R-007"],
      "method": "test",
      "description": "Send readings inside and outside the valid range and confirm only in-range readings drive control."
    },
    {
      "name": "verifyOvertemperatureDetection",
      "requirement_ids": ["R-008"],
      "method": "test",
      "description": "Apply reported and setpoint-changed values above and below the overtemperature limits and confirm correct detection."
    },
    {
      "name": "verifyActivationThreshold",
      "requirement_ids": ["R-009"],
      "method": "test",
      "description": "Raise the temperature above the setpoint by the predefined amount and confirm the appropriate unit is activated."
    },
    {
      "name": "verifyDeniedRequestEvent",
      "requirement_ids": ["R-010"],
      "method": "test",
      "description": "Force a unit activation request to be denied and confirm an event is generated and stored in the log."
    },
    {
      "name": "verifyInvalidReadingAlarm",
      "requirement_ids": ["R-011"],
      "method": "test",
      "description": "Report invalid temperature values and confirm an alarm condition is raised for each."
    },
    {
      "name": "verifyOutOfLimitAlarm",
      "requirement_ids": ["R-012"],
      "method": "test",
      "description": "Report temperatures beyond the defined limits and confirm an alarm condition is raised."
    },
    {
      "name": "verifySetpointChange",
      "requirement_ids": ["R-013"],
      "method": "demonstration",
      "description": "Using the supervisor console, change the setpoint of each thermostat and confirm the new setpoint is applied."
    },
    {
      "name": "verifyReportSelection",
      "requirement_ids": ["R-014"],
      "method": "demonstration",
      "description": "Select the twelve-month operational history and the monthly statistical summary in the console and confirm both reports return correct data."
    }
  ],
  "assumptions": [
    "The heating and cooling units are treated as internal components of THEMAS because R-002 describes them as defined as part of the system, and the thermostats are treated as external field devices.",
    "The valid temperature range, the overtemperature limits, and the predefined activation delta are not given numerically in the requirements, so they are left unset.",
    "The maximum number of simultaneously active units is not given, so it is left unset.",
    "Thermostat readings are sent directly from thermostats to the temperature monitor and are not routed through the registry; the registry holds identity and setpoint only.",
    "Event logging is shared by the temperature monitor and the controller through the same event port of the logger.",
    "The statistical summary is assumed to be computed from the logged data by the event logger rather than by a separate reporting component.",
    "Alarm conditions are assumed to be stored in the same log as events and are not routed to a separate alarm handler.",
    "The supervisor interacts with THEMAS through a single console interface; the requirements do not specify the medium (GUI, command line, or other).",
    "Initialization is assumed to be triggered by the system start-up, and the initialization sequence is owned by the controller.",
    "The Windows NT operating system is treated as the host platform and is not modelled as an internal component."
  ]
}
```