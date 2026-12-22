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
  "normalized_text": "The THEMAS system shall ensure that each thermostat has a unique identifier by which that thermostat is identified in the THEMAS system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "original_text": "There shall be a maximum number of heating or cooling units that can be on at any given time.",
  "normalized_text": "The THEMAS system shall enforce a maximum number of heating or cooling units that can be on at any given time.",
  "type": "non-functional",
  "subtype": "other",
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
    "parameter": "maximum deviation of reported temperature",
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
  "normalized_text": "When the THEMAS system is initialized, it shall first turn off all heating and cooling units, and then check all thermostats and determine whether any thermostat setting requires a heating or cooling unit to be turned on.",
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
  "normalized_text": "When a request to turn on a heating unit or cooling unit is denied, the THEMAS system shall generate an event and record that event.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-011",
  "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
  "normalized_text": "The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-012",
  "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
  "normalized_text": "The THEMAS system shall generate an alarm condition when the reported temperature has exceeded the defined limits.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-013",
  "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
  "normalized_text": "The THEMAS system shall provide the supervisor with a mechanism to change the temperature setting of any thermostat in the system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-014",
  "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
  "normalized_text": "The THEMAS system shall provide the supervisor with the ability to select between two types of reports: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "operational history period",
    "operator": "=",
    "value": "twelve",
    "unit": "months",
    "source_quote": "the operational history of the THEMAS system for the past twelve months",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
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
   "ports": [],
   "attributes": [
    {
     "name": "operatingSystem",
     "type": "String",
     "value": "Microsoft Windows NT",
     "source_requirement": "R-001"
    }
   ],
   "external": false
  },
  {
   "name": "ThermostatRegistry",
   "usage_name": "thermostatRegistry",
   "description": "Holds the unique identifier and current temperature setpoint of every thermostat defined in THEMAS. Accepts setpoint changes and exposes thermostat records to the controller.",
   "parent": "themas",
   "ports": [
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "TemperatureSetpoint"
     ]
    },
    {
     "name": "registryPort",
     "port_type": "RegistryPort",
     "direction": "out",
     "items": [
      "ThermostatRecord"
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
   "external": false
  },
  {
   "name": "TemperatureMonitor",
   "usage_name": "temperatureMonitor",
   "description": "Receives raw thermostat readings, rejects readings outside the valid range, checks the deviation bound, detects overtemperature, and raises alarms for invalid or out-of-limit values.",
   "parent": "themas",
   "ports": [
    {
     "name": "sensorIn",
     "port_type": "SensorFeedPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "validatedOut",
     "port_type": "ValidReadingPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "AlarmCondition"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxDeviation",
     "type": "Real",
     "value": "3",
     "unit": "degrees Fahrenheit",
     "source_requirement": "R-005"
    },
    {
     "name": "validRangeLimit",
     "type": "Real",
     "unit": "degrees Fahrenheit",
     "source_requirement": "R-007"
    },
    {
     "name": "overtemperatureLimit",
     "type": "Real",
     "unit": "degrees Fahrenheit",
     "source_requirement": "R-008"
    }
   ],
   "external": false
  },
  {
   "name": "HvacController",
   "usage_name": "hvacController",
   "description": "Controls heating and cooling units. On initialization it turns all units off, then scans thermostat settings and activates units as needed. It enforces the maximum number of simultaneously active units, activates units when temperature exceeds setpoint by a predefined amount, and emits an event when a unit request is denied.",
   "parent": "themas",
   "ports": [
    {
     "name": "validatedIn",
     "port_type": "ValidReadingPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "registryIn",
     "port_type": "RegistryPort",
     "direction": "in",
     "items": [
      "ThermostatRecord"
     ]
    },
    {
     "name": "unitLink",
     "port_type": "ActuatorCommandPort",
     "direction": "inout",
     "items": [
      "UnitCommand",
      "CommandResponse"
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
     "name": "maxUnitsOn",
     "type": "Integer",
     "source_requirement": "R-004"
    },
    {
     "name": "activationDelta",
     "type": "Real",
     "unit": "degrees Fahrenheit",
     "source_requirement": "R-009"
    }
   ],
   "external": false
  },
  {
   "name": "HeatingCoolingUnit",
   "usage_name": "heatingCoolingUnit",
   "description": "A heating or cooling unit defined as part of THEMAS. Accepts on and off commands and reports whether each command was accepted.",
   "parent": "themas",
   "ports": [
    {
     "name": "controlLink",
     "port_type": "ActuatorCommandPort",
     "direction": "inout",
     "items": [
      "UnitCommand",
      "CommandResponse"
     ]
    }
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
    {
     "name": "eventIn",
     "port_type": "EventPort",
     "direction": "in",
     "items": [
      "SystemEvent",
      "AlarmCondition"
     ]
    },
    {
     "name": "reportPort",
     "port_type": "ReportPort",
     "direction": "inout",
     "items": [
      "ReportRequest",
      "OperationalHistory",
      "StatisticalSummary"
     ]
    }
   ],
   "attributes": [
    {
     "name": "historyPeriod",
     "type": "Integer",
     "value": "12",
     "unit": "months",
     "source_requirement": "R-014"
    }
   ],
   "external": false
  },
  {
   "name": "SupervisorConsole",
   "usage_name": "supervisorConsole",
   "description": "Supervisor-facing interface. Lets the supervisor change any thermostat setpoint and select between the operational history report and the monthly statistical summary.",
   "parent": "themas",
   "ports": [
    {
     "name": "supervisorLink",
     "port_type": "SupervisorCommandPort",
     "direction": "inout",
     "items": [
      "SetpointChangeRequest",
      "ReportRequest"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "TemperatureSetpoint"
     ]
    },
    {
     "name": "reportLink",
     "port_type": "ReportPort",
     "direction": "inout",
     "items": [
      "ReportRequest",
      "OperationalHistory",
      "StatisticalSummary"
     ]
    }
   ],
   "attributes": [
    {
     "name": "reportTypeCount",
     "type": "Integer",
     "value": "2",
     "source_requirement": "R-014"
    }
   ],
   "external": false
  },
  {
   "name": "ThermostatDevice",
   "usage_name": "thermostat",
   "description": "External field thermostat that reports measured temperature to THEMAS. Its setpoint is changed through THEMAS.",
   "ports": [
    {
     "name": "reportOut",
     "port_type": "SensorFeedPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "*",
   "external": true
  },
  {
   "name": "Supervisor",
   "usage_name": "supervisor",
   "description": "Human operator who changes thermostat setpoints and requests reports.",
   "ports": [
    {
     "name": "interaction",
     "port_type": "SupervisorCommandPort",
     "direction": "inout",
     "items": [
      "SetpointChangeRequest",
      "ReportRequest"
     ]
    }
   ],
   "attributes": [],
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
   "description": "Raw temperature readings from field thermostats enter the monitor for validation."
  },
  {
   "name": "validatedReadings",
   "source": "temperatureMonitor.validatedOut",
   "target": "hvacController.validatedIn",
   "description": "Only readings within the valid range are forwarded to the controller."
  },
  {
   "name": "registryLink",
   "source": "thermostatRegistry.registryPort",
   "target": "hvacController.registryIn",
   "description": "Thermostat identifiers and setpoints are provided to the controller for the initialization scan and control decisions."
  },
  {
   "name": "unitControl",
   "source": "hvacController.unitLink",
   "target": "heatingCoolingUnit.controlLink",
   "description": "On and off commands to heating and cooling units, with accept or deny responses."
  },
  {
   "name": "alarmEvents",
   "source": "temperatureMonitor.alarmOut",
   "target": "eventLogger.eventIn",
   "description": "Invalid-value and overtemperature alarm conditions are recorded."
  },
  {
   "name": "controllerEvents",
   "source": "hvacController.eventOut",
   "target": "eventLogger.eventIn",
   "description": "Denied unit requests are recorded as system events."
  },
  {
   "name": "setpointChange",
   "source": "supervisorConsole.setpointOut",
   "target": "thermostatRegistry.setpointIn",
   "description": "Supervisor-initiated setpoint changes are applied to the registry."
  },
  {
   "name": "reportRequests",
   "source": "supervisorConsole.reportLink",
   "target": "eventLogger.reportPort",
   "description": "Report selection is passed to the logger, which returns the requested report."
  },
  {
   "name": "supervisorInteraction",
   "source": "supervisor.interaction",
   "target": "supervisorConsole.supervisorLink",
   "description": "Supervisor commands and report selections enter THEMAS through the console."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "themas"
   ],
   "rationale": "Platform portability is a property of the system as a whole, so it is allocated to the root system that runs on Windows NT."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "hvacController"
   ],
   "rationale": "The controller is the component that commands the heating and cooling units."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "thermostatRegistry"
   ],
   "rationale": "The registry owns thermostat identity and ensures each thermostat has a unique identifier."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "hvacController"
   ],
   "rationale": "The controller decides which units may be on and enforces the maximum simultaneous active count."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "The monitor checks that reported temperatures stay within the 3 degree Fahrenheit deviation bound."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "hvacController"
   ],
   "rationale": "The controller performs the initialization sequence: all units off, then a scan of thermostat settings to decide activations."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "Range validation of reported temperatures happens in the monitor before any value reaches control."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "The monitor evaluates reported temperatures against the overtemperature limits."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "hvacController"
   ],
   "rationale": "The controller compares current temperature with setpoint and activates the appropriate unit when the predefined threshold is exceeded."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "hvacController",
    "eventLogger"
   ],
   "rationale": "Shared: the controller generates the event when a request is denied, and the event logger records it."
  },
  {
   "requirement_id": "R-011",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "The monitor detects invalid reported values and raises the alarm condition."
  },
  {
   "requirement_id": "R-012",
   "components": [
    "temperatureMonitor"
   ],
   "rationale": "The monitor detects reported temperatures beyond the defined limits and raises the alarm condition."
  },
  {
   "requirement_id": "R-013",
   "components": [
    "supervisorConsole",
    "thermostatRegistry"
   ],
   "rationale": "Shared: the console provides the supervisor mechanism to change a setpoint, and the registry applies the change to the thermostat record."
  },
  {
   "requirement_id": "R-014",
   "components": [
    "eventLogger",
    "supervisorConsole"
   ],
   "rationale": "Shared: the logger produces the twelve-month history and monthly summary, and the console lets the supervisor select between them."
  }
 ],
 "verifications": [
  {
   "name": "verifyWindowsNtDeployment",
   "requirement_ids": [
    "R-001"
   ],
   "method": "inspection",
   "description": "Inspect the build and deployment configuration to confirm the system targets and runs on Microsoft Windows NT."
  },
  {
   "name": "verifyUnitControl",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Command each defined heating and cooling unit on and off through the controller and confirm the unit state changes."
  },
  {
   "name": "verifyUniqueThermostatIds",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Register multiple thermostats, including an attempted duplicate, and confirm each identifier is unique and the duplicate is rejected."
  },
  {
   "name": "verifyMaxActiveUnits",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Request more units than the configured maximum and confirm that no more than the maximum are active at any time."
  },
  {
   "name": "verifyTemperatureDeviation",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Inject reference temperatures and confirm the reported value deviates by no more than 3 degrees Fahrenheit."
  },
  {
   "name": "verifyInitializationSequence",
   "requirement_ids": [
    "R-006"
   ],
   "method": "demonstration",
   "description": "Power-cycle THEMAS and confirm all units are turned off first, then thermostat settings are checked and the required units are activated."
  },
  {
   "name": "verifyValidRangeFilter",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Send readings inside and outside the valid range and confirm only in-range readings drive control."
  },
  {
   "name": "verifyOvertemperatureDetection",
   "requirement_ids": [
    "R-008"
   ],
   "method": "test",
   "description": "Apply reported and setpoint-changed values above and below the overtemperature limits and confirm correct detection."
  },
  {
   "name": "verifyActivationThreshold",
   "requirement_ids": [
    "R-009"
   ],
   "method": "test",
   "description": "Raise the temperature above the setpoint by the predefined amount and confirm the appropriate unit is activated."
  },
  {
   "name": "verifyDeniedRequestEvent",
   "requirement_ids": [
    "R-010"
   ],
   "method": "test",
   "description": "Force a unit activation request to be denied and confirm an event is generated and stored in the log."
  },
  {
   "name": "verifyInvalidReadingAlarm",
   "requirement_ids": [
    "R-011"
   ],
   "method": "test",
   "description": "Report invalid temperature values and confirm an alarm condition is raised for each."
  },
  {
   "name": "verifyOutOfLimitAlarm",
   "requirement_ids": [
    "R-012"
   ],
   "method": "test",
   "description": "Report temperatures beyond the defined limits and confirm an alarm condition is raised."
  },
  {
   "name": "verifySetpointChange",
   "requirement_ids": [
    "R-013"
   ],
   "method": "demonstration",
   "description": "Using the supervisor console, change the setpoint of each thermostat and confirm the new setpoint is applied."
  },
  {
   "name": "verifyReportSelection",
   "requirement_ids": [
    "R-014"
   ],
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
  "The Windows NT operating system is treated as the host platform and is not modelled as an internal component.",
  "[consistency] component heatingCoolingUnit satisfies no requirement (possibly unnecessary)"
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

