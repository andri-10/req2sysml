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
  "original_text": "The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.",
  "normalized_text": "The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.",
  "type": "non-functional",
  "subtype": "portability",
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system.",
  "normalized_text": "The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.",
  "normalized_text": "Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "original_text": "There shall be a maximum number of heating or cooling units that can be on at any given time.",
  "normalized_text": "The THEMAS system shall limit the number of heating or cooling units that are on at any given time to a maximum number.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.",
  "normalized_text": "The THEMAS system shall ensure that the deviation of the temperature reported by a given thermostat does not exceed 3 degrees Fahrenheit.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "temperature deviation",
    "operator": "<=",
    "value": "3",
    "unit": "degrees Fahrenheit",
    "source_quote": "shall not exceed a maximum deviation value of 3 degrees Fahrenheit",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-006",
  "original_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.",
  "normalized_text": "When the THEMAS system is initialized, the THEMAS system shall first turn off all heating and cooling units, then check all thermostats and determine whether any thermostat setting requires a heating or cooling unit to be turned on.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
  "normalized_text": "The THEMAS system shall respond only to temperatures reported by thermostats that are within the specified valid range.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.",
  "normalized_text": "The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-009",
  "original_text": "When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.",
  "normalized_text": "When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-010",
  "original_text": "When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event.",
  "normalized_text": "When a request to turn on a heating or cooling unit is denied, the THEMAS system shall generate an event and record that event.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-011",
  "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
  "normalized_text": "The THEMAS system shall generate an alarm condition when either an invalid temperature value is reported from a thermostat, or the reported temperature has exceeded the defined limits.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-012",
  "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
  "normalized_text": "The THEMAS system shall provide the supervisor with a mechanism to change the temperature setting of any thermostat in the system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-013",
  "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
  "normalized_text": "The THEMAS system shall provide the ability for the supervisor to select between two report types: 1) the operational history of the THEMAS system for the past twelve months, and 2) a statistical summary for any selected month.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ThemasSystem",
 "description": "THEMAS is a supervised heating and cooling control system that runs on Microsoft Windows NT. It reads temperatures from a set of uniquely identified thermostats, rejects invalid readings, and determines when a heating or cooling unit must be activated to bring the measured temperature toward the thermostat setting. It limits how many units run concurrently, applies a fixed initialization sequence, raises alarms for invalid or over-limit temperatures, records denied unit requests as events, lets the supervisor change thermostat settings, and produces a twelve-month operational history or a monthly statistical summary.",
 "boundary": [
  "Inside: ThermostatManager, TemperatureMonitor, HvacUnitController, EventRecorder, ReportGenerator, SupervisorConsole, and the THEMAS software running on Windows NT.",
  "Outside: the physical thermostats, the heating and cooling units themselves, the supervisor (human operator), and the Windows NT operating system."
 ],
 "components": [
  {
   "name": "ThemasSystem",
   "usage_name": "themas",
   "description": "Top-level THEMAS system of interest, containing all internal components. Carries the platform requirement.",
   "ports": [],
   "attributes": [
    {
     "name": "targetOperatingSystem",
     "type": "String",
     "value": "Microsoft Windows NT",
     "source_requirement": "R-001"
    }
   ],
   "external": false
  },
  {
   "name": "ThermostatManager",
   "usage_name": "thermostatManager",
   "description": "Maintains the registry of thermostats and their unique identifiers, receives readings, validates them against the valid range and the deviation limit, and forwards valid readings and settings. Applies supervisor setting changes to the addressed thermostat.",
   "parent": "themas",
   "ports": [
    {
     "name": "readingIn",
     "port_type": "ReadingPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "readingOut",
     "port_type": "ReadingPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "settingOut",
     "port_type": "SettingPort",
     "direction": "out",
     "items": [
      "ThermostatSetting"
     ]
    },
    {
     "name": "setpointCmdIn",
     "port_type": "SettingPort",
     "direction": "in",
     "items": [
      "SetpointCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxDeviation",
     "type": "Real",
     "value": "3",
     "unit": "degF",
     "source_requirement": "R-005"
    },
    {
     "name": "validRangeMin",
     "type": "Real",
     "unit": "degF",
     "source_requirement": "R-007"
    },
    {
     "name": "validRangeMax",
     "type": "Real",
     "unit": "degF",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "TemperatureMonitor",
   "usage_name": "temperatureMonitor",
   "description": "Evaluates each valid reading against the overtemperature limits and the thermostat setting. Raises alarm conditions for invalid or over-limit temperatures and produces heating or cooling demands when the temperature exceeds the setting by the predefined amount.",
   "parent": "themas",
   "ports": [
    {
     "name": "readingIn",
     "port_type": "ReadingPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "settingIn",
     "port_type": "SettingPort",
     "direction": "in",
     "items": [
      "ThermostatSetting"
     ]
    },
    {
     "name": "demandOut",
     "port_type": "DemandPort",
     "direction": "out",
     "items": [
      "HeatingCoolingDemand"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "AlarmCondition"
     ]
    }
   ],
   "attributes": [
    {
     "name": "overtemperatureLimit",
     "type": "Real",
     "unit": "degF",
     "source_requirement": "R-008"
    },
    {
     "name": "activationOffset",
     "type": "Real",
     "unit": "degF",
     "source_requirement": "R-009"
    }
   ],
   "external": false
  },
  {
   "name": "HvacUnitController",
   "usage_name": "hvacUnitController",
   "description": "Controls the heating and cooling units defined in THEMAS. Runs the initialization sequence, enforces the maximum number of simultaneously active units, activates units on demand, and emits an event when a unit request is denied.",
   "parent": "themas",
   "ports": [
    {
     "name": "demandIn",
     "port_type": "DemandPort",
     "direction": "in",
     "items": [
      "HeatingCoolingDemand"
     ]
    },
    {
     "name": "unitCmdOut",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "UnitCommand"
     ]
    },
    {
     "name": "eventOut",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "SystemEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxConcurrentUnits",
     "type": "Integer",
     "source_requirement": "R-004"
    }
   ],
   "external": false
  },
  {
   "name": "EventRecorder",
   "usage_name": "eventRecorder",
   "description": "Persists system events, including denied unit requests, and retains the operational history needed for reporting.",
   "parent": "themas",
   "ports": [
    {
     "name": "eventIn",
     "port_type": "EventPort",
     "direction": "in",
     "items": [
      "SystemEvent"
     ]
    },
    {
     "name": "historyOut",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "SystemEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "Integer",
     "value": "12",
     "unit": "months",
     "source_requirement": "R-013"
    }
   ],
   "external": false
  },
  {
   "name": "ReportGenerator",
   "usage_name": "reportGenerator",
   "description": "Produces either the twelve-month operational history or a statistical summary for a selected month, based on the supervisor's report request.",
   "parent": "themas",
   "ports": [
    {
     "name": "reportReqIn",
     "port_type": "ReportPort",
     "direction": "in",
     "items": [
      "ReportRequest"
     ]
    },
    {
     "name": "historyIn",
     "port_type": "EventPort",
     "direction": "in",
     "items": [
      "SystemEvent"
     ]
    },
    {
     "name": "reportOut",
     "port_type": "ReportPort",
     "direction": "out",
     "items": [
      "Report"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SupervisorConsole",
   "usage_name": "supervisorConsole",
   "description": "Supervisor-facing interface for changing thermostat settings, requesting reports, and receiving alarms and reports.",
   "parent": "themas",
   "ports": [
    {
     "name": "setpointCmdOut",
     "port_type": "SettingPort",
     "direction": "out",
     "items": [
      "SetpointCommand"
     ]
    },
    {
     "name": "reportReqOut",
     "port_type": "ReportPort",
     "direction": "out",
     "items": [
      "ReportRequest"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "AlarmCondition"
     ]
    },
    {
     "name": "reportIn",
     "port_type": "ReportPort",
     "direction": "in",
     "items": [
      "Report"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Thermostat",
   "usage_name": "thermostat",
   "description": "External temperature sensing and setting device, each with a unique identifier.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "ReadingPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "thermostatId",
     "type": "String",
     "source_requirement": "R-003"
    }
   ],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "HeatingCoolingUnit",
   "usage_name": "heatingCoolingUnit",
   "description": "External heating or cooling equipment controlled by THEMAS.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "UnitCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "Supervisor",
   "usage_name": "supervisor",
   "description": "Human operator who changes thermostat settings, requests reports, and responds to alarms.",
   "ports": [],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "ReadingPort",
  "SettingPort",
  "DemandPort",
  "AlarmPort",
  "CommandPort",
  "EventPort",
  "ReportPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "thermostatReadings",
   "source": "thermostat.readingOut",
   "target": "thermostatManager.readingIn",
   "description": "Raw temperature readings from thermostats."
  },
  {
   "name": "validReadings",
   "source": "thermostatManager.readingOut",
   "target": "temperatureMonitor.readingIn",
   "description": "Readings that passed range and deviation validation."
  },
  {
   "name": "thermostatSettings",
   "source": "thermostatManager.settingOut",
   "target": "temperatureMonitor.settingIn",
   "description": "Current setting for each thermostat."
  },
  {
   "name": "setpointCommands",
   "source": "supervisorConsole.setpointCmdOut",
   "target": "thermostatManager.setpointCmdIn",
   "description": "Supervisor requests to change a thermostat setting."
  },
  {
   "name": "heatingCoolingDemands",
   "source": "temperatureMonitor.demandOut",
   "target": "hvacUnitController.demandIn",
   "description": "Demands for heating or cooling activation."
  },
  {
   "name": "alarmConditions",
   "source": "temperatureMonitor.alarmOut",
   "target": "supervisorConsole.alarmIn",
   "description": "Alarms for invalid or over-limit temperatures."
  },
  {
   "name": "unitCommands",
   "source": "hvacUnitController.unitCmdOut",
   "target": "heatingCoolingUnit.cmdIn",
   "description": "Turn-on and turn-off commands to heating and cooling units."
  },
  {
   "name": "deniedRequestEvents",
   "source": "hvacUnitController.eventOut",
   "target": "eventRecorder.eventIn",
   "description": "Events generated when a unit request is denied."
  },
  {
   "name": "reportRequests",
   "source": "supervisorConsole.reportReqOut",
   "target": "reportGenerator.reportReqIn",
   "description": "Supervisor report type and period selection."
  },
  {
   "name": "historyEvents",
   "source": "eventRecorder.historyOut",
   "target": "reportGenerator.historyIn",
   "description": "Recorded events used to build reports."
  },
  {
   "name": "generatedReports",
   "source": "reportGenerator.reportOut",
   "target": "supervisorConsole.reportIn",
   "description": "Operational history or monthly statistical summary."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "themas"
   ],
   "rationale": "Platform constraint applies to the system as a whole."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "hvacUnitController"
   ],
   "rationale": "Controls the heating and cooling units defined in the system."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "thermostatManager"
   ],
   "rationale": "Owns the registry that assigns and resolves thermostat identifiers."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "hvacUnitController"
   ],
   "rationale": "Enforces the concurrent unit limit when activating units."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "thermostatManager"
   ],
   "rationale": "Validates reported temperature deviation at the point of reception."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "hvacUnitController"
   ],
   "rationale": "Executes the initialization sequence: turn all units off, then evaluate settings."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "thermostatManager"
   ],
   "rationale": "Filters readings to the valid range before they reach downstream components."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "Compares readings and setting changes against overtemperature limits."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "hvacUnitController"
   ],
   "rationale": "Activates the appropriate unit when demand is present."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "eventRecorder"
   ],
   "rationale": "Records the denied-request events generated by the controller."
  },
  {
   "requirement_id": "R-011",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "Raises alarm conditions for invalid or over-limit temperatures."
  },
  {
   "requirement_id": "R-012",
   "components": [
    "supervisorConsole"
   ],
   "rationale": "Provides the supervisor interface for changing thermostat settings."
  },
  {
   "requirement_id": "R-013",
   "components": [
    "reportGenerator"
   ],
   "rationale": "Produces the operational history and monthly statistical summary."
  }
 ],
 "verifications": [
  {
   "name": "verifyPlatformCompatibility",
   "requirement_ids": [
    "R-001"
   ],
   "method": "inspection",
   "description": "Confirm the build targets and runs on Microsoft Windows NT."
  },
  {
   "name": "verifyHeatingCoolingControl",
   "requirement_ids": [
    "R-002"
   ],
   "method": "demonstration",
   "description": "Demonstrate commands switching each defined heating and cooling unit on and off."
  },
  {
   "name": "verifyUniqueThermostatIds",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Register multiple thermostats and confirm each is addressed by a unique identifier and duplicates are rejected."
  },
  {
   "name": "verifyConcurrentUnitLimit",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Issue more activation requests than the maximum and confirm no more than the limit are on at once."
  },
  {
   "name": "verifyDeviationLimit",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Inject readings with deviations at and beyond 3 degF and confirm the limit is enforced."
  },
  {
   "name": "verifyInitializationSequence",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Start the system and confirm all units are turned off before thermostats are evaluated and units are activated."
  },
  {
   "name": "verifyValidRangeFiltering",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Inject readings inside and outside the valid range and confirm only valid readings drive control."
  },
  {
   "name": "verifyOvertemperatureDetection",
   "requirement_ids": [
    "R-008"
   ],
   "method": "test",
   "description": "Inject readings and setting changes above and below the overtemperature limits and confirm correct detection."
  },
  {
   "name": "verifyActivationOnDeviation",
   "requirement_ids": [
    "R-009"
   ],
   "method": "demonstration",
   "description": "Raise temperature above setting by the predefined amount and confirm the correct unit activates."
  },
  {
   "name": "verifyDeniedRequestEvent",
   "requirement_ids": [
    "R-010"
   ],
   "method": "test",
   "description": "Force a unit activation to be denied and confirm an event is generated and stored."
  },
  {
   "name": "verifyAlarmGeneration",
   "requirement_ids": [
    "R-011"
   ],
   "method": "test",
   "description": "Inject invalid readings and over-limit temperatures and confirm alarm conditions are raised."
  },
  {
   "name": "verifySetpointChange",
   "requirement_ids": [
    "R-012"
   ],
   "method": "demonstration",
   "description": "Supervisor changes the setting of each thermostat and the new setting takes effect."
  },
  {
   "name": "verifyReportSelection",
   "requirement_ids": [
    "R-013"
   ],
   "method": "demonstration",
   "description": "Supervisor requests the twelve-month history and a monthly statistical summary and both reports are correct."
  }
 ],
 "assumptions": [
  "Heating and cooling units and thermostats are defined as configuration data before operation; the definition mechanism is not specified.",
  "The maximum number of concurrently active units (R-004) is not given; it is a configurable attribute with no default.",
  "The valid temperature range (R-007) and the overtemperature limits (R-008) are not given; they are configurable attributes with no default.",
  "The predefined activation offset (R-009) is not given; it is a configurable attribute with no default.",
  "R-005 does not state the reference against which deviation is measured; it is assumed to be a validation check on each reported reading against the enforced 3 degF limit.",
  "Thermostat-to-THEMAS communication medium and protocol are not specified and are outside this logical architecture.",
  "The supervisor interacts through a single console on the Windows NT host; no concurrent multi-user access is required.",
  "Events and alarms are persisted by EventRecorder; the storage technology is not specified.",
  "The twelve-month history period in R-013 is a retention and reporting window; it is assumed the system retains at least twelve months of events.",
  "The statistical summary contents for a selected month (R-013) are not defined; the summary is assumed to derive from the recorded events.",
  "The initialization sequence in R-006 is assumed to run once on each startup and to precede any demand processing.",
  "Alarm conditions are presented to the supervisor through SupervisorConsole; they are not assumed to be recorded as events unless specified."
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

