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
  "normalized_text": "The system shall correct the hypochlorite dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual free chlorine at outlet",
    "operator": "=",
    "value": "0.3",
    "unit": "mg/L",
    "source_quote": "at 0.3 mg/L",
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
    "parameter": "residual chlorine low alarm threshold",
    "operator": "<",
    "value": "0.1",
    "unit": "mg/L",
    "source_quote": "below 0.1 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "residual chlorine high alarm threshold",
    "operator": ">",
    "value": "0.6",
    "unit": "mg/L",
    "source_quote": "above 0.6 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "alarm delay duration",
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
    "parameter": "hypochlorite tank level",
    "operator": "<",
    "value": "15",
    "unit": "%",
    "source_quote": "below 15 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-5",
  "original_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "normalized_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "type": "functional",
  "subtype": null,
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
    "operator": "<=",
    "value": "\u00b10.02",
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
    "source_quote": "IEC 62443 security level 2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-10",
  "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
  "normalized_text": "The system shall retain records of chlorine values for at least 3 years.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": [
   {
    "parameter": "record retention period",
    "operator": ">=",
    "value": "3",
    "unit": "years",
    "source_quote": "at least 3 years",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ChlorineDosingSystem",
 "description": "A flow-proportional hypochlorite dosing system with residual-chlorine feedback trim for a water treatment outlet. A controller computes the dose from measured water flow (feed-forward) and corrects it using the free-chlorine analyser at the outlet (feedback) to hold 0.3 mg/L. The controller stops dosing at zero flow, supports automatic/manual mode selection from a local HMI, raises residual-chlorine alarms with a 5 minute delay, warns on low tank level, forwards values and alarms to the utility SCADA, protects remote access to IEC 62443 SL2, and logs chlorine values for at least 3 years.",
 "boundary": [
  "Inside: DosingController, FlowMeter, ChlorineAnalyser, TankLevelSensor, DosingPump, LocalHmi, ScadaGateway, RemoteAccessGuard, DataHistorian",
  "Outside: Operator, UtilityScada, water main/pipework, hypochlorite tank and chemical (physical process), plant power supply, remote engineering users"
 ],
 "components": [
  {
   "name": "DosingController",
   "usage_name": "dosingController",
   "description": "Control logic: flow-proportional dosing, residual chlorine trim, zero-flow stop, auto/manual mode handling, alarm and warning evaluation with delay.",
   "ports": [
    {
     "name": "flowIn",
     "port_type": "FlowSignalPort",
     "direction": "in",
     "items": [
      "FlowMeasurement"
     ]
    },
    {
     "name": "chlorineIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineMeasurement"
     ]
    },
    {
     "name": "levelIn",
     "port_type": "LevelSignalPort",
     "direction": "in",
     "items": [
      "TankLevelMeasurement"
     ]
    },
    {
     "name": "pumpCmdOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "DoseCommand"
     ]
    },
    {
     "name": "hmiPort",
     "port_type": "HmiDataPort",
     "direction": "inout",
     "items": [
      "ModeRequest",
      "OperatorDisplayData"
     ]
    },
    {
     "name": "dataOut",
     "port_type": "ProcessDataPort",
     "direction": "out",
     "items": [
      "ProcessData",
      "AlarmEvent"
     ]
    },
    {
     "name": "remoteAccessPort",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "EngineeringAccessData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "chlorineSetpoint",
     "type": "Real",
     "value": "0.3",
     "unit": "mg/L",
     "source_requirement": "WT-2"
    },
    {
     "name": "lowChlorineAlarmThreshold",
     "type": "Real",
     "value": "0.1",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "highChlorineAlarmThreshold",
     "type": "Real",
     "value": "0.6",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "alarmDelay",
     "type": "DurationValue",
     "value": "5",
     "unit": "min",
     "source_requirement": "WT-3"
    },
    {
     "name": "lowTankLevelWarning",
     "type": "Real",
     "value": "15",
     "unit": "%",
     "source_requirement": "WT-4"
    },
    {
     "name": "zeroFlowStopThreshold",
     "type": "Real",
     "value": "0",
     "source_requirement": "WT-7"
    }
   ],
   "external": false
  },
  {
   "name": "FlowMeter",
   "usage_name": "flowMeter",
   "description": "Measures the treated water flow.",
   "ports": [
    {
     "name": "flowOut",
     "port_type": "FlowSignalPort",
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
   "description": "Online analyser measuring residual free chlorine at the outlet.",
   "ports": [
    {
     "name": "chlorineOut",
     "port_type": "ChlorineSignalPort",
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
   "name": "TankLevelSensor",
   "usage_name": "tankLevelSensor",
   "description": "Measures hypochlorite tank level in percent.",
   "ports": [
    {
     "name": "levelOut",
     "port_type": "LevelSignalPort",
     "direction": "out",
     "items": [
      "TankLevelMeasurement"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DosingPump",
   "usage_name": "dosingPump",
   "description": "Metering pump delivering hypochlorite at the commanded rate.",
   "ports": [
    {
     "name": "pumpCmdIn",
     "port_type": "PumpCommandPort",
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
   "name": "LocalHmi",
   "usage_name": "localHmi",
   "description": "Local operator interface for auto/manual selection, manual dose entry, and display of values, alarms and warnings.",
   "ports": [
    {
     "name": "controllerPort",
     "port_type": "HmiDataPort",
     "direction": "inout",
     "items": [
      "ModeRequest",
      "OperatorDisplayData"
     ]
    },
    {
     "name": "operatorPort",
     "port_type": "OperatorInteractionPort",
     "direction": "inout",
     "items": [
      "OperatorInteraction"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ScadaGateway",
   "usage_name": "scadaGateway",
   "description": "Communications interface transmitting measured values and alarms to the utility SCADA.",
   "ports": [
    {
     "name": "dataIn",
     "port_type": "ProcessDataPort",
     "direction": "in",
     "items": [
      "ProcessData",
      "AlarmEvent"
     ]
    },
    {
     "name": "scadaPort",
     "port_type": "ScadaLinkPort",
     "direction": "out",
     "items": [
      "ScadaTelegram"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RemoteAccessGuard",
   "usage_name": "remoteAccessGuard",
   "description": "Security boundary for remote access to the controller (authentication, authorisation, encrypted channel) meeting IEC 62443 SL2.",
   "ports": [
    {
     "name": "controllerSide",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "EngineeringAccessData"
     ]
    },
    {
     "name": "remoteSide",
     "port_type": "RemoteLinkPort",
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
   "description": "Stores time-stamped chlorine values for at least 3 years.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "ProcessDataPort",
     "direction": "in",
     "items": [
      "ProcessData",
      "AlarmEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "Real",
     "value": "3",
     "unit": "years",
     "source_requirement": "WT-10"
    }
   ],
   "external": false
  },
  {
   "name": "Operator",
   "usage_name": "operator",
   "description": "Plant operator using the local HMI.",
   "ports": [
    {
     "name": "hmiSide",
     "port_type": "OperatorInteractionPort",
     "direction": "inout",
     "items": [
      "OperatorInteraction"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "UtilityScada",
   "usage_name": "utilityScada",
   "description": "Utility supervisory control and data acquisition system.",
   "ports": [
    {
     "name": "gatewaySide",
     "port_type": "ScadaLinkPort",
     "direction": "in",
     "items": [
      "ScadaTelegram"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "FlowSignalPort",
  "ChlorineSignalPort",
  "LevelSignalPort",
  "PumpCommandPort",
  "HmiDataPort",
  "ProcessDataPort",
  "RemoteAccessPort",
  "RemoteLinkPort",
  "ScadaLinkPort",
  "OperatorInteractionPort"
 ],
 "interfaces": [
  "FlowSignalInterface",
  "ChlorineSignalInterface",
  "LevelSignalInterface",
  "PumpCommandInterface",
  "HmiInterface",
  "ProcessDataInterface",
  "RemoteAccessInterface",
  "ScadaInterface",
  "OperatorInterface"
 ],
 "connections": [
  {
   "name": "flowToController",
   "source": "flowMeter.flowOut",
   "target": "dosingController.flowIn",
   "interface": "FlowSignalInterface",
   "description": "Measured water flow to controller."
  },
  {
   "name": "chlorineToController",
   "source": "chlorineAnalyser.chlorineOut",
   "target": "dosingController.chlorineIn",
   "interface": "ChlorineSignalInterface",
   "description": "Outlet residual chlorine to controller."
  },
  {
   "name": "levelToController",
   "source": "tankLevelSensor.levelOut",
   "target": "dosingController.levelIn",
   "interface": "LevelSignalInterface",
   "description": "Tank level to controller."
  },
  {
   "name": "controllerToPump",
   "source": "dosingController.pumpCmdOut",
   "target": "dosingPump.pumpCmdIn",
   "interface": "PumpCommandInterface",
   "description": "Dose command to pump."
  },
  {
   "name": "controllerToHmi",
   "source": "dosingController.hmiPort",
   "target": "localHmi.controllerPort",
   "interface": "HmiInterface",
   "description": "Mode requests and display data/alarms/warnings."
  },
  {
   "name": "controllerToGateway",
   "source": "dosingController.dataOut",
   "target": "scadaGateway.dataIn",
   "interface": "ProcessDataInterface",
   "description": "Measured values and alarms for SCADA."
  },
  {
   "name": "controllerToHistorian",
   "source": "dosingController.dataOut",
   "target": "dataHistorian.recordIn",
   "interface": "ProcessDataInterface",
   "description": "Chlorine values for long-term records."
  },
  {
   "name": "controllerToRemoteGuard",
   "source": "dosingController.remoteAccessPort",
   "target": "remoteAccessGuard.controllerSide",
   "interface": "RemoteAccessInterface",
   "description": "All remote access to the controller passes through the guard."
  },
  {
   "name": "operatorToHmi",
   "source": "operator.hmiSide",
   "target": "localHmi.operatorPort",
   "interface": "OperatorInterface",
   "description": "Operator interaction."
  },
  {
   "name": "gatewayToScada",
   "source": "scadaGateway.scadaPort",
   "target": "utilityScada.gatewaySide",
   "interface": "ScadaInterface",
   "description": "Telemetry to utility SCADA."
  }
 ],
 "allocations": [
  {
   "requirement_id": "WT-1",
   "components": [
    "dosingController"
   ],
   "rationale": "Feed-forward dose calculation from flow is controller logic."
  },
  {
   "requirement_id": "WT-2",
   "components": [
    "dosingController"
   ],
   "rationale": "Feedback trim of dose using analyser value is controller logic."
  },
  {
   "requirement_id": "WT-3",
   "components": [
    "dosingController"
   ],
   "rationale": "Threshold and 5 minute delay alarm evaluation is in the controller."
  },
  {
   "requirement_id": "WT-4",
   "components": [
    "dosingController"
   ],
   "rationale": "Level threshold evaluation and warning generation; HMI displays it."
  },
  {
   "requirement_id": "WT-5",
   "components": [
    "scadaGateway"
   ],
   "rationale": "Gateway transmits values and alarms to SCADA."
  },
  {
   "requirement_id": "WT-6",
   "components": [
    "localHmi"
   ],
   "rationale": "Mode switching is performed by the operator on the local HMI; the controller honours the request."
  },
  {
   "requirement_id": "WT-7",
   "components": [
    "dosingController"
   ],
   "rationale": "Zero-flow dosing inhibit is controller logic."
  },
  {
   "requirement_id": "WT-8",
   "components": [
    "chlorineAnalyser"
   ],
   "rationale": "Accuracy is a property of the analyser."
  },
  {
   "requirement_id": "WT-9",
   "components": [
    "remoteAccessGuard"
   ],
   "rationale": "Remote access protection is realised by the guard."
  },
  {
   "requirement_id": "WT-10",
   "components": [
    "dataHistorian"
   ],
   "rationale": "Historian retains the records."
  }
 ],
 "verifications": [
  {
   "name": "verifyFlowProportionalDosing",
   "requirement_ids": [
    "WT-1"
   ],
   "method": "test",
   "description": "Step the simulated flow signal and check the dose command scales proportionally."
  },
  {
   "name": "verifyResidualControl",
   "requirement_ids": [
    "WT-2"
   ],
   "method": "test",
   "description": "Closed-loop test or simulation showing outlet residual settles at 0.3 mg/L after disturbances."
  },
  {
   "name": "verifyChlorineAlarms",
   "requirement_ids": [
    "WT-3"
   ],
   "method": "test",
   "description": "Inject residual values below 0.1 and above 0.6 mg/L; check alarm only after more than 5 minutes."
  },
  {
   "name": "verifyTankLevelWarning",
   "requirement_ids": [
    "WT-4"
   ],
   "method": "test",
   "description": "Lower simulated level below 15 % and check the operator warning."
  },
  {
   "name": "verifyScadaTransmission",
   "requirement_ids": [
    "WT-5"
   ],
   "method": "test",
   "description": "Check values and alarms arrive at a SCADA test endpoint."
  },
  {
   "name": "verifyModeSwitching",
   "requirement_ids": [
    "WT-6"
   ],
   "method": "demonstration",
   "description": "Operator switches auto/manual on the local HMI and dosing behaviour changes accordingly."
  },
  {
   "name": "verifyZeroFlowStop",
   "requirement_ids": [
    "WT-7"
   ],
   "method": "test",
   "description": "Set flow to zero in auto mode and confirm dosing stops."
  },
  {
   "name": "verifyAnalyserAccuracy",
   "requirement_ids": [
    "WT-8"
   ],
   "method": "test",
   "description": "Calibrate against reference standards and confirm error within ±0.02 mg/L."
  },
  {
   "name": "verifyRemoteAccessSecurity",
   "requirement_ids": [
    "WT-9"
   ],
   "method": "analysis",
   "description": "IEC 62443-3-3 SL2 assessment of remote access, supported by penetration/inspection of the guard."
  },
  {
   "name": "verifyRecordRetention",
   "requirement_ids": [
    "WT-10"
   ],
   "method": "inspection",
   "description": "Inspect historian storage sizing and retention configuration for at least 3 years."
  }
 ],
 "assumptions": [
  "Hypochlorite dosing is by a single metering pump whose rate is commanded by the controller.",
  "Dose is feed-forward on flow with feedback trim from the analyser (e.g. PI trim); the controller algorithm is not specified in the requirements.",
  "The 5 minute delay applies to both low and high alarm conditions.",
  "The low tank level warning is shown on the local HMI and also sent to SCADA as an alarm/event; the requirements only say 'warn the operator'.",
  "In manual mode the operator sets the dose rate on the local HMI; zero-flow stop (WT-7) is assumed to apply to automatic mode only, as stated, with manual-mode behaviour unspecified.",
  "WT-6 is allocated to LocalHmi; the controller's mode handling is considered supporting behaviour.",
  "Zero flow is detected as the flow measurement being at or below a configured noise deadband around 0; the 'zero' value is not verified in the source.",
  "Chlorine values recorded include alarm events; a historian is a separate component from the controller to meet the 3-year retention.",
  "Remote access is by a dedicated guard (firewall/VPN/authentication) between external networks and the controller; SL2 target is applied to this zone and conduit.",
  "Physical process elements (tank, pipework, sample line) are outside the logical architecture boundary.",
  "Signal interfaces (analogue/digital/fieldbus) are not specified and are left technology-neutral.",
  "Operator and UtilityScada are modelled as external actors only and carry no requirements.",
  "WT-8 accuracy is a ± tolerance, modelled as the attribute measurementAccuracy = 0.02 mg/L (magnitude).",
  "[consistency] component flowMeter satisfies no requirement (possibly unnecessary)",
  "[consistency] component tankLevelSensor satisfies no requirement (possibly unnecessary)",
  "[consistency] component dosingPump satisfies no requirement (possibly unnecessary)"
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

