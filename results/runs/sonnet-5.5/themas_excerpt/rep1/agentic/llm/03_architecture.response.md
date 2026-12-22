```json
{
  "system_name": "ThemasSystem",
  "description": "THEMAS is a Windows NT-hosted software system that monitors thermostats and controls heating and cooling units. Thermostat readings are identified by unique thermostat ID, checked against a valid range and a maximum reporting deviation, and compared with the current setting. The system activates heating or cooling units when the reading exceeds the setting by a predefined amount, while limiting the number of units on at once. It raises alarms for invalid or over-limit temperatures and records denied unit-on requests and other events. The supervisor can change thermostat settings and request two reports: a twelve-month operational history and a monthly statistical summary. Seven internal logical components realise the requirements. The thermostats, the heating and cooling units and the supervisor are external actors.",
  "boundary": [
    "Inside: thermostat reading validation and identification, control logic and setpoint handling, unit power management with the maximum-on limit, alarm generation, event and history recording, report generation, and the supervisor interface.",
    "Inside: the Windows NT software platform constraint applies to all internal components.",
    "Outside: the Supervisor, a human operator who changes settings, selects reports and receives alarms.",
    "Outside: the physical ThermostatDevice units, which report temperatures.",
    "Outside: the physical HeatingCoolingUnit devices, which accept on/off commands.",
    "Outside: the Windows NT operating system itself and its hardware."
  ],
  "components": [
    {
      "name": "ThermostatMonitor",
      "usage_name": "thermostatMonitor",
      "description": "Receives raw readings from thermostat devices, associates each with the thermostat's unique identifier, checks the valid range and the maximum reported deviation, forwards only valid readings, and notifies the alarm manager of invalid ones.",
      "parent": null,
      "ports": [
        {"name": "rawReadingIn", "port_type": "TemperatureReportPort", "direction": "in", "items": ["TemperatureReading"]},
        {"name": "validReadingOut", "port_type": "ValidatedReadingPort", "direction": "out", "items": ["ValidatedReading"]},
        {"name": "invalidReadingOut", "port_type": "AlarmTriggerPort", "direction": "out", "items": ["AlarmTrigger"]}
      ],
      "attributes": [
        {"name": "thermostatId", "type": "String", "value": null, "unit": null, "source_requirement": "R-003"},
        {"name": "maxReportedDeviation", "type": "Real", "value": "3", "unit": "degreesFahrenheit", "source_requirement": "R-005"},
        {"name": "validRangeMin", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-007"},
        {"name": "validRangeMax", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ControlLogic",
      "usage_name": "controlLogic",
      "description": "Holds the current temperature settings and overtemperature limits. It compares valid readings and changed settings against the limits, requests unit activation when the reading exceeds the setting by the predefined amount, and runs the initialization sequence (all units off, then re-evaluate all thermostats).",
      "parent": null,
      "ports": [
        {"name": "validReadingIn", "port_type": "ValidatedReadingPort", "direction": "in", "items": ["ValidatedReading"]},
        {"name": "setpointIn", "port_type": "SetpointPort", "direction": "in", "items": ["SetpointChange"]},
        {"name": "unitRequestOut", "port_type": "UnitRequestPort", "direction": "out", "items": ["UnitRequest"]},
        {"name": "limitAlarmOut", "port_type": "AlarmTriggerPort", "direction": "out", "items": ["AlarmTrigger"]}
      ],
      "attributes": [
        {"name": "overtemperatureLimit", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-008"},
        {"name": "activationThreshold", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-009"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "UnitController",
      "usage_name": "unitController",
      "description": "Sole commander of the heating and cooling units. It turns all units off at initialization, grants or denies on-requests based on the maximum number of units allowed on, and generates an event when a request is denied.",
      "parent": null,
      "ports": [
        {"name": "unitRequestIn", "port_type": "UnitRequestPort", "direction": "in", "items": ["UnitRequest"]},
        {"name": "unitCommandOut", "port_type": "UnitCommandPort", "direction": "out", "items": ["UnitCommand"]},
        {"name": "denialEventOut", "port_type": "EventRecordPort", "direction": "out", "items": ["SystemEvent"]}
      ],
      "attributes": [
        {"name": "maxUnitsOn", "type": "Integer", "value": null, "unit": null, "source_requirement": "R-004"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AlarmManager",
      "usage_name": "alarmManager",
      "description": "Generates alarm conditions on invalid temperature reports or exceeded limits, notifies the supervisor interface and records the alarm.",
      "parent": null,
      "ports": [
        {"name": "invalidReadingIn", "port_type": "AlarmTriggerPort", "direction": "in", "items": ["AlarmTrigger"]},
        {"name": "limitAlarmIn", "port_type": "AlarmTriggerPort", "direction": "in", "items": ["AlarmTrigger"]},
        {"name": "alarmOut", "port_type": "AlarmNotificationPort", "direction": "out", "items": ["AlarmNotification"]},
        {"name": "alarmEventOut", "port_type": "EventRecordPort", "direction": "out", "items": ["SystemEvent"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HistoryStore",
      "usage_name": "historyStore",
      "description": "Persistently records events (denied requests, alarms) and operational data, and serves queries for report generation.",
      "parent": null,
      "ports": [
        {"name": "denialEventIn", "port_type": "EventRecordPort", "direction": "in", "items": ["SystemEvent"]},
        {"name": "alarmEventIn", "port_type": "EventRecordPort", "direction": "in", "items": ["SystemEvent"]},
        {"name": "dataQueryPort", "port_type": "ReportDataPort", "direction": "inout", "items": ["HistoryQuery", "HistoryData"]}
      ],
      "attributes": [
        {"name": "retentionPeriodMonths", "type": "Integer", "value": "12", "unit": "months", "source_requirement": "R-013"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ReportGenerator",
      "usage_name": "reportGenerator",
      "description": "Produces the two supervisor-selectable reports: the operational history for the past twelve months and a statistical summary for a selected month.",
      "parent": null,
      "ports": [
        {"name": "reportServicePort", "port_type": "ReportServicePort", "direction": "inout", "items": ["ReportRequest", "Report"]},
        {"name": "dataQueryPort", "port_type": "ReportDataPort", "direction": "inout", "items": ["HistoryQuery", "HistoryData"]}
      ],
      "attributes": [
        {"name": "historyReportPeriod", "type": "Integer", "value": "12", "unit": "months", "source_requirement": "R-013"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SupervisorInterface",
      "usage_name": "supervisorInterface",
      "description": "Supervisor-facing console: accepts temperature-setting changes and report selections, and presents reports and alarms.",
      "parent": null,
      "ports": [
        {"name": "consolePort", "port_type": "SupervisorConsolePort", "direction": "inout", "items": ["SetpointChange", "ReportRequest", "Report", "AlarmNotification"]},
        {"name": "setpointOut", "port_type": "SetpointPort", "direction": "out", "items": ["SetpointChange"]},
        {"name": "reportServicePort", "port_type": "ReportServicePort", "direction": "inout", "items": ["ReportRequest", "Report"]},
        {"name": "alarmIn", "port_type": "AlarmNotificationPort", "direction": "in", "items": ["AlarmNotification"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Supervisor",
      "usage_name": "supervisor",
      "description": "Human operator who changes thermostat settings, selects reports and receives alarms.",
      "parent": null,
      "ports": [
        {"name": "consolePort", "port_type": "SupervisorConsolePort", "direction": "inout", "items": ["SetpointChange", "ReportRequest", "Report", "AlarmNotification"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ThermostatDevice",
      "usage_name": "thermostatDevice",
      "description": "Physical thermostat that reports a temperature.",
      "parent": null,
      "ports": [
        {"name": "readingOut", "port_type": "TemperatureReportPort", "direction": "out", "items": ["TemperatureReading"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    },
    {
      "name": "HeatingCoolingUnit",
      "usage_name": "heatingCoolingUnit",
      "description": "Physical heating or cooling unit that accepts on/off commands.",
      "parent": null,
      "ports": [
        {"name": "commandIn", "port_type": "UnitCommandPort", "direction": "in", "items": ["UnitCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    }
  ],
  "port_types": [
    "TemperatureReportPort",
    "ValidatedReadingPort",
    "AlarmTriggerPort",
    "AlarmNotificationPort",
    "SetpointPort",
    "UnitRequestPort",
    "UnitCommandPort",
    "EventRecordPort",
    "ReportDataPort",
    "ReportServicePort",
    "SupervisorConsolePort"
  ],
  "interfaces": [
    "TemperatureReportInterface",
    "ValidatedReadingInterface",
    "AlarmTriggerInterface",
    "AlarmNotificationInterface",
    "SetpointInterface",
    "UnitRequestInterface",
    "UnitCommandInterface",
    "EventRecordInterface",
    "ReportDataInterface",
    "ReportServiceInterface",
    "SupervisorConsoleInterface"
  ],
  "connections": [
    {"name": "thermostatToMonitor", "source": "thermostatDevice.readingOut", "target": "thermostatMonitor.rawReadingIn", "interface": "TemperatureReportInterface", "description": "Raw temperature readings from thermostats."},
    {"name": "monitorToControl", "source": "thermostatMonitor.validReadingOut", "target": "controlLogic.validReadingIn", "interface": "ValidatedReadingInterface", "description": "Valid readings tagged with thermostat ID."},
    {"name": "monitorToAlarm", "source": "thermostatMonitor.invalidReadingOut", "target": "alarmManager.invalidReadingIn", "interface": "AlarmTriggerInterface", "description": "Invalid temperature notices."},
    {"name": "controlToAlarm", "source": "controlLogic.limitAlarmOut", "target": "alarmManager.limitAlarmIn", "interface": "AlarmTriggerInterface", "description": "Overtemperature limit exceeded."},
    {"name": "controlToUnits", "source": "controlLogic.unitRequestOut", "target": "unitController.unitRequestIn", "interface": "UnitRequestInterface", "description": "Requests to turn units on or off, including initialization."},
    {"name": "unitControllerToUnit", "source": "unitController.unitCommandOut", "target": "heatingCoolingUnit.commandIn", "interface": "UnitCommandInterface", "description": "Granted on/off commands."},
    {"name": "denialToHistory", "source": "unitController.denialEventOut", "target": "historyStore.denialEventIn", "interface": "EventRecordInterface", "description": "Denied unit-on event."},
    {"name": "alarmToHistory", "source": "alarmManager.alarmEventOut", "target": "historyStore.alarmEventIn", "interface": "EventRecordInterface", "description": "Alarm event recorded."},
    {"name": "alarmToSupervisorInterface", "source": "alarmManager.alarmOut", "target": "supervisorInterface.alarmIn", "interface": "AlarmNotificationInterface", "description": "Alarm presented to the supervisor."},
    {"name": "setpointToControl", "source": "supervisorInterface.setpointOut", "target": "controlLogic.setpointIn", "interface": "SetpointInterface", "description": "Temperature setting changes."},
    {"name": "reportRequestPath", "source": "supervisorInterface.reportServicePort", "target": "reportGenerator.reportServicePort", "interface": "ReportServiceInterface", "description": "Report selection and returned report."},
    {"name": "reportDataPath", "source": "reportGenerator.dataQueryPort", "target": "historyStore.dataQueryPort", "interface": "ReportDataInterface", "description": "Historical data queries."},
    {"name": "supervisorConsoleLink", "source": "supervisor.consolePort", "target": "supervisorInterface.consolePort", "interface": "SupervisorConsoleInterface", "description": "Supervisor interaction."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["thermostatMonitor", "controlLogic", "unitController", "alarmManager", "historyStore", "reportGenerator", "supervisorInterface"], "rationale": "The Windows NT portability constraint applies to all internal software components."},
    {"requirement_id": "R-002", "components": ["unitController"], "rationale": "UnitController is the only component that commands the heating and cooling units."},
    {"requirement_id": "R-003", "components": ["thermostatMonitor"], "rationale": "Each incoming reading is associated with a unique thermostat ID at the monitor."},
    {"requirement_id": "R-004", "components": ["unitController"], "rationale": "The maximum-units-on limit is enforced where on-requests are granted or denied."},
    {"requirement_id": "R-005", "components": ["thermostatMonitor"], "rationale": "Reported-temperature deviation is checked at the thermostat input."},
    {"requirement_id": "R-006", "components": ["controlLogic", "unitController"], "rationale": "UnitController turns all units off; ControlLogic then re-evaluates all thermostats and requests units back on."},
    {"requirement_id": "R-007", "components": ["thermostatMonitor"], "rationale": "Valid-range filtering gates which readings reach the control logic."},
    {"requirement_id": "R-008", "components": ["controlLogic"], "rationale": "ControlLogic holds the limits and evaluates both readings and setting changes against them."},
    {"requirement_id": "R-009", "components": ["controlLogic"], "rationale": "ControlLogic compares reading with setting and issues the activation request."},
    {"requirement_id": "R-010", "components": ["unitController", "historyStore"], "rationale": "UnitController generates the denial event; HistoryStore records it."},
    {"requirement_id": "R-011", "components": ["alarmManager"], "rationale": "AlarmManager generates alarm conditions from invalid-reading and limit-exceeded triggers."},
    {"requirement_id": "R-012", "components": ["supervisorInterface", "controlLogic"], "rationale": "SupervisorInterface provides the mechanism; ControlLogic applies the new setting."},
    {"requirement_id": "R-013", "components": ["reportGenerator", "supervisorInterface"], "rationale": "SupervisorInterface offers the report selection; ReportGenerator produces the two report types."}
  ],
  "verifications": [
    {"name": "verifyPlatform", "requirement_ids": ["R-001"], "method": "test", "description": "Install and execute the full system on Windows NT and run the functional test suite."},
    {"name": "verifyUnitControl", "requirement_ids": ["R-002", "R-004"], "method": "test", "description": "Command all defined units and attempt to exceed the maximum number on; confirm the excess requests are denied."},
    {"name": "verifyThermostatIdentity", "requirement_ids": ["R-003"], "method": "inspection", "description": "Inspect the configuration and the readings to confirm each thermostat has a unique ID."},
    {"name": "verifyReportedDeviation", "requirement_ids": ["R-005"], "method": "analysis", "description": "Analyse reported versus reference temperature to show the deviation is at most 3 degrees Fahrenheit."},
    {"name": "verifyInitialization", "requirement_ids": ["R-006"], "method": "test", "description": "Initialize with units on and thermostats demanding heat or cooling; confirm all units go off first and the required units are then turned on."},
    {"name": "verifyRangeFiltering", "requirement_ids": ["R-007", "R-011"], "method": "test", "description": "Inject in-range, out-of-range and over-limit readings; confirm only in-range readings drive control and the invalid or over-limit ones raise alarms."},
    {"name": "verifyOvertemperatureDetection", "requirement_ids": ["R-008", "R-009"], "method": "test", "description": "Vary readings and settings around the overtemperature limit and the activation threshold; confirm detection and unit activation."},
    {"name": "verifyDenialEvent", "requirement_ids": ["R-010"], "method": "test", "description": "Force a denied on-request and confirm an event is generated and recorded in the history."},
    {"name": "verifySetpointChange", "requirement_ids": ["R-012"], "method": "demonstration", "description": "Supervisor changes the setting of each thermostat and the new setting takes effect."},
    {"name": "verifyReports", "requirement_ids": ["R-013"], "method": "test", "description": "Request the twelve-month operational history and a statistical summary for a selected month; check the content and period."}
  ],
  "assumptions": [
    "Thermostats and heating/cooling units are modelled as external physical devices; THEMAS holds only their logical definitions and identifiers.",
    "The 3 degrees Fahrenheit deviation in R-005 is treated as a maximum deviation of the reported value from the true temperature, checked at ThermostatMonitor.",
    "Valid temperature range, overtemperature limits, activation threshold and maximum number of units on are configurable parameters; their values are not given in the requirements.",
    "ThermostatMonitor retains the latest valid reading per thermostat so ControlLogic can re-evaluate all thermostats at initialization.",
    "Alarms are also recorded in HistoryStore so that they appear in the operational history, although only denied-request events are explicitly required to be recorded.",
    "A single HistoryStore holds the data for both reports; retention is at least twelve months.",
    "The supervisor is the sole human actor, and the alarm is presented to the supervisor through SupervisorInterface.",
    "Unit-off commands are issued by ControlLogic through UnitController, and are not subject to the maximum-on limit.",
    "The Windows NT requirement is allocated to all internal software components, and no separate platform component is modelled.",
    "The R-006 initialization sequence is coordinated by ControlLogic, which requests UnitController to turn all units off before evaluating thermostats."
  ]
}
```