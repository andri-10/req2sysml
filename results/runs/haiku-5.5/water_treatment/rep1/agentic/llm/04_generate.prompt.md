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
  "id": "WT-1",
  "original_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
  "normalized_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-2",
  "original_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "normalized_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual free chlorine at outlet (setpoint)",
    "operator": "=",
    "value": "0.3",
    "unit": "mg/L",
    "source_quote": "keep the residual free chlorine at the outlet at 0.3 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-3",
  "original_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "normalized_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual chlorine (lower alarm limit)",
    "operator": "<",
    "value": "0.1",
    "unit": "mg/L",
    "source_quote": "residual chlorine is below 0.1 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "residual chlorine (upper alarm limit)",
    "operator": ">",
    "value": "0.6",
    "unit": "mg/L",
    "source_quote": "above 0.6 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "duration of out-of-range condition before alarm",
    "operator": ">",
    "value": "5",
    "unit": "minutes",
    "source_quote": "for more than 5 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-4",
  "original_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
  "normalized_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "hypochlorite tank level (warning threshold)",
    "operator": "<",
    "value": "15",
    "unit": "%",
    "source_quote": "falls below 15 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-5",
  "original_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "normalized_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "type": "non-functional",
  "subtype": "interoperability",
  "constraints": []
 },
 {
  "id": "WT-6",
  "original_text": "Operators shall be able to switch between automatic and manual dosing on the local HMI.",
  "normalized_text": "The system shall allow operators to switch between automatic and manual dosing on the local HMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-7",
  "original_text": "Dosing shall stop automatically when the water flow is zero.",
  "normalized_text": "The system shall stop dosing automatically when the water flow is zero.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-8",
  "original_text": "The chlorine analyser shall have a measurement accuracy of \u00b10.02 mg/L.",
  "normalized_text": "The chlorine analyser shall have a measurement accuracy of \u00b10.02 mg/L.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "measurement accuracy",
    "operator": "\u00b1",
    "value": "0.02",
    "unit": "mg/L",
    "source_quote": "measurement accuracy of \u00b10.02 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-9",
  "original_text": "Remote access to the controller shall be protected according to IEC 62443 security level 2.",
  "normalized_text": "The system shall protect remote access to the controller according to IEC 62443 security level 2.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": [
   {
    "parameter": "IEC 62443 security level",
    "operator": "=",
    "value": "2",
    "unit": "",
    "source_quote": "according to IEC 62443 security level 2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-10",
  "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
  "normalized_text": "The system shall retain records of chlorine values for at least 3 years to meet drinking water regulations.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": [
   {
    "parameter": "record retention period",
    "operator": ">=",
    "value": "3",
    "unit": "years",
    "source_quote": "retained for at least 3 years",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ChlorineDosingControlSystem",
 "description": "A water-treatment chlorination subsystem that doses sodium hypochlorite in proportion to measured water flow and closed-loop corrects the dose so that the outlet residual free chlorine tracks a 0.3 mg/L setpoint. It monitors the residual against alarm limits, monitors the hypochlorite tank level, supports automatic and manual dosing from a local HMI, reports values and alarms to the utility SCADA, retains chlorine records for at least three years, and protects remote access to the controller at IEC 62443 security level 2.",
 "boundary": [
  "Inside: flow meter, chlorine analyser, hypochlorite tank level monitoring, dosing controller, dosing pump, alarm manager, local HMI, SCADA gateway, remote access gateway, data historian",
  "Outside: utility SCADA system (external), plant operator (external), remote engineer or maintainer (external), water pipe and outlet process, hypochlorite supply and tank physical hardware, drinking water regulator"
 ],
 "components": [
  {
   "name": "FlowMeter",
   "usage_name": "flowMeter",
   "description": "Measures the water flow rate in the treated water line; provides the basis for proportional dosing and zero-flow detection.",
   "ports": [
    {
     "name": "flowOut",
     "port_type": "MeasurementPort",
     "direction": "out",
     "items": [
      "FlowMeasurement"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ChlorineAnalyser",
   "usage_name": "chlorineAnalyser",
   "description": "Measures the residual free chlorine concentration at the outlet.",
   "ports": [
    {
     "name": "residualOut",
     "port_type": "MeasurementPort",
     "direction": "out",
     "items": [
      "ChlorineMeasurement"
     ]
    }
   ],
   "attributes": [
    {
     "name": "measurementAccuracy",
     "type": "Real",
     "value": "0.02",
     "unit": "mg/L",
     "source_requirement": "WT-8"
    }
   ],
   "external": false
  },
  {
   "name": "HypochloriteTankMonitor",
   "usage_name": "hypochloriteTankMonitor",
   "description": "Monitors the hypochlorite tank level and raises a low-level warning.",
   "ports": [
    {
     "name": "warningOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "AlarmEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "levelWarningThreshold",
     "type": "Real",
     "value": "15",
     "unit": "%",
     "source_requirement": "WT-4"
    }
   ],
   "external": false
  },
  {
   "name": "DosingController",
   "usage_name": "dosingController",
   "description": "Computes the flow-proportional dose, applies closed-loop correction to the 0.3 mg/L residual setpoint, stops dosing at zero flow, and arbitrates between automatic and manual mode.",
   "ports": [
    {
     "name": "flowIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "FlowMeasurement"
     ]
    },
    {
     "name": "residualIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "ChlorineMeasurement"
     ]
    },
    {
     "name": "modeIn",
     "port_type": "ModeCommandPort",
     "direction": "in",
     "items": [
      "ModeCommand"
     ]
    },
    {
     "name": "doseCmdOut",
     "port_type": "DoseCommandPort",
     "direction": "out",
     "items": [
      "DoseCommand"
     ]
    },
    {
     "name": "remoteIn",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "RemoteSession"
     ]
    }
   ],
   "attributes": [
    {
     "name": "setpointResidualChlorine",
     "type": "Real",
     "value": "0.3",
     "unit": "mg/L",
     "source_requirement": "WT-2"
    },
    {
     "name": "zeroFlowThreshold",
     "type": "Real",
     "value": "0",
     "source_requirement": "WT-7"
    }
   ],
   "external": false
  },
  {
   "name": "DosingPump",
   "usage_name": "dosingPump",
   "description": "Injects sodium hypochlorite into the water line at the commanded rate.",
   "ports": [
    {
     "name": "doseCmdIn",
     "port_type": "DoseCommandPort",
     "direction": "in",
     "items": [
      "DoseCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AlarmManager",
   "usage_name": "alarmManager",
   "description": "Evaluates the residual chlorine against the low and high alarm limits with a persistence timer and emits alarm events.",
   "ports": [
    {
     "name": "residualIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "ChlorineMeasurement"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "AlarmEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "lowerAlarmLimit",
     "type": "Real",
     "value": "0.1",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "upperAlarmLimit",
     "type": "Real",
     "value": "0.6",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "alarmDelay",
     "type": "DurationValue",
     "value": "5",
     "unit": "minutes",
     "source_requirement": "WT-3"
    }
   ],
   "external": false
  },
  {
   "name": "LocalHmi",
   "usage_name": "localHmi",
   "description": "Local operator interface for selecting automatic or manual dosing and for displaying values, alarms and warnings.",
   "ports": [
    {
     "name": "modeOut",
     "port_type": "ModeCommandPort",
     "direction": "out",
     "items": [
      "ModeCommand"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "AlarmEvent"
     ]
    },
    {
     "name": "operatorPort",
     "port_type": "OperatorPort",
     "direction": "inout",
     "items": [
      "OperatorInput"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ScadaGateway",
   "usage_name": "scadaGateway",
   "description": "Transmits measured values and alarms to the utility SCADA system.",
   "ports": [
    {
     "name": "dataIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "FlowMeasurement",
      "ChlorineMeasurement"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "AlarmEvent"
     ]
    },
    {
     "name": "utilityPort",
     "port_type": "ScadaPort",
     "direction": "inout",
     "items": [
      "ScadaMessage"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RemoteAccessGateway",
   "usage_name": "remoteAccessGateway",
   "description": "Mediates remote sessions to the controller, enforcing IEC 62443 security level 2 controls.",
   "ports": [
    {
     "name": "remotePort",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "RemoteSession"
     ]
    },
    {
     "name": "controllerPort",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "RemoteSession"
     ]
    }
   ],
   "attributes": [
    {
     "name": "securityLevel",
     "type": "Integer",
     "value": "2",
     "source_requirement": "WT-9"
    }
   ],
   "external": false
  },
  {
   "name": "DataHistorian",
   "usage_name": "dataHistorian",
   "description": "Stores chlorine measurement records for regulatory retention.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "ChlorineMeasurement"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "DurationValue",
     "value": "3",
     "unit": "years",
     "source_requirement": "WT-10"
    }
   ],
   "external": false
  },
  {
   "name": "UtilitySystem",
   "usage_name": "utilityScada",
   "description": "External utility SCADA system receiving values and alarms.",
   "ports": [
    {
     "name": "scadaPort",
     "port_type": "ScadaPort",
     "direction": "inout",
     "items": [
      "ScadaMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PlantOperator",
   "usage_name": "operator",
   "description": "Plant operator interacting with the local HMI.",
   "ports": [
    {
     "name": "operatorPort",
     "port_type": "OperatorPort",
     "direction": "inout",
     "items": [
      "OperatorInput"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "RemoteEngineer",
   "usage_name": "remoteEngineer",
   "description": "External remote engineer or maintainer accessing the controller.",
   "ports": [
    {
     "name": "remotePort",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "RemoteSession"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "MeasurementPort",
  "DoseCommandPort",
  "ModeCommandPort",
  "AlarmPort",
  "ScadaPort",
  "RemoteAccessPort",
  "OperatorPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "flowToController",
   "source": "flowMeter.flowOut",
   "target": "dosingController.flowIn",
   "description": "Flow measurement for proportional dosing and zero-flow stop."
  },
  {
   "name": "residualToController",
   "source": "chlorineAnalyser.residualOut",
   "target": "dosingController.residualIn",
   "description": "Outlet residual for closed-loop correction."
  },
  {
   "name": "residualToAlarm",
   "source": "chlorineAnalyser.residualOut",
   "target": "alarmManager.residualIn",
   "description": "Residual for limit and duration evaluation."
  },
  {
   "name": "residualToHistorian",
   "source": "chlorineAnalyser.residualOut",
   "target": "dataHistorian.recordIn",
   "description": "Chlorine records for retention."
  },
  {
   "name": "flowToScada",
   "source": "flowMeter.flowOut",
   "target": "scadaGateway.dataIn",
   "description": "Flow values reported to SCADA."
  },
  {
   "name": "residualToScada",
   "source": "chlorineAnalyser.residualOut",
   "target": "scadaGateway.dataIn",
   "description": "Residual values reported to SCADA."
  },
  {
   "name": "doseCommand",
   "source": "dosingController.doseCmdOut",
   "target": "dosingPump.doseCmdIn",
   "description": "Dose rate or stop command to the pump."
  },
  {
   "name": "modeCommand",
   "source": "localHmi.modeOut",
   "target": "dosingController.modeIn",
   "description": "Automatic or manual mode selection."
  },
  {
   "name": "alarmToHmi",
   "source": "alarmManager.alarmOut",
   "target": "localHmi.alarmIn",
   "description": "Residual alarms shown locally."
  },
  {
   "name": "alarmToScada",
   "source": "alarmManager.alarmOut",
   "target": "scadaGateway.alarmIn",
   "description": "Residual alarms forwarded to SCADA."
  },
  {
   "name": "tankWarningToHmi",
   "source": "hypochloriteTankMonitor.warningOut",
   "target": "localHmi.alarmIn",
   "description": "Low tank level warning shown locally."
  },
  {
   "name": "tankWarningToScada",
   "source": "hypochloriteTankMonitor.warningOut",
   "target": "scadaGateway.alarmIn",
   "description": "Low tank level warning forwarded to SCADA."
  },
  {
   "name": "scadaLink",
   "source": "scadaGateway.utilityPort",
   "target": "utilitySystem.scadaPort",
   "description": "Link to the utility SCADA."
  },
  {
   "name": "operatorLink",
   "source": "localHmi.operatorPort",
   "target": "operator.operatorPort",
   "description": "Operator interaction with the local HMI."
  },
  {
   "name": "remoteSessionLink",
   "source": "remoteEngineer.remotePort",
   "target": "remoteAccessGateway.remotePort",
   "description": "External remote session entry point."
  },
  {
   "name": "remoteToController",
   "source": "remoteAccessGateway.controllerPort",
   "target": "dosingController.remoteIn",
   "description": "Mediated remote access to the controller."
  }
 ],
 "allocations": [
  {
   "requirement_id": "WT-1",
   "components": [
    "dosingPump"
   ],
   "rationale": "The pump physically doses hypochlorite; the flow-proportional rate is computed by dosingController from flowMeter input."
  },
  {
   "requirement_id": "WT-2",
   "components": [
    "dosingController"
   ],
   "rationale": "Closed-loop correction of the dose to the 0.3 mg/L residual setpoint is control logic."
  },
  {
   "requirement_id": "WT-3",
   "components": [
    "alarmManager"
   ],
   "rationale": "Limit comparison and the 5-minute persistence timer are alarm logic."
  },
  {
   "requirement_id": "WT-4",
   "components": [
    "hypochloriteTankMonitor"
   ],
   "rationale": "Tank level monitoring and the 15 % threshold warning are realised by the tank monitor."
  },
  {
   "requirement_id": "WT-5",
   "components": [
    "scadaGateway"
   ],
   "rationale": "Transmission of values and alarms to the utility SCADA is the gateway's sole function."
  },
  {
   "requirement_id": "WT-6",
   "components": [
    "localHmi"
   ],
   "rationale": "Automatic/manual selection is provided on the local HMI and sent to the controller."
  },
  {
   "requirement_id": "WT-7",
   "components": [
    "dosingController"
   ],
   "rationale": "Stopping dosing on zero flow is a control decision based on flowMeter input."
  },
  {
   "requirement_id": "WT-8",
   "components": [
    "chlorineAnalyser"
   ],
   "rationale": "Measurement accuracy is a property of the analyser."
  },
  {
   "requirement_id": "WT-9",
   "components": [
    "remoteAccessGateway"
   ],
   "rationale": "Remote access protection at IEC 62443 SL2 is enforced at the remote access gateway."
  },
  {
   "requirement_id": "WT-10",
   "components": [
    "dataHistorian"
   ],
   "rationale": "Long-term storage and retention of chlorine records is the historian's function."
  }
 ],
 "verifications": [
  {
   "name": "verifyProportionalDosing",
   "requirement_ids": [
    "WT-1"
   ],
   "method": "test",
   "description": "Step the simulated flow through a range and confirm the pump dose rate is proportional to flow."
  },
  {
   "name": "verifyResidualSetpointControl",
   "requirement_ids": [
    "WT-2"
   ],
   "method": "test",
   "description": "Closed-loop simulation confirms the outlet residual converges to 0.3 mg/L under disturbances."
  },
  {
   "name": "verifyResidualAlarm",
   "requirement_ids": [
    "WT-3"
   ],
   "method": "test",
   "description": "Inject residuals below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes; confirm alarm only after more than 5 minutes."
  },
  {
   "name": "verifyTankLevelWarning",
   "requirement_ids": [
    "WT-4"
   ],
   "method": "test",
   "description": "Lower simulated tank level through 15 % and confirm the warning is raised."
  },
  {
   "name": "verifyScadaTransmission",
   "requirement_ids": [
    "WT-5"
   ],
   "method": "demonstration",
   "description": "Demonstrate values and alarms received at the utility SCADA test instance."
  },
  {
   "name": "verifyLocalModeSwitch",
   "requirement_ids": [
    "WT-6"
   ],
   "method": "test",
   "description": "Switch between automatic and manual on the local HMI and confirm the controller mode changes."
  },
  {
   "name": "verifyZeroFlowStop",
   "requirement_ids": [
    "WT-7"
   ],
   "method": "test",
   "description": "Set flow to zero during automatic dosing and confirm dosing stops."
  },
  {
   "name": "verifyAnalyserAccuracy",
   "requirement_ids": [
    "WT-8"
   ],
   "method": "analysis",
   "description": "Calibrate against reference standards and confirm the error is within ±0.02 mg/L."
  },
  {
   "name": "verifyRemoteAccessSecurity",
   "requirement_ids": [
    "WT-9"
   ],
   "method": "inspection",
   "description": "Assess remote access controls against IEC 62443 security level 2 requirements."
  },
  {
   "name": "verifyRecordRetention",
   "requirement_ids": [
    "WT-10"
   ],
   "method": "inspection",
   "description": "Confirm the historian configuration retains chlorine records for at least 3 years."
  }
 ],
 "assumptions": [
  "The proportional dose ratio (mg per litre of flow per dose unit) is not specified and is set by commissioning.",
  "Alarm limits are treated as strict comparisons (below 0.1 and above 0.6 mg/L); values equal to the limits do not alarm.",
  "The 5-minute persistence timer applies to both the low and high limit conditions and resets when the residual returns in range.",
  "Zero flow is interpreted as zero at the flow sensor's resolution, with no tolerance band.",
  "The tank level sensor is part of HypochloriteTankMonitor; its measurement principle and accuracy are not specified.",
  "The chlorine analyser accuracy requirement is verified by calibration, not by a specified test interval.",
  "Manual dosing mode uses a manually entered dose rate from the local HMI; the manual rate is not specified in the requirements.",
  "The SCADA communication protocol and update rate are not specified; the gateway is assumed to use a standard utility protocol.",
  "IEC 62443 security level 2 is applied to the remote access path to the controller only, not to the full local network.",
  "The data historian is an on-site component; the retention period applies to chlorine values only.",
  "The residual alarm and tank warning are reported through the same AlarmPort item type for simplicity.",
  "Flow measurement, residual measurement, and tank level measurement are assumed to be available as digital signals to the controller.",
  "The system is assumed to operate continuously with no redundancy requirement stated in the source.",
  "[consistency] component flowMeter satisfies no requirement (possibly unnecessary)"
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

