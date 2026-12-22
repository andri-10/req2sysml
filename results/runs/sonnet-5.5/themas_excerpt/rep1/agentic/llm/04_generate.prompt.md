# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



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
    "source_quote": "maximum deviation value of 3 degrees Fahrenheit",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-006",
  "original_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.",
  "normalized_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units, then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
  "normalized_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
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
  "normalized_text": "When a request for a heating or cooling unit to be turned on is denied, the THEMAS system shall generate an event and record that event.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-011",
  "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
  "normalized_text": "The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-012",
  "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
  "normalized_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-013",
  "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
  "normalized_text": "The THEMAS system shall provide the supervisor the ability to select between two report types: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month.",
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
   "ports": [
    {
     "name": "rawReadingIn",
     "port_type": "TemperatureReportPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "validReadingOut",
     "port_type": "ValidatedReadingPort",
     "direction": "out",
     "items": [
      "ValidatedReading"
     ]
    },
    {
     "name": "invalidReadingOut",
     "port_type": "AlarmTriggerPort",
     "direction": "out",
     "items": [
      "AlarmTrigger"
     ]
    }
   ],
   "attributes": [
    {
     "name": "thermostatId",
     "type": "String",
     "source_requirement": "R-003"
    },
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
    }
   ],
   "external": false
  },
  {
   "name": "ControlLogic",
   "usage_name": "controlLogic",
   "description": "Holds the current temperature settings and overtemperature limits. It compares valid readings and changed settings against the limits, requests unit activation when the reading exceeds the setting by the predefined amount, and runs the initialization sequence (all units off, then re-evaluate all thermostats).",
   "ports": [
    {
     "name": "validReadingIn",
     "port_type": "ValidatedReadingPort",
     "direction": "in",
     "items": [
      "ValidatedReading"
     ]
    },
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "SetpointChange"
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
     "name": "limitAlarmOut",
     "port_type": "AlarmTriggerPort",
     "direction": "out",
     "items": [
      "AlarmTrigger"
     ]
    }
   ],
   "attributes": [
    {
     "name": "overtemperatureLimit",
     "type": "Real",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-008"
    },
    {
     "name": "activationThreshold",
     "type": "Real",
     "unit": "degreesFahrenheit",
     "source_requirement": "R-009"
    }
   ],
   "external": false
  },
  {
   "name": "UnitController",
   "usage_name": "unitController",
   "description": "Sole commander of the heating and cooling units. It turns all units off at initialization, grants or denies on-requests based on the maximum number of units allowed on, and generates an event when a request is denied.",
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
     "name": "unitCommandOut",
     "port_type": "UnitCommandPort",
     "direction": "out",
     "items": [
      "UnitCommand"
     ]
    },
    {
     "name": "denialEventOut",
     "port_type": "EventRecordPort",
     "direction": "out",
     "items": [
      "SystemEvent"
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
   "name": "AlarmManager",
   "usage_name": "alarmManager",
   "description": "Generates alarm conditions on invalid temperature reports or exceeded limits, notifies the supervisor interface and records the alarm.",
   "ports": [
    {
     "name": "invalidReadingIn",
     "port_type": "AlarmTriggerPort",
     "direction": "in",
     "items": [
      "AlarmTrigger"
     ]
    },
    {
     "name": "limitAlarmIn",
     "port_type": "AlarmTriggerPort",
     "direction": "in",
     "items": [
      "AlarmTrigger"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmNotificationPort",
     "direction": "out",
     "items": [
      "AlarmNotification"
     ]
    },
    {
     "name": "alarmEventOut",
     "port_type": "EventRecordPort",
     "direction": "out",
     "items": [
      "SystemEvent"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "HistoryStore",
   "usage_name": "historyStore",
   "description": "Persistently records events (denied requests, alarms) and operational data, and serves queries for report generation.",
   "ports": [
    {
     "name": "denialEventIn",
     "port_type": "EventRecordPort",
     "direction": "in",
     "items": [
      "SystemEvent"
     ]
    },
    {
     "name": "alarmEventIn",
     "port_type": "EventRecordPort",
     "direction": "in",
     "items": [
      "SystemEvent"
     ]
    },
    {
     "name": "dataQueryPort",
     "port_type": "ReportDataPort",
     "direction": "inout",
     "items": [
      "HistoryQuery",
      "HistoryData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriodMonths",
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
   "description": "Produces the two supervisor-selectable reports: the operational history for the past twelve months and a statistical summary for a selected month.",
   "ports": [
    {
     "name": "reportServicePort",
     "port_type": "ReportServicePort",
     "direction": "inout",
     "items": [
      "ReportRequest",
      "Report"
     ]
    },
    {
     "name": "dataQueryPort",
     "port_type": "ReportDataPort",
     "direction": "inout",
     "items": [
      "HistoryQuery",
      "HistoryData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "historyReportPeriod",
     "type": "Integer",
     "value": "12",
     "unit": "months",
     "source_requirement": "R-013"
    }
   ],
   "external": false
  },
  {
   "name": "SupervisorInterface",
   "usage_name": "supervisorInterface",
   "description": "Supervisor-facing console: accepts temperature-setting changes and report selections, and presents reports and alarms.",
   "ports": [
    {
     "name": "consolePort",
     "port_type": "SupervisorConsolePort",
     "direction": "inout",
     "items": [
      "SetpointChange",
      "ReportRequest",
      "Report",
      "AlarmNotification"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "SetpointChange"
     ]
    },
    {
     "name": "reportServicePort",
     "port_type": "ReportServicePort",
     "direction": "inout",
     "items": [
      "ReportRequest",
      "Report"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmNotificationPort",
     "direction": "in",
     "items": [
      "AlarmNotification"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Supervisor",
   "usage_name": "supervisor",
   "description": "Human operator who changes thermostat settings, selects reports and receives alarms.",
   "ports": [
    {
     "name": "consolePort",
     "port_type": "SupervisorConsolePort",
     "direction": "inout",
     "items": [
      "SetpointChange",
      "ReportRequest",
      "Report",
      "AlarmNotification"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ThermostatDevice",
   "usage_name": "thermostatDevice",
   "description": "Physical thermostat that reports a temperature.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "TemperatureReportPort",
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
   "description": "Physical heating or cooling unit that accepts on/off commands.",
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
  {
   "name": "thermostatToMonitor",
   "source": "thermostatDevice.readingOut",
   "target": "thermostatMonitor.rawReadingIn",
   "interface": "TemperatureReportInterface",
   "description": "Raw temperature readings from thermostats."
  },
  {
   "name": "monitorToControl",
   "source": "thermostatMonitor.validReadingOut",
   "target": "controlLogic.validReadingIn",
   "interface": "ValidatedReadingInterface",
   "description": "Valid readings tagged with thermostat ID."
  },
  {
   "name": "monitorToAlarm",
   "source": "thermostatMonitor.invalidReadingOut",
   "target": "alarmManager.invalidReadingIn",
   "interface": "AlarmTriggerInterface",
   "description": "Invalid temperature notices."
  },
  {
   "name": "controlToAlarm",
   "source": "controlLogic.limitAlarmOut",
   "target": "alarmManager.limitAlarmIn",
   "interface": "AlarmTriggerInterface",
   "description": "Overtemperature limit exceeded."
  },
  {
   "name": "controlToUnits",
   "source": "controlLogic.unitRequestOut",
   "target": "unitController.unitRequestIn",
   "interface": "UnitRequestInterface",
   "description": "Requests to turn units on or off, including initialization."
  },
  {
   "name": "unitControllerToUnit",
   "source": "unitController.unitCommandOut",
   "target": "heatingCoolingUnit.commandIn",
   "interface": "UnitCommandInterface",
   "description": "Granted on/off commands."
  },
  {
   "name": "denialToHistory",
   "source": "unitController.denialEventOut",
   "target": "historyStore.denialEventIn",
   "interface": "EventRecordInterface",
   "description": "Denied unit-on event."
  },
  {
   "name": "alarmToHistory",
   "source": "alarmManager.alarmEventOut",
   "target": "historyStore.alarmEventIn",
   "interface": "EventRecordInterface",
   "description": "Alarm event recorded."
  },
  {
   "name": "alarmToSupervisorInterface",
   "source": "alarmManager.alarmOut",
   "target": "supervisorInterface.alarmIn",
   "interface": "AlarmNotificationInterface",
   "description": "Alarm presented to the supervisor."
  },
  {
   "name": "setpointToControl",
   "source": "supervisorInterface.setpointOut",
   "target": "controlLogic.setpointIn",
   "interface": "SetpointInterface",
   "description": "Temperature setting changes."
  },
  {
   "name": "reportRequestPath",
   "source": "supervisorInterface.reportServicePort",
   "target": "reportGenerator.reportServicePort",
   "interface": "ReportServiceInterface",
   "description": "Report selection and returned report."
  },
  {
   "name": "reportDataPath",
   "source": "reportGenerator.dataQueryPort",
   "target": "historyStore.dataQueryPort",
   "interface": "ReportDataInterface",
   "description": "Historical data queries."
  },
  {
   "name": "supervisorConsoleLink",
   "source": "supervisor.consolePort",
   "target": "supervisorInterface.consolePort",
   "interface": "SupervisorConsoleInterface",
   "description": "Supervisor interaction."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "thermostatMonitor",
    "controlLogic",
    "unitController",
    "alarmManager",
    "historyStore",
    "reportGenerator",
    "supervisorInterface"
   ],
   "rationale": "The Windows NT portability constraint applies to all internal software components."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "unitController"
   ],
   "rationale": "UnitController is the only component that commands the heating and cooling units."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "thermostatMonitor"
   ],
   "rationale": "Each incoming reading is associated with a unique thermostat ID at the monitor."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "unitController"
   ],
   "rationale": "The maximum-units-on limit is enforced where on-requests are granted or denied."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "thermostatMonitor"
   ],
   "rationale": "Reported-temperature deviation is checked at the thermostat input."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "controlLogic",
    "unitController"
   ],
   "rationale": "UnitController turns all units off; ControlLogic then re-evaluates all thermostats and requests units back on."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "thermostatMonitor"
   ],
   "rationale": "Valid-range filtering gates which readings reach the control logic."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "controlLogic"
   ],
   "rationale": "ControlLogic holds the limits and evaluates both readings and setting changes against them."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "controlLogic"
   ],
   "rationale": "ControlLogic compares reading with setting and issues the activation request."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "unitController",
    "historyStore"
   ],
   "rationale": "UnitController generates the denial event; HistoryStore records it."
  },
  {
   "requirement_id": "R-011",
   "components": [
    "alarmManager"
   ],
   "rationale": "AlarmManager generates alarm conditions from invalid-reading and limit-exceeded triggers."
  },
  {
   "requirement_id": "R-012",
   "components": [
    "supervisorInterface",
    "controlLogic"
   ],
   "rationale": "SupervisorInterface provides the mechanism; ControlLogic applies the new setting."
  },
  {
   "requirement_id": "R-013",
   "components": [
    "reportGenerator",
    "supervisorInterface"
   ],
   "rationale": "SupervisorInterface offers the report selection; ReportGenerator produces the two report types."
  }
 ],
 "verifications": [
  {
   "name": "verifyPlatform",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Install and execute the full system on Windows NT and run the functional test suite."
  },
  {
   "name": "verifyUnitControl",
   "requirement_ids": [
    "R-002",
    "R-004"
   ],
   "method": "test",
   "description": "Command all defined units and attempt to exceed the maximum number on; confirm the excess requests are denied."
  },
  {
   "name": "verifyThermostatIdentity",
   "requirement_ids": [
    "R-003"
   ],
   "method": "inspection",
   "description": "Inspect the configuration and the readings to confirm each thermostat has a unique ID."
  },
  {
   "name": "verifyReportedDeviation",
   "requirement_ids": [
    "R-005"
   ],
   "method": "analysis",
   "description": "Analyse reported versus reference temperature to show the deviation is at most 3 degrees Fahrenheit."
  },
  {
   "name": "verifyInitialization",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Initialize with units on and thermostats demanding heat or cooling; confirm all units go off first and the required units are then turned on."
  },
  {
   "name": "verifyRangeFiltering",
   "requirement_ids": [
    "R-007",
    "R-011"
   ],
   "method": "test",
   "description": "Inject in-range, out-of-range and over-limit readings; confirm only in-range readings drive control and the invalid or over-limit ones raise alarms."
  },
  {
   "name": "verifyOvertemperatureDetection",
   "requirement_ids": [
    "R-008",
    "R-009"
   ],
   "method": "test",
   "description": "Vary readings and settings around the overtemperature limit and the activation threshold; confirm detection and unit activation."
  },
  {
   "name": "verifyDenialEvent",
   "requirement_ids": [
    "R-010"
   ],
   "method": "test",
   "description": "Force a denied on-request and confirm an event is generated and recorded in the history."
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
   "name": "verifyReports",
   "requirement_ids": [
    "R-013"
   ],
   "method": "test",
   "description": "Request the twelve-month operational history and a statistical summary for a selected month; check the content and period."
  }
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

