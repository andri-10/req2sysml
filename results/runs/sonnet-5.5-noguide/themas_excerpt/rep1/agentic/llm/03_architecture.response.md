```json
{
  "system_name": "ThemasSystem",
  "description": "THEMAS is a thermostat-driven heating and cooling management system for Windows NT. It collects temperature readings from uniquely identified thermostats and validates them against a valid range and overtemperature limits. It activates heating or cooling units when a reading deviates from its setting by a pre-defined amount, subject to a maximum number of units on at once. Denied requests, alarm conditions and other events are generated and recorded in a twelve-month operational history. A supervisor console lets the supervisor change thermostat settings and select between an operational-history report and a monthly statistical summary.",
  "boundary": [
    "Inside: thermostat reading validation and identification, temperature control logic, unit power limiting, alarm and event management, operational history storage, report generation, and the supervisor console.",
    "Outside (external): the physical Thermostat devices, the HeatingCoolingUnit devices, and the Supervisor (human operator).",
    "Outside: the Windows NT operating system, which is the host platform (R-001) and is not modelled as a component."
  ],
  "components": [
    {"name": "Thermostat", "usage_name": "thermostat", "description": "External thermostat device that reports a temperature and holds a temperature setting.", "parent": null,
     "ports": [{"name": "readingOut", "port_type": "ReadingPort", "direction": "out", "items": ["TemperatureReading"]}],
     "attributes": [], "multiplicity": "1..*", "external": true},
    {"name": "HeatingCoolingUnit", "usage_name": "heatingCoolingUnit", "description": "External heating or cooling unit switched on or off by THEMAS.", "parent": null,
     "ports": [{"name": "commandIn", "port_type": "UnitCommandPort", "direction": "in", "items": ["UnitCommand"]}],
     "attributes": [], "multiplicity": "1..*", "external": true},
    {"name": "Supervisor", "usage_name": "supervisor", "description": "Human supervisor who changes settings and requests reports.", "parent": null,
     "ports": [{"name": "consoleInOut", "port_type": "SupervisorDialogPort", "direction": "inout", "items": ["SettingChange", "ReportRequest", "ReportDocument", "AlarmNotice"]}],
     "attributes": [], "multiplicity": null, "external": true},
    {"name": "ThermostatMonitor", "usage_name": "thermostatMonitor", "description": "Receives readings, associates each with the thermostat's unique identifier, checks the valid range, the 3 F maximum deviation and the overtemperature limits, and forwards only valid readings.", "parent": null,
     "ports": [
      {"name": "readingIn", "port_type": "ReadingPort", "direction": "in", "items": ["TemperatureReading"]},
      {"name": "validatedOut", "port_type": "ValidatedReadingPort", "direction": "out", "items": ["ValidatedReading"]},
      {"name": "alarmTriggerOut", "port_type": "EventPort", "direction": "out", "items": ["ThemasEvent"]}],
     "attributes": [
      {"name": "maxReportedDeviation", "type": "Real", "value": "3", "unit": "degreesFahrenheit", "source_requirement": "R-005"},
      {"name": "validRangeMin", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-007"},
      {"name": "validRangeMax", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-007"},
      {"name": "overtemperatureLimit", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-008"}],
     "multiplicity": null, "external": false},
    {"name": "TemperatureController", "usage_name": "temperatureController", "description": "Holds the thermostat settings, applies setting changes, decides when to request unit activation, and runs the initialization sequence.", "parent": null,
     "ports": [
      {"name": "validatedIn", "port_type": "ValidatedReadingPort", "direction": "in", "items": ["ValidatedReading"]},
      {"name": "settingIn", "port_type": "SettingPort", "direction": "in", "items": ["SettingChange"]},
      {"name": "unitRequestOut", "port_type": "UnitRequestPort", "direction": "out", "items": ["UnitRequest"]},
      {"name": "alarmTriggerOut", "port_type": "EventPort", "direction": "out", "items": ["ThemasEvent"]}],
     "attributes": [
      {"name": "activationDelta", "type": "Real", "value": null, "unit": "degreesFahrenheit", "source_requirement": "R-009"}],
     "multiplicity": null, "external": false},
    {"name": "UnitPowerLimiter", "usage_name": "unitPowerLimiter", "description": "Switches units on or off, enforces the maximum number of units on at once, denies excess requests, and turns all units off on initialization.", "parent": null,
     "ports": [
      {"name": "unitRequestIn", "port_type": "UnitRequestPort", "direction": "in", "items": ["UnitRequest"]},
      {"name": "commandOut", "port_type": "UnitCommandPort", "direction": "out", "items": ["UnitCommand"]},
      {"name": "denialOut", "port_type": "EventPort", "direction": "out", "items": ["ThemasEvent"]}],
     "attributes": [
      {"name": "maxUnitsOn", "type": "Integer", "value": null, "unit": null, "source_requirement": "R-004"}],
     "multiplicity": null, "external": false},
    {"name": "AlarmEventManager", "usage_name": "alarmEventManager", "description": "Generates events and alarm conditions from monitor, controller and limiter triggers, notifies the console, and passes events to the history log.", "parent": null,
     "ports": [
      {"name": "eventIn", "port_type": "EventPort", "direction": "in", "items": ["ThemasEvent"]},
      {"name": "recordOut", "port_type": "RecordPort", "direction": "out", "items": ["HistoryRecord"]},
      {"name": "alarmNoticeOut", "port_type": "AlarmNoticePort", "direction": "out", "items": ["AlarmNotice"]}],
     "attributes": [], "multiplicity": null, "external": false},
    {"name": "HistoryLog", "usage_name": "historyLog", "description": "Persistent store of events and operational data, retained for at least twelve months.", "parent": null,
     "ports": [
      {"name": "recordIn", "port_type": "RecordPort", "direction": "in", "items": ["HistoryRecord"]},
      {"name": "queryIn", "port_type": "HistoryQueryPort", "direction": "in", "items": ["HistoryQuery", "HistoryData"]}],
     "attributes": [
      {"name": "retentionPeriod", "type": "DurationValue", "value": "12", "unit": "months", "source_requirement": "R-013"}],
     "multiplicity": null, "external": false},
    {"name": "ReportGenerator", "usage_name": "reportGenerator", "description": "Produces the twelve-month operational history report or the statistical summary for a selected month.", "parent": null,
     "ports": [
      {"name": "requestIn", "port_type": "ReportRequestPort", "direction": "in", "items": ["ReportRequest", "ReportDocument"]},
      {"name": "historyQueryOut", "port_type": "HistoryQueryPort", "direction": "out", "items": ["HistoryQuery", "HistoryData"]}],
     "attributes": [], "multiplicity": null, "external": false},
    {"name": "SupervisorConsole", "usage_name": "supervisorConsole", "description": "Supervisor interface for changing thermostat settings, selecting reports and receiving alarm notices.", "parent": null,
     "ports": [
      {"name": "supervisorDialog", "port_type": "SupervisorDialogPort", "direction": "inout", "items": ["SettingChange", "ReportRequest", "ReportDocument", "AlarmNotice"]},
      {"name": "settingOut", "port_type": "SettingPort", "direction": "out", "items": ["SettingChange"]},
      {"name": "reportOut", "port_type": "ReportRequestPort", "direction": "out", "items": ["ReportRequest", "ReportDocument"]},
      {"name": "alarmNoticeIn", "port_type": "AlarmNoticePort", "direction": "in", "items": ["AlarmNotice"]}],
     "attributes": [], "multiplicity": null, "external": false}
  ],
  "port_types": ["ReadingPort", "ValidatedReadingPort", "SettingPort", "UnitRequestPort", "UnitCommandPort", "EventPort", "RecordPort", "AlarmNoticePort", "HistoryQueryPort", "ReportRequestPort", "SupervisorDialogPort"],
  "interfaces": ["ReadingInterface", "ValidatedReadingInterface", "SettingInterface", "UnitRequestInterface", "UnitCommandInterface", "EventInterface", "RecordInterface", "AlarmNoticeInterface", "HistoryQueryInterface", "ReportRequestInterface", "SupervisorDialogInterface"],
  "connections": [
    {"name": "thermostatToMonitor", "source": "thermostat.readingOut", "target": "thermostatMonitor.readingIn", "interface": "ReadingInterface", "description": "Raw temperature readings, each tagged with the thermostat identifier."},
    {"name": "monitorToController", "source": "thermostatMonitor.validatedOut", "target": "temperatureController.validatedIn", "interface": "ValidatedReadingInterface", "description": "Only in-range readings are forwarded."},
    {"name": "monitorToAlarm", "source": "thermostatMonitor.alarmTriggerOut", "target": "alarmEventManager.eventIn", "interface": "EventInterface", "description": "Invalid or overtemperature readings trigger an alarm."},
    {"name": "controllerToAlarm", "source": "temperatureController.alarmTriggerOut", "target": "alarmEventManager.eventIn", "interface": "EventInterface", "description": "Overtemperature setting violations."},
    {"name": "controllerToLimiter", "source": "temperatureController.unitRequestOut", "target": "unitPowerLimiter.unitRequestIn", "interface": "UnitRequestInterface", "description": "Requests to turn units on or off."},
    {"name": "limiterToUnits", "source": "unitPowerLimiter.commandOut", "target": "heatingCoolingUnit.commandIn", "interface": "UnitCommandInterface", "description": "On and off commands to the units."},
    {"name": "limiterToAlarm", "source": "unitPowerLimiter.denialOut", "target": "alarmEventManager.eventIn", "interface": "EventInterface", "description": "Denied unit request events."},
    {"name": "alarmToHistory", "source": "alarmEventManager.recordOut", "target": "historyLog.recordIn", "interface": "RecordInterface", "description": "Events recorded in the history."},
    {"name": "alarmToConsole", "source": "alarmEventManager.alarmNoticeOut", "target": "supervisorConsole.alarmNoticeIn", "interface": "AlarmNoticeInterface", "description": "Alarm notices shown to the supervisor."},
    {"name": "consoleToController", "source": "supervisorConsole.settingOut", "target": "temperatureController.settingIn", "interface": "SettingInterface", "description": "Supervisor temperature setting changes."},
    {"name": "consoleToReports", "source": "supervisorConsole.reportOut", "target": "reportGenerator.requestIn", "interface": "ReportRequestInterface", "description": "Report selection; the generated report is returned over the same connection."},
    {"name": "reportsToHistory", "source": "reportGenerator.historyQueryOut", "target": "historyLog.queryIn", "interface": "HistoryQueryInterface", "description": "Report data queries."},
    {"name": "supervisorToConsole", "source": "supervisor.consoleInOut", "target": "supervisorConsole.supervisorDialog", "interface": "SupervisorDialogInterface", "description": "Human dialogue with the console."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["thermostatMonitor", "temperatureController", "unitPowerLimiter", "alarmEventManager", "historyLog", "reportGenerator", "supervisorConsole"], "rationale": "The Windows NT portability constraint applies to all software components."},
    {"requirement_id": "R-002", "components": ["temperatureController", "unitPowerLimiter"], "rationale": "The controller decides, and the limiter switches the units."},
    {"requirement_id": "R-003", "components": ["thermostatMonitor"], "rationale": "The monitor binds each reading to the thermostat's unique identifier."},
    {"requirement_id": "R-004", "components": ["unitPowerLimiter"], "rationale": "The limiter enforces the maximum number of units on."},
    {"requirement_id": "R-005", "components": ["thermostatMonitor"], "rationale": "The monitor checks reported temperatures against the 3 F maximum deviation."},
    {"requirement_id": "R-006", "components": ["temperatureController", "unitPowerLimiter"], "rationale": "The limiter turns all units off, then the controller re-evaluates all thermostats."},
    {"requirement_id": "R-007", "components": ["thermostatMonitor"], "rationale": "Range validation happens before readings reach the controller."},
    {"requirement_id": "R-008", "components": ["thermostatMonitor", "temperatureController"], "rationale": "The monitor checks reported temperatures and the controller checks changed settings."},
    {"requirement_id": "R-009", "components": ["temperatureController"], "rationale": "The controller compares the current temperature with the setting and requests activation."},
    {"requirement_id": "R-010", "components": ["unitPowerLimiter", "alarmEventManager", "historyLog"], "rationale": "The limiter denies the request, the event manager generates the event, and the log records it."},
    {"requirement_id": "R-011", "components": ["alarmEventManager"], "rationale": "The event manager enters and signals the alarm condition on triggers from the monitor."},
    {"requirement_id": "R-012", "components": ["supervisorConsole", "temperatureController"], "rationale": "The console accepts the change and the controller applies it."},
    {"requirement_id": "R-013", "components": ["supervisorConsole", "reportGenerator", "historyLog"], "rationale": "The console selects the report, the generator builds it, and the log supplies twelve months of data."}
  ],
  "verifications": [
    {"name": "verifyPlatformPortability", "requirement_ids": ["R-001"], "method": "demonstration", "description": "Install and run the system on Windows NT and exercise the main functions."},
    {"name": "verifyUnitControlAndInit", "requirement_ids": ["R-002", "R-006", "R-009"], "method": "test", "description": "Simulate thermostats and units. Check that activation occurs at the pre-defined deviation, and that initialization turns all units off before re-evaluating the thermostats."},
    {"name": "verifyThermostatIdentity", "requirement_ids": ["R-003"], "method": "inspection", "description": "Inspect the configuration and data model to confirm unique thermostat identifiers."},
    {"name": "verifyMaxUnitsOn", "requirement_ids": ["R-004", "R-010"], "method": "test", "description": "Request more units than the maximum. Verify that the excess requests are denied and that a denial event is generated and recorded."},
    {"name": "verifyReportedDeviation", "requirement_ids": ["R-005"], "method": "analysis", "description": "Analyse the reported temperature against a reference to confirm the deviation is no more than 3 F."},
    {"name": "verifyRangeAndLimits", "requirement_ids": ["R-007", "R-008", "R-011"], "method": "test", "description": "Inject valid, invalid and overtemperature readings and setting changes. Verify that only valid readings are acted on and that alarms are raised for invalid or over-limit values."},
    {"name": "verifySettingChange", "requirement_ids": ["R-012"], "method": "demonstration", "description": "Supervisor changes the setting of any thermostat and the new setting takes effect."},
    {"name": "verifyReports", "requirement_ids": ["R-013"], "method": "test", "description": "Generate the twelve-month history report and the statistical summary for a selected month from seeded history data."}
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
```