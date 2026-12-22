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
  "normalized_text": "The THEMAS system shall identify each thermostat by a unique identifier.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "original_text": "There shall be a maximum number of heating or cooling units that can be on at any given time.",
  "normalized_text": "The THEMAS system shall limit the number of heating or cooling units that can be on at any given time to a maximum number.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.",
  "normalized_text": "The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "maximum deviation of reported thermostat temperature",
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
  "normalized_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units and then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
  "normalized_text": "The THEMAS system shall respond only to thermostat temperatures that are within the specified valid range.",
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
  "normalized_text": "The THEMAS system shall enter an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-012",
  "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
  "normalized_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any thermostat in the system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-013",
  "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
  "normalized_text": "The THEMAS system shall provide the supervisor the ability to select between two types of reports: the operational history of the THEMAS system for the past twelve months, and a statistical summary for any selected month.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "operational history report period",
    "operator": "=",
    "value": "twelve",
    "unit": "months",
    "source_quote": "for the past twelve months",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ThemasSystem",
 "description": "THEMAS is a thermostat-driven heating and cooling management system for Windows NT. It collects temperature readings from uniquely identified thermostats and validates them against a valid range and overtemperature limits. It activates heating or cooling units when a reading deviates from its setting by a pre-defined amount, subject to a maximum number of units on at once. Denied requests, alarm conditions and other events are generated and recorded in a twelve-month operational history. A supervisor console lets the supervisor change thermostat settings and select between an operational-history report and a monthly statistical summary.",
 "boundary": [
  "Inside: thermostat reading validation and identification, temperature control logic, unit power limiting, alarm and event management, operational history storage, report generation, and the supervisor console.",
  "Outside (external): the physical Thermostat devices, the HeatingCoolingUnit devices, and the Supervisor (human operator).",
  "Outside: the Windows NT operating system, which is the host platform (R-001) and is not modelled as a component."
 ],
 "components": [
  {
   "name": "Thermostat",
   "usage_name": "thermostat",
   "description": "External thermostat device that reports a temperature and holds a temperature setting.",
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
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "HeatingCoolingUnit",
   "usage_name": "heatingCoolingUnit",
   "description": "External heating or cooling unit switched on or off by THEMAS.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "UnitCommandPort",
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
   "description": "Human supervisor who changes settings and requests reports.",
   "ports": [
    {
     "name": "consoleInOut",
     "port_type": "SupervisorDialogPort",
     "direction": "inout",
     "items": [
      "SettingChange",
      "ReportRequest",
      "ReportDocument",
      "AlarmNotice"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ThermostatMonitor",
   "usage_name": "thermostatMonitor",
   "description": "Receives readings, associates each with the thermostat's unique identifier, checks the valid range, the 3 F maximum deviation and the overtemperature limits, and forwards only valid readings.",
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
     "name": "validatedOut",
     "port_type": "ValidatedReadingPort",
     "direction": "out",
     "items": [
      "ValidatedReading"
     ]
    },
    {
     "name": "alarmTriggerOut",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "ThemasEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxReportedDeviation",
     "type": "Real",
     "value": "3",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-005"
    },
    {
     "name": "validRangeMin",
     "type": "Real",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-007"
    },
    {
     "name": "validRangeMax",
     "type": "Real",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-007"
    },
    {
     "name": "overtemperatureLimit",
     "type": "Real",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-008"
    }
   ],
   "external": false
  },
  {
   "name": "TemperatureController",
   "usage_name": "temperatureController",
   "description": "Holds the thermostat settings, applies setting changes, decides when to request unit activation, and runs the initialization sequence.",
   "ports": [
    {
     "name": "validatedIn",
     "port_type": "ValidatedReadingPort",
     "direction": "in",
     "items": [
      "ValidatedReading"
     ]
    },
    {
     "name": "settingIn",
     "port_type": "SettingPort",
     "direction": "in",
     "items": [
      "SettingChange"
     ]
    },
    {
     "name": "unitRequestOut",
     "port_type": "UnitRequestPort",
     "direction": "out",
     "items": [
      "UnitRequest"
     ]
    },
    {
     "name": "alarmTriggerOut",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "ThemasEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "activationDelta",
     "type": "Real",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-009"
    }
   ],
   "external": false
  },
  {
   "name": "UnitPowerLimiter",
   "usage_name": "unitPowerLimiter",
   "description": "Switches units on or off, enforces the maximum number of units on at once, denies excess requests, and turns all units off on initialization.",
   "ports": [
    {
     "name": "unitRequestIn",
     "port_type": "UnitRequestPort",
     "direction": "in",
     "items": [
      "UnitRequest"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "UnitCommandPort",
     "direction": "out",
     "items": [
      "UnitCommand"
     ]
    },
    {
     "name": "denialOut",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "ThemasEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxUnitsOn",
     "type": "Integer",
     "source_requirement": "R-004"
    }
   ],
   "external": false
  },
  {
   "name": "AlarmEventManager",
   "usage_name": "alarmEventManager",
   "description": "Generates events and alarm conditions from monitor, controller and limiter triggers, notifies the console, and passes events to the history log.",
   "ports": [
    {
     "name": "eventIn",
     "port_type": "EventPort",
     "direction": "in",
     "items": [
      "ThemasEvent"
     ]
    },
    {
     "name": "recordOut",
     "port_type": "RecordPort",
     "direction": "out",
     "items": [
      "HistoryRecord"
     ]
    },
    {
     "name": "alarmNoticeOut",
     "port_type": "AlarmNoticePort",
     "direction": "out",
     "items": [
      "AlarmNotice"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "HistoryLog",
   "usage_name": "historyLog",
   "description": "Persistent store of events and operational data, retained for at least twelve months.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "RecordPort",
     "direction": "in",
     "items": [
      "HistoryRecord"
     ]
    },
    {
     "name": "queryIn",
     "port_type": "HistoryQueryPort",
     "direction": "in",
     "items": [
      "HistoryQuery",
      "HistoryData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "DurationValue",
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
   "description": "Produces the twelve-month operational history report or the statistical summary for a selected month.",
   "ports": [
    {
     "name": "requestIn",
     "port_type": "ReportRequestPort",
     "direction": "in",
     "items": [
      "ReportRequest",
      "ReportDocument"
     ]
    },
    {
     "name": "historyQueryOut",
     "port_type": "HistoryQueryPort",
     "direction": "out",
     "items": [
      "HistoryQuery",
      "HistoryData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SupervisorConsole",
   "usage_name": "supervisorConsole",
   "description": "Supervisor interface for changing thermostat settings, selecting reports and receiving alarm notices.",
   "ports": [
    {
     "name": "supervisorDialog",
     "port_type": "SupervisorDialogPort",
     "direction": "inout",
     "items": [
      "SettingChange",
      "ReportRequest",
      "ReportDocument",
      "AlarmNotice"
     ]
    },
    {
     "name": "settingOut",
     "port_type": "SettingPort",
     "direction": "out",
     "items": [
      "SettingChange"
     ]
    },
    {
     "name": "reportOut",
     "port_type": "ReportRequestPort",
     "direction": "out",
     "items": [
      "ReportRequest",
      "ReportDocument"
     ]
    },
    {
     "name": "alarmNoticeIn",
     "port_type": "AlarmNoticePort",
     "direction": "in",
     "items": [
      "AlarmNotice"
     ]
    }
   ],
   "attributes": [],
   "external": false
  }
 ],
 "port_types": [
  "ReadingPort",
  "ValidatedReadingPort",
  "SettingPort",
  "UnitRequestPort",
  "UnitCommandPort",
  "EventPort",
  "RecordPort",
  "AlarmNoticePort",
  "HistoryQueryPort",
  "ReportRequestPort",
  "SupervisorDialogPort"
 ],
 "interfaces": [
  "ReadingInterface",
  "ValidatedReadingInterface",
  "SettingInterface",
  "UnitRequestInterface",
  "UnitCommandInterface",
  "EventInterface",
  "RecordInterface",
  "AlarmNoticeInterface",
  "HistoryQueryInterface",
  "ReportRequestInterface",
  "SupervisorDialogInterface"
 ],
 "connections": [
  {
   "name": "thermostatToMonitor",
   "source": "thermostat.readingOut",
   "target": "thermostatMonitor.readingIn",
   "interface": "ReadingInterface",
   "description": "Raw temperature readings, each tagged with the thermostat identifier."
  },
  {
   "name": "monitorToController",
   "source": "thermostatMonitor.validatedOut",
   "target": "temperatureController.validatedIn",
   "interface": "ValidatedReadingInterface",
   "description": "Only in-range readings are forwarded."
  },
  {
   "name": "monitorToAlarm",
   "source": "thermostatMonitor.alarmTriggerOut",
   "target": "alarmEventManager.eventIn",
   "interface": "EventInterface",
   "description": "Invalid or overtemperature readings trigger an alarm."
  },
  {
   "name": "controllerToAlarm",
   "source": "temperatureController.alarmTriggerOut",
   "target": "alarmEventManager.eventIn",
   "interface": "EventInterface",
   "description": "Overtemperature setting violations."
  },
  {
   "name": "controllerToLimiter",
   "source": "temperatureController.unitRequestOut",
   "target": "unitPowerLimiter.unitRequestIn",
   "interface": "UnitRequestInterface",
   "description": "Requests to turn units on or off."
  },
  {
   "name": "limiterToUnits",
   "source": "unitPowerLimiter.commandOut",
   "target": "heatingCoolingUnit.commandIn",
   "interface": "UnitCommandInterface",
   "description": "On and off commands to the units."
  },
  {
   "name": "limiterToAlarm",
   "source": "unitPowerLimiter.denialOut",
   "target": "alarmEventManager.eventIn",
   "interface": "EventInterface",
   "description": "Denied unit request events."
  },
  {
   "name": "alarmToHistory",
   "source": "alarmEventManager.recordOut",
   "target": "historyLog.recordIn",
   "interface": "RecordInterface",
   "description": "Events recorded in the history."
  },
  {
   "name": "alarmToConsole",
   "source": "alarmEventManager.alarmNoticeOut",
   "target": "supervisorConsole.alarmNoticeIn",
   "interface": "AlarmNoticeInterface",
   "description": "Alarm notices shown to the supervisor."
  },
  {
   "name": "consoleToController",
   "source": "supervisorConsole.settingOut",
   "target": "temperatureController.settingIn",
   "interface": "SettingInterface",
   "description": "Supervisor temperature setting changes."
  },
  {
   "name": "consoleToReports",
   "source": "supervisorConsole.reportOut",
   "target": "reportGenerator.requestIn",
   "interface": "ReportRequestInterface",
   "description": "Report selection; the generated report is returned over the same connection."
  },
  {
   "name": "reportsToHistory",
   "source": "reportGenerator.historyQueryOut",
   "target": "historyLog.queryIn",
   "interface": "HistoryQueryInterface",
   "description": "Report data queries."
  },
  {
   "name": "supervisorToConsole",
   "source": "supervisor.consoleInOut",
   "target": "supervisorConsole.supervisorDialog",
   "interface": "SupervisorDialogInterface",
   "description": "Human dialogue with the console."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "thermostatMonitor",
    "temperatureController",
    "unitPowerLimiter",
    "alarmEventManager",
    "historyLog",
    "reportGenerator",
    "supervisorConsole"
   ],
   "rationale": "The Windows NT portability constraint applies to all software components."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "temperatureController",
    "unitPowerLimiter"
   ],
   "rationale": "The controller decides, and the limiter switches the units."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "thermostatMonitor"
   ],
   "rationale": "The monitor binds each reading to the thermostat's unique identifier."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "unitPowerLimiter"
   ],
   "rationale": "The limiter enforces the maximum number of units on."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "thermostatMonitor"
   ],
   "rationale": "The monitor checks reported temperatures against the 3 F maximum deviation."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "temperatureController",
    "unitPowerLimiter"
   ],
   "rationale": "The limiter turns all units off, then the controller re-evaluates all thermostats."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "thermostatMonitor"
   ],
   "rationale": "Range validation happens before readings reach the controller."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "thermostatMonitor",
    "temperatureController"
   ],
   "rationale": "The monitor checks reported temperatures and the controller checks changed settings."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "temperatureController"
   ],
   "rationale": "The controller compares the current temperature with the setting and requests activation."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "unitPowerLimiter",
    "alarmEventManager",
    "historyLog"
   ],
   "rationale": "The limiter denies the request, the event manager generates the event, and the log records it."
  },
  {
   "requirement_id": "R-011",
   "components": [
    "alarmEventManager"
   ],
   "rationale": "The event manager enters and signals the alarm condition on triggers from the monitor."
  },
  {
   "requirement_id": "R-012",
   "components": [
    "supervisorConsole",
    "temperatureController"
   ],
   "rationale": "The console accepts the change and the controller applies it."
  },
  {
   "requirement_id": "R-013",
   "components": [
    "supervisorConsole",
    "reportGenerator",
    "historyLog"
   ],
   "rationale": "The console selects the report, the generator builds it, and the log supplies twelve months of data."
  }
 ],
 "verifications": [
  {
   "name": "verifyPlatformPortability",
   "requirement_ids": [
    "R-001"
   ],
   "method": "demonstration",
   "description": "Install and run the system on Windows NT and exercise the main functions."
  },
  {
   "name": "verifyUnitControlAndInit",
   "requirement_ids": [
    "R-002",
    "R-006",
    "R-009"
   ],
   "method": "test",
   "description": "Simulate thermostats and units. Check that activation occurs at the pre-defined deviation, and that initialization turns all units off before re-evaluating the thermostats."
  },
  {
   "name": "verifyThermostatIdentity",
   "requirement_ids": [
    "R-003"
   ],
   "method": "inspection",
   "description": "Inspect the configuration and data model to confirm unique thermostat identifiers."
  },
  {
   "name": "verifyMaxUnitsOn",
   "requirement_ids": [
    "R-004",
    "R-010"
   ],
   "method": "test",
   "description": "Request more units than the maximum. Verify that the excess requests are denied and that a denial event is generated and recorded."
  },
  {
   "name": "verifyReportedDeviation",
   "requirement_ids": [
    "R-005"
   ],
   "method": "analysis",
   "description": "Analyse the reported temperature against a reference to confirm the deviation is no more than 3 F."
  },
  {
   "name": "verifyRangeAndLimits",
   "requirement_ids": [
    "R-007",
    "R-008",
    "R-011"
   ],
   "method": "test",
   "description": "Inject valid, invalid and overtemperature readings and setting changes. Verify that only valid readings are acted on and that alarms are raised for invalid or over-limit values."
  },
  {
   "name": "verifySettingChange",
   "requirement_ids": [
    "R-012"
   ],
   "method": "demonstration",
   "description": "Supervisor changes the setting of any thermostat and the new setting takes effect."
  },
  {
   "name": "verifyReports",
   "requirement_ids": [
    "R-013"
   ],
   "method": "test",
   "description": "Generate the twelve-month history report and the statistical summary for a selected month from seeded history data."
  }
 ],
 "assumptions": [
  "THEMAS is a software system hosted on Windows NT. The OS is outside the modelled components, and R-001 is allocated to all software components.",
  "Thermostats and heating/cooling units are external devices. Their definition and configuration are part of the system data.",
  "The maximum number of units on, the valid temperature range, the overtemperature limits and the activation delta are configurable values that the requirements do not specify.",
  "R-005 is interpreted as a maximum deviation of the reported temperature from a reference value. It is verified by analysis, and the monitor flags readings that violate it.",
  "Cooling and heating selection is based on the sign of the deviation between the current temperature and the setting.",
  "A single supervisor console is assumed, and there is no authentication because none is required.",
  "Events (including denials) and alarms share one event type, and the history log stores them together with operational data.",
  "Statistical summary contents (e.g. min, max, mean temperatures and event counts) are not defined and are left to detailed design.",
  "Initialization is triggered by the controller on start-up and the limiter executes the turn-off of all units."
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

