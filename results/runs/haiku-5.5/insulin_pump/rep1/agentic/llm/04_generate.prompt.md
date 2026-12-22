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
  "id": "IP-01",
  "original_text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
  "normalized_text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "basal profile duration",
    "operator": "=",
    "value": "24",
    "unit": "hour",
    "source_quote": "programmable 24-hour profile",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-02",
  "original_text": "The patient shall be able to request a bolus dose between 0.05 and 25 units.",
  "normalized_text": "The pump shall allow the patient to request a bolus dose between 0.05 and 25 units.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "bolus dose",
    "operator": ">=",
    "value": "0.05",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   },
   {
    "parameter": "bolus dose",
    "operator": "<=",
    "value": "25",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-03",
  "original_text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
  "normalized_text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "CGM reading interval",
    "operator": "=",
    "value": "5",
    "unit": "minutes",
    "source_quote": "every 5 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-04",
  "original_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
  "normalized_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "CGM glucose value",
    "operator": "<",
    "value": "70",
    "unit": "mg/dL",
    "source_quote": "falls below 70 mg/dL",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-05",
  "original_text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
  "normalized_text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "IP-06",
  "original_text": "The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.",
  "normalized_text": "The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "missed insulin volume at time of alarm",
    "operator": "<=",
    "value": "1",
    "unit": "unit",
    "source_quote": "before more than 1 unit of insulin is missed",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-07",
  "original_text": "A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount.",
  "normalized_text": "The pump shall not deliver more than 0.5 units of insulin above the programmed amount as a result of a single fault.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "insulin over-delivery above programmed amount due to a single fault",
    "operator": "<=",
    "value": "0.5",
    "unit": "units",
    "source_quote": "more than 0.5 units of insulin above the programmed amount",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-08",
  "original_text": "Delivery accuracy shall be within \u00b15 % for bolus volumes of 1 unit or more.",
  "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with a delivery accuracy within \u00b15 %.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "delivery accuracy tolerance",
    "operator": "\u00b1",
    "value": "5",
    "unit": "%",
    "source_quote": "within \u00b15 %",
    "verified_in_source": true
   },
   {
    "parameter": "bolus volume",
    "operator": ">=",
    "value": "1",
    "unit": "unit",
    "source_quote": "bolus volumes of 1 unit or more",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-09",
  "original_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
  "normalized_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "warning lead time before battery or reservoir depletion",
    "operator": ">=",
    "value": "4",
    "unit": "hours",
    "source_quote": "at least 4 hours before",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-10",
  "original_text": "Only paired devices shall be able to send commands to the pump.",
  "normalized_text": "The pump shall accept commands only from paired devices.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "IP-11",
  "original_text": "The pump software shall be developed according to IEC 62304 class C.",
  "normalized_text": "The pump software shall be developed according to IEC 62304 class C.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "InsulinPumpSystem",
 "description": "The InsulinPumpSystem is a wearable insulin pump that delivers basal insulin from a programmable 24-hour profile and patient-requested boluses, receives CGM glucose readings every 5 minutes, suspends basal delivery when glucose falls below 70 mg/dL, and detects occlusions. Its logical architecture separates delivery functions (basal scheduling, bolus management, delivery mechanism), safety functions (glucose safety guard, delivery over-delivery monitor, occlusion detector), status and alerting (status monitor, user interface), and command security (pairing manager), all coordinated under a single pump controller that carries the IEC 62304 class C software development obligation. External actors are the patient, the CGM sensor and paired devices.",
 "boundary": [
  "Inside: basal scheduler, bolus manager, delivery mechanism, CGM interface, glucose safety guard, delivery safety monitor, occlusion detector, status monitor, user interface, pairing manager, pump controller",
  "Outside: patient (user), CGM sensor, paired remote devices, insulin reservoir and battery as physical sources observed through the status monitor"
 ],
 "components": [
  {
   "name": "PumpController",
   "usage_name": "insulinPumpController",
   "description": "Top-level pump software that coordinates all pump functions and is the unit developed under the IEC 62304 class C process.",
   "ports": [],
   "attributes": [
    {
     "name": "developmentStandard",
     "type": "String",
     "value": "IEC 62304 class C",
     "source_requirement": "IP-11"
    }
   ],
   "external": false
  },
  {
   "name": "BasalScheduler",
   "usage_name": "basalScheduler",
   "description": "Executes the programmable 24-hour basal profile and honours a suspend command from the glucose safety guard.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "profileOut",
     "port_type": "InsulinDeliveryPort",
     "direction": "out",
     "items": [
      "InsulinDose"
     ]
    },
    {
     "name": "suspendIn",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "ControlCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "profileDuration",
     "type": "DurationValue",
     "value": "24",
     "unit": "hour",
     "source_requirement": "IP-01"
    }
   ],
   "external": false
  },
  {
   "name": "BolusManager",
   "usage_name": "bolusManager",
   "description": "Validates patient bolus requests against the allowed dose range and produces bolus dose commands.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "requestIn",
     "port_type": "PatientCommandPort",
     "direction": "in",
     "items": [
      "BolusRequest"
     ]
    },
    {
     "name": "doseOut",
     "port_type": "InsulinDeliveryPort",
     "direction": "out",
     "items": [
      "InsulinDose"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minBolusDose",
     "type": "Real",
     "value": "0.05",
     "unit": "unit",
     "source_requirement": "IP-02"
    },
    {
     "name": "maxBolusDose",
     "type": "Real",
     "value": "25",
     "unit": "unit",
     "source_requirement": "IP-02"
    }
   ],
   "external": false
  },
  {
   "name": "DeliveryMechanism",
   "usage_name": "deliveryMechanism",
   "description": "Drives the reservoir pump to physically deliver basal and bolus insulin and reports delivered volumes.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "doseIn",
     "port_type": "InsulinDeliveryPort",
     "direction": "in",
     "items": [
      "InsulinDose"
     ]
    },
    {
     "name": "feedbackOut",
     "port_type": "DeliveryFeedbackPort",
     "direction": "out",
     "items": [
      "DeliveryReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "deliveryAccuracyTolerance",
     "type": "Real",
     "value": "5",
     "unit": "%",
     "source_requirement": "IP-08"
    },
    {
     "name": "minAccuracyBolusVolume",
     "type": "Real",
     "value": "1",
     "unit": "unit",
     "source_requirement": "IP-08"
    }
   ],
   "external": false
  },
  {
   "name": "DeliverySafetyMonitor",
   "usage_name": "deliverySafetyMonitor",
   "description": "Independently monitors delivery reports and raises an alarm if a single fault would cause over-delivery beyond the limit.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "feedbackIn",
     "port_type": "DeliveryFeedbackPort",
     "direction": "in",
     "items": [
      "DeliveryReport"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "Alarm"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxOverDeliveryPerFault",
     "type": "Real",
     "value": "0.5",
     "unit": "units",
     "source_requirement": "IP-07"
    }
   ],
   "external": false
  },
  {
   "name": "CgmInterface",
   "usage_name": "cgmInterface",
   "description": "Receives glucose readings from the CGM sensor at the 5-minute reading interval and forwards them internally.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "sensorIn",
     "port_type": "CgmDataPort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "glucoseOut",
     "port_type": "CgmDataPort",
     "direction": "out",
     "items": [
      "GlucoseReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "readingInterval",
     "type": "Real",
     "value": "5",
     "unit": "minutes",
     "source_requirement": "IP-03"
    }
   ],
   "external": false
  },
  {
   "name": "GlucoseSafetyGuard",
   "usage_name": "glucoseSafetyGuard",
   "description": "Compares CGM glucose values with the hypoglycaemia threshold and commands basal suspension when the value falls below it.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "glucoseIn",
     "port_type": "CgmDataPort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "suspendOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "ControlCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "suspendThreshold",
     "type": "Real",
     "value": "70",
     "unit": "mg/dL",
     "source_requirement": "IP-04"
    }
   ],
   "external": false
  },
  {
   "name": "OcclusionDetector",
   "usage_name": "occlusionDetector",
   "description": "Detects an occlusion in the insulin delivery path and alarms before more than the allowed volume is missed.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "feedbackIn",
     "port_type": "DeliveryFeedbackPort",
     "direction": "in",
     "items": [
      "DeliveryReport"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "Alarm"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxMissedVolumeBeforeAlarm",
     "type": "Real",
     "value": "1",
     "unit": "unit",
     "source_requirement": "IP-06"
    }
   ],
   "external": false
  },
  {
   "name": "StatusMonitor",
   "usage_name": "statusMonitor",
   "description": "Tracks remaining insulin, battery state and last bolus, and raises depletion warnings at least 4 hours ahead.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "feedbackIn",
     "port_type": "DeliveryFeedbackPort",
     "direction": "in",
     "items": [
      "DeliveryReport"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "StatusDataPort",
     "direction": "out",
     "items": [
      "StatusData"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "Alarm"
     ]
    }
   ],
   "attributes": [
    {
     "name": "warningLeadTime",
     "type": "Real",
     "value": "4",
     "unit": "hours",
     "source_requirement": "IP-09"
    }
   ],
   "external": false
  },
  {
   "name": "UserInterface",
   "usage_name": "userInterface",
   "description": "Presents remaining insulin, battery status, last bolus and alarms to the patient and captures patient interactions.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "patientIn",
     "port_type": "PatientCommandPort",
     "direction": "in",
     "items": [
      "Command",
      "BolusRequest"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "PatientCommandPort",
     "direction": "out",
     "items": [
      "Command",
      "BolusRequest"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "StatusDataPort",
     "direction": "in",
     "items": [
      "StatusData"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "Alarm"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PairingManager",
   "usage_name": "pairingManager",
   "description": "Accepts commands only from paired devices and forwards verified commands to the bolus manager.",
   "parent": "insulinPumpController",
   "ports": [
    {
     "name": "localIn",
     "port_type": "PatientCommandPort",
     "direction": "in",
     "items": [
      "Command",
      "BolusRequest"
     ]
    },
    {
     "name": "remoteIn",
     "port_type": "PatientCommandPort",
     "direction": "in",
     "items": [
      "Command",
      "BolusRequest"
     ]
    },
    {
     "name": "verifiedOut",
     "port_type": "PatientCommandPort",
     "direction": "out",
     "items": [
      "Command",
      "BolusRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "pairedDevicesOnly",
     "type": "Boolean",
     "value": "true",
     "source_requirement": "IP-10"
    }
   ],
   "external": false
  },
  {
   "name": "Patient",
   "usage_name": "patientUser",
   "description": "The person wearing the pump who requests boluses and reads the display.",
   "ports": [
    {
     "name": "interactionOut",
     "port_type": "PatientCommandPort",
     "direction": "out",
     "items": [
      "BolusRequest"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CgmSensor",
   "usage_name": "cgmSensor",
   "description": "External continuous glucose monitor providing glucose readings every 5 minutes.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "CgmDataPort",
     "direction": "out",
     "items": [
      "GlucoseReading"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PairedDevice",
   "usage_name": "pairedDevice",
   "description": "External paired remote device that may send commands to the pump.",
   "ports": [
    {
     "name": "commandOut",
     "port_type": "PatientCommandPort",
     "direction": "out",
     "items": [
      "Command",
      "BolusRequest"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "PatientCommandPort",
  "CgmDataPort",
  "InsulinDeliveryPort",
  "DeliveryFeedbackPort",
  "StatusDataPort",
  "AlarmPort",
  "ControlPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "patientRequest",
   "source": "patientUser.interactionOut",
   "target": "userInterface.patientIn",
   "description": "Patient bolus request entered at the pump."
  },
  {
   "name": "localCommand",
   "source": "userInterface.commandOut",
   "target": "pairingManager.localIn",
   "description": "Local pump commands routed for pairing check."
  },
  {
   "name": "remoteCommand",
   "source": "pairedDevice.commandOut",
   "target": "pairingManager.remoteIn",
   "description": "Remote command from a paired device."
  },
  {
   "name": "verifiedBolusRequest",
   "source": "pairingManager.verifiedOut",
   "target": "bolusManager.requestIn",
   "description": "Command accepted after pairing check."
  },
  {
   "name": "glucoseReadingIn",
   "source": "cgmSensor.readingOut",
   "target": "cgmInterface.sensorIn",
   "description": "CGM readings every 5 minutes."
  },
  {
   "name": "glucoseReadingForward",
   "source": "cgmInterface.glucoseOut",
   "target": "glucoseSafetyGuard.glucoseIn",
   "description": "Glucose values checked against 70 mg/dL threshold."
  },
  {
   "name": "basalSuspend",
   "source": "glucoseSafetyGuard.suspendOut",
   "target": "basalScheduler.suspendIn",
   "description": "Suspend command halting basal delivery."
  },
  {
   "name": "basalDose",
   "source": "basalScheduler.profileOut",
   "target": "deliveryMechanism.doseIn",
   "description": "Basal insulin doses per 24-hour profile."
  },
  {
   "name": "bolusDose",
   "source": "bolusManager.doseOut",
   "target": "deliveryMechanism.doseIn",
   "description": "Validated bolus doses."
  },
  {
   "name": "deliveryReportToSafety",
   "source": "deliveryMechanism.feedbackOut",
   "target": "deliverySafetyMonitor.feedbackIn",
   "description": "Delivered volumes for over-delivery monitoring."
  },
  {
   "name": "deliveryReportToOcclusion",
   "source": "deliveryMechanism.feedbackOut",
   "target": "occlusionDetector.feedbackIn",
   "description": "Delivery progress for occlusion detection."
  },
  {
   "name": "deliveryReportToStatus",
   "source": "deliveryMechanism.feedbackOut",
   "target": "statusMonitor.feedbackIn",
   "description": "Delivered volumes for reservoir and last bolus tracking."
  },
  {
   "name": "statusData",
   "source": "statusMonitor.statusOut",
   "target": "userInterface.statusIn",
   "description": "Remaining insulin, battery and last bolus for display."
  },
  {
   "name": "overDeliveryAlarm",
   "source": "deliverySafetyMonitor.alarmOut",
   "target": "userInterface.alarmIn",
   "description": "Over-delivery alarm presented to patient."
  },
  {
   "name": "occlusionAlarm",
   "source": "occlusionDetector.alarmOut",
   "target": "userInterface.alarmIn",
   "description": "Occlusion alarm presented to patient."
  },
  {
   "name": "depletionWarning",
   "source": "statusMonitor.alarmOut",
   "target": "userInterface.alarmIn",
   "description": "Battery or reservoir depletion warning presented to patient."
  }
 ],
 "allocations": [
  {
   "requirement_id": "IP-01",
   "components": [
    "basalScheduler"
   ],
   "rationale": "Basal profile scheduling is owned by the basal scheduler."
  },
  {
   "requirement_id": "IP-02",
   "components": [
    "bolusManager"
   ],
   "rationale": "Bolus request range validation is owned by the bolus manager."
  },
  {
   "requirement_id": "IP-03",
   "components": [
    "cgmInterface"
   ],
   "rationale": "CGM reception at the 5-minute interval is owned by the CGM interface."
  },
  {
   "requirement_id": "IP-04",
   "components": [
    "glucoseSafetyGuard"
   ],
   "rationale": "Low-glucose basal suspension decision is owned by the glucose safety guard."
  },
  {
   "requirement_id": "IP-05",
   "components": [
    "userInterface"
   ],
   "rationale": "Display of remaining insulin, battery and last bolus is a user interface function, using data from the status monitor."
  },
  {
   "requirement_id": "IP-06",
   "components": [
    "occlusionDetector"
   ],
   "rationale": "Occlusion detection and alarm timing are owned by the occlusion detector."
  },
  {
   "requirement_id": "IP-07",
   "components": [
    "deliverySafetyMonitor"
   ],
   "rationale": "Independent monitoring that limits single-fault over-delivery is owned by the delivery safety monitor."
  },
  {
   "requirement_id": "IP-08",
   "components": [
    "deliveryMechanism"
   ],
   "rationale": "Physical delivery accuracy is a property of the delivery mechanism."
  },
  {
   "requirement_id": "IP-09",
   "components": [
    "statusMonitor"
   ],
   "rationale": "Depletion prediction and early warning are owned by the status monitor."
  },
  {
   "requirement_id": "IP-10",
   "components": [
    "pairingManager"
   ],
   "rationale": "Pairing-based command acceptance is enforced by the pairing manager."
  },
  {
   "requirement_id": "IP-11",
   "components": [
    "insulinPumpController"
   ],
   "rationale": "The development standard applies to the pump software as a whole, owned by the pump controller."
  }
 ],
 "verifications": [
  {
   "name": "verifyBasalProfile",
   "requirement_ids": [
    "IP-01"
   ],
   "method": "test",
   "description": "Load a 24-hour basal profile and confirm delivered basal matches the programmed profile over 24 hours."
  },
  {
   "name": "verifyBolusRequestRange",
   "requirement_ids": [
    "IP-02"
   ],
   "method": "test",
   "description": "Request boluses at 0.04, 0.05, 25 and 25.01 units and confirm acceptance only within 0.05 to 25 units."
  },
  {
   "name": "verifyCgmReadingInterval",
   "requirement_ids": [
    "IP-03"
   ],
   "method": "test",
   "description": "Simulate a CGM sensor over several hours and confirm readings are received every 5 minutes."
  },
  {
   "name": "verifyLowGlucoseSuspend",
   "requirement_ids": [
    "IP-04"
   ],
   "method": "test",
   "description": "Inject glucose values at 69, 70 and 71 mg/dL and confirm basal suspends only below 70 mg/dL."
  },
  {
   "name": "verifyStatusDisplay",
   "requirement_ids": [
    "IP-05"
   ],
   "method": "demonstration",
   "description": "Operate the pump and confirm remaining insulin, battery status and last bolus are shown on the display."
  },
  {
   "name": "verifyOcclusionAlarm",
   "requirement_ids": [
    "IP-06"
   ],
   "method": "analysis",
   "description": "Analyse occlusion detection timing and volume missed at alarm; supplement with a test that injects an occlusion and measures missed volume at alarm."
  },
  {
   "name": "verifyOverDeliveryLimit",
   "requirement_ids": [
    "IP-07"
   ],
   "method": "analysis",
   "description": "Perform a fault tree analysis of single faults in delivery and confirm over-delivery is at most 0.5 units; supplement with fault injection tests."
  },
  {
   "name": "verifyBolusAccuracy",
   "requirement_ids": [
    "IP-08"
   ],
   "method": "test",
   "description": "Deliver boluses of 1 unit or more and measure delivered volume against programmed volume, confirming error within plus or minus 5 percent."
  },
  {
   "name": "verifyDepletionWarning",
   "requirement_ids": [
    "IP-09"
   ],
   "method": "test",
   "description": "Simulate battery and reservoir depletion and confirm the warning appears at least 4 hours before depletion."
  },
  {
   "name": "verifyPairedCommandsOnly",
   "requirement_ids": [
    "IP-10"
   ],
   "method": "test",
   "description": "Send commands from paired and unpaired devices and confirm only paired-device commands are accepted."
  },
  {
   "name": "verifyIec62304Process",
   "requirement_ids": [
    "IP-11"
   ],
   "method": "inspection",
   "description": "Audit the software development records against IEC 62304 class C process requirements."
  }
 ],
 "assumptions": [
  "Basal profile segment rates and bolus delivery mechanics are not specified; they are treated as design details of the basal scheduler and delivery mechanism.",
  "Occlusion detection method (for example pressure sensing or delivery-time monitoring) is not specified; the occlusion detector consumes delivery reports as its sensing input.",
  "The 1-unit missed-volume limit for occlusion alarms and the 0.5-unit single-fault limit are treated as design targets for the respective monitors.",
  "The 4-hour depletion warning is assumed to be based on remaining reservoir or battery life at the current delivery rate, computed by the status monitor.",
  "Battery and reservoir levels are assumed to be sensed internally and not provided by external systems.",
  "The local pump user interface is routed through the pairing manager so that all command sources are checked against the paired-device rule of IP-10.",
  "Glucose values are assumed to be expressed in mg/dL as in IP-04; no unit conversion is modelled.",
  "The requirement does not state when basal delivery resumes after a low-glucose suspension; resumption logic is left to the glucose safety guard and basal scheduler design.",
  "Bolus accuracy (IP-08) is interpreted as applying to the delivery mechanism; the 1-unit minimum for accuracy is treated as the bolus volume threshold above which the tolerance applies.",
  "The IEC 62304 class C requirement (IP-11) is allocated to the pump controller as the software-level owner; it is verified by process inspection rather than product test.",
  "Multiple sources are assumed to be permitted into a single input port (for example deliveryMechanism.doseIn and userInterface.alarmIn), representing shared signal paths.",
  "Patient, CGM sensor and paired device are modelled as external actors with interaction ports; their internal behaviour is out of scope."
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

