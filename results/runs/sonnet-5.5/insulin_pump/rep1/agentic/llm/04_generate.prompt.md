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
    "source_quote": "24-hour profile",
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
    "parameter": "bolus dose minimum",
    "operator": ">=",
    "value": "0.05",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   },
   {
    "parameter": "bolus dose maximum",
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
  "type": "functional",
  "subtype": null,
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
    "parameter": "CGM glucose threshold for basal suspension",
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
  "normalized_text": "The pump shall detect an occlusion and raise an alarm before more than 1 unit of insulin is missed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "missed insulin before occlusion alarm",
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
  "normalized_text": "The pump shall ensure that a single fault does not result in delivery of more than 0.5 units of insulin above the programmed amount.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "excess insulin delivery under single fault",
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
  "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with an accuracy within \u00b15 %.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "bolus delivery accuracy",
    "operator": "<=",
    "value": "\u00b15",
    "unit": "%",
    "source_quote": "within \u00b15 %",
    "verified_in_source": true
   },
   {
    "parameter": "bolus volume to which accuracy applies",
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
    "parameter": "warning lead time before depletion",
    "operator": ">=",
    "value": "4",
    "unit": "hours",
    "source_quote": "at least 4 hours",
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
 "system_name": "InsulinPump",
 "description": "A wearable insulin pump that delivers basal insulin from a programmable 24-hour profile and patient-requested boluses. It receives CGM glucose readings every 5 minutes and suspends basal delivery on low glucose. A TherapyController decides what to deliver. An independent SafetyMonitor gates every delivery command and watches delivery feedback, so that a single fault cannot cause more than 0.5 units of over-delivery, and it detects occlusions before more than 1 unit is missed. A DeliveryMechanism holds the reservoir and meters the insulin. A PowerSupply reports battery state. A UserInterface shows status and raises alarms and warnings. A CommunicationModule accepts data and commands only from paired devices. All pump software is developed to IEC 62304 class C.",
 "boundary": [
  "Inside: TherapyController, SafetyMonitor, DeliveryMechanism (including the insulin reservoir and occlusion sensing), PowerSupply (battery), UserInterface, CommunicationModule, and the pump software running on them.",
  "Outside: Patient (user), Cgm (continuous glucose monitor), PairedDevice (e.g. remote controller or smartphone app), and the infusion set and body.",
  "The insulin cartridge and infusion set are physically outside the system. The reservoir level and the downstream occlusion are observed through the DeliveryMechanism."
 ],
 "components": [
  {
   "name": "TherapyController",
   "usage_name": "therapyController",
   "description": "Holds the programmable 24-hour basal profile and validates bolus requests against the allowed range. It consumes CGM readings, suspends basal delivery below the glucose threshold, and issues delivery commands. It also derives the display data (remaining insulin, battery status, last bolus) and the depletion warnings.",
   "ports": [
    {
     "name": "glucoseIn",
     "port_type": "GlucoseDataPort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "commandIn",
     "port_type": "PumpCommandPort",
     "direction": "in",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "bolusRequestIn",
     "port_type": "BolusRequestPort",
     "direction": "in",
     "items": [
      "BolusRequest"
     ]
    },
    {
     "name": "deliveryCmdOut",
     "port_type": "DeliveryCommandPort",
     "direction": "out",
     "items": [
      "DeliveryCommand"
     ]
    },
    {
     "name": "deliveryStatusIn",
     "port_type": "DeliveryStatusPort",
     "direction": "in",
     "items": [
      "DeliveryStatus"
     ]
    },
    {
     "name": "powerStatusIn",
     "port_type": "PowerStatusPort",
     "direction": "in",
     "items": [
      "BatteryStatus"
     ]
    },
    {
     "name": "displayOut",
     "port_type": "DisplayDataPort",
     "direction": "out",
     "items": [
      "DisplayData",
      "DepletionWarning"
     ]
    }
   ],
   "attributes": [
    {
     "name": "basalProfileDuration",
     "type": "DurationValue",
     "value": "24",
     "unit": "hour",
     "source_requirement": "IP-01"
    },
    {
     "name": "bolusMin",
     "type": "Real",
     "value": "0.05",
     "unit": "units",
     "source_requirement": "IP-02"
    },
    {
     "name": "bolusMax",
     "type": "Real",
     "value": "25",
     "unit": "units",
     "source_requirement": "IP-02"
    },
    {
     "name": "basalSuspendThreshold",
     "type": "Real",
     "value": "70",
     "unit": "mg/dL",
     "source_requirement": "IP-04"
    },
    {
     "name": "depletionWarningLeadTime",
     "type": "DurationValue",
     "value": "4",
     "unit": "hour",
     "source_requirement": "IP-09"
    }
   ],
   "external": false
  },
  {
   "name": "SafetyMonitor",
   "usage_name": "safetyMonitor",
   "description": "Independent supervisor on a separate channel that gates all delivery commands, cross-checks commanded against measured delivery, and can inhibit delivery. It detects occlusions from delivery feedback and raises alarms.",
   "ports": [
    {
     "name": "deliveryCmdIn",
     "port_type": "DeliveryCommandPort",
     "direction": "in",
     "items": [
      "DeliveryCommand"
     ]
    },
    {
     "name": "deliveryCmdOut",
     "port_type": "DeliveryCommandPort",
     "direction": "out",
     "items": [
      "DeliveryCommand"
     ]
    },
    {
     "name": "sensorIn",
     "port_type": "DeliveryStatusPort",
     "direction": "in",
     "items": [
      "DeliveryStatus"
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
     "name": "maxExcessDeliveryUnderSingleFault",
     "type": "Real",
     "value": "0.5",
     "unit": "units",
     "source_requirement": "IP-07"
    },
    {
     "name": "maxMissedInsulinBeforeOcclusionAlarm",
     "type": "Real",
     "value": "1",
     "unit": "units",
     "source_requirement": "IP-06"
    }
   ],
   "external": false
  },
  {
   "name": "DeliveryMechanism",
   "usage_name": "deliveryMechanism",
   "description": "Reservoir, drive and metering hardware that delivers basal and bolus insulin. It senses the delivered volume, the reservoir level and the delivery pressure or occlusion state.",
   "ports": [
    {
     "name": "deliveryCmdIn",
     "port_type": "DeliveryCommandPort",
     "direction": "in",
     "items": [
      "DeliveryCommand"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "DeliveryStatusPort",
     "direction": "out",
     "items": [
      "DeliveryStatus"
     ]
    },
    {
     "name": "statusToSafetyOut",
     "port_type": "DeliveryStatusPort",
     "direction": "out",
     "items": [
      "DeliveryStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "bolusAccuracy",
     "type": "Real",
     "value": "5",
     "unit": "%",
     "source_requirement": "IP-08"
    },
    {
     "name": "bolusAccuracyMinVolume",
     "type": "Real",
     "value": "1",
     "unit": "units",
     "source_requirement": "IP-08"
    }
   ],
   "external": false
  },
  {
   "name": "PowerSupply",
   "usage_name": "powerSupply",
   "description": "Battery and its monitoring. It reports the battery state and remaining runtime.",
   "ports": [
    {
     "name": "statusOut",
     "port_type": "PowerStatusPort",
     "direction": "out",
     "items": [
      "BatteryStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "UserInterface",
   "usage_name": "userInterface",
   "description": "Display and input elements. It shows remaining insulin, battery status and last bolus, accepts bolus requests from the patient, and presents alarms and depletion warnings.",
   "ports": [
    {
     "name": "patientIo",
     "port_type": "PatientInteractionPort",
     "direction": "inout",
     "items": [
      "PatientInput",
      "PatientOutput"
     ]
    },
    {
     "name": "bolusRequestOut",
     "port_type": "BolusRequestPort",
     "direction": "out",
     "items": [
      "BolusRequest"
     ]
    },
    {
     "name": "displayIn",
     "port_type": "DisplayDataPort",
     "direction": "in",
     "items": [
      "DisplayData",
      "DepletionWarning"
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
   "name": "CommunicationModule",
   "usage_name": "communicationModule",
   "description": "Wireless link to the CGM and to paired devices. It manages pairing and authentication, receives CGM readings every 5 minutes, and forwards commands only if they come from paired devices.",
   "ports": [
    {
     "name": "cgmLink",
     "port_type": "CgmLinkPort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "deviceLink",
     "port_type": "PairedDeviceLinkPort",
     "direction": "inout",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "glucoseOut",
     "port_type": "GlucoseDataPort",
     "direction": "out",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "cgmReadingInterval",
     "type": "DurationValue",
     "value": "5",
     "unit": "minute",
     "source_requirement": "IP-03"
    }
   ],
   "external": false
  },
  {
   "name": "Patient",
   "usage_name": "patient",
   "description": "Person wearing the pump. Programs the profile, requests boluses and responds to alarms.",
   "ports": [
    {
     "name": "interactionPort",
     "port_type": "PatientInteractionPort",
     "direction": "inout",
     "items": [
      "PatientInput",
      "PatientOutput"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Cgm",
   "usage_name": "cgm",
   "description": "External continuous glucose monitor that sends glucose readings.",
   "ports": [
    {
     "name": "dataOut",
     "port_type": "CgmLinkPort",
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
   "description": "External device (e.g. remote controller or phone app) that has been paired with the pump and can send commands.",
   "ports": [
    {
     "name": "linkPort",
     "port_type": "PairedDeviceLinkPort",
     "direction": "inout",
     "items": [
      "PumpCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "GlucoseDataPort",
  "PumpCommandPort",
  "BolusRequestPort",
  "DeliveryCommandPort",
  "DeliveryStatusPort",
  "PowerStatusPort",
  "DisplayDataPort",
  "AlarmPort",
  "PatientInteractionPort",
  "CgmLinkPort",
  "PairedDeviceLinkPort"
 ],
 "interfaces": [
  "CgmDataInterface",
  "PairedDeviceInterface",
  "PatientInterface",
  "InternalDataInterface",
  "DeliveryControlInterface"
 ],
 "connections": [
  {
   "name": "cgmToComm",
   "source": "cgm.dataOut",
   "target": "communicationModule.cgmLink",
   "interface": "CgmDataInterface",
   "description": "CGM glucose readings every 5 minutes."
  },
  {
   "name": "pairedDeviceToComm",
   "source": "pairedDevice.linkPort",
   "target": "communicationModule.deviceLink",
   "interface": "PairedDeviceInterface",
   "description": "Commands and data exchange with paired devices only."
  },
  {
   "name": "commGlucoseToTherapy",
   "source": "communicationModule.glucoseOut",
   "target": "therapyController.glucoseIn",
   "interface": "InternalDataInterface",
   "description": "Glucose readings forwarded to therapy logic."
  },
  {
   "name": "commCommandToTherapy",
   "source": "communicationModule.commandOut",
   "target": "therapyController.commandIn",
   "interface": "InternalDataInterface",
   "description": "Commands from authenticated paired devices."
  },
  {
   "name": "patientToUi",
   "source": "patient.interactionPort",
   "target": "userInterface.patientIo",
   "interface": "PatientInterface",
   "description": "Patient input and displayed or alarm output."
  },
  {
   "name": "uiBolusToTherapy",
   "source": "userInterface.bolusRequestOut",
   "target": "therapyController.bolusRequestIn",
   "interface": "InternalDataInterface",
   "description": "Bolus requests entered by the patient."
  },
  {
   "name": "therapyToSafety",
   "source": "therapyController.deliveryCmdOut",
   "target": "safetyMonitor.deliveryCmdIn",
   "interface": "DeliveryControlInterface",
   "description": "Delivery commands pass through the safety gate."
  },
  {
   "name": "safetyToDelivery",
   "source": "safetyMonitor.deliveryCmdOut",
   "target": "deliveryMechanism.deliveryCmdIn",
   "interface": "DeliveryControlInterface",
   "description": "Verified or inhibited commands reach the actuator."
  },
  {
   "name": "deliveryStatusToTherapy",
   "source": "deliveryMechanism.statusOut",
   "target": "therapyController.deliveryStatusIn",
   "interface": "InternalDataInterface",
   "description": "Reservoir level and delivered volumes for display and warnings."
  },
  {
   "name": "deliveryStatusToSafety",
   "source": "deliveryMechanism.statusToSafetyOut",
   "target": "safetyMonitor.sensorIn",
   "interface": "InternalDataInterface",
   "description": "Delivery feedback and occlusion sensing for the independent monitor."
  },
  {
   "name": "powerToTherapy",
   "source": "powerSupply.statusOut",
   "target": "therapyController.powerStatusIn",
   "interface": "InternalDataInterface",
   "description": "Battery status and remaining runtime."
  },
  {
   "name": "therapyToUiDisplay",
   "source": "therapyController.displayOut",
   "target": "userInterface.displayIn",
   "interface": "InternalDataInterface",
   "description": "Display data and depletion warnings."
  },
  {
   "name": "safetyToUiAlarm",
   "source": "safetyMonitor.alarmOut",
   "target": "userInterface.alarmIn",
   "interface": "InternalDataInterface",
   "description": "Occlusion and fault alarms."
  }
 ],
 "allocations": [
  {
   "requirement_id": "IP-01",
   "components": [
    "therapyController"
   ],
   "rationale": "The therapy controller stores the 24-hour basal profile and schedules basal delivery commands."
  },
  {
   "requirement_id": "IP-02",
   "components": [
    "userInterface",
    "therapyController"
   ],
   "rationale": "The UI accepts the bolus request and the therapy controller enforces the 0.05 to 25 unit range."
  },
  {
   "requirement_id": "IP-03",
   "components": [
    "communicationModule",
    "therapyController"
   ],
   "rationale": "The communication module receives the CGM link every 5 minutes and the therapy controller consumes the readings."
  },
  {
   "requirement_id": "IP-04",
   "components": [
    "therapyController"
   ],
   "rationale": "The therapy controller compares glucose to 70 mg/dL and suspends basal commands."
  },
  {
   "requirement_id": "IP-05",
   "components": [
    "userInterface",
    "therapyController"
   ],
   "rationale": "The therapy controller supplies the display data and the UI shows it."
  },
  {
   "requirement_id": "IP-06",
   "components": [
    "safetyMonitor",
    "deliveryMechanism"
   ],
   "rationale": "The delivery mechanism senses the occlusion and the safety monitor detects it and alarms within the missed-insulin limit."
  },
  {
   "requirement_id": "IP-07",
   "components": [
    "safetyMonitor"
   ],
   "rationale": "An independent monitor gates and cross-checks delivery to limit the effect of a single fault to 0.5 units."
  },
  {
   "requirement_id": "IP-08",
   "components": [
    "deliveryMechanism"
   ],
   "rationale": "Metering accuracy is a property of the delivery hardware."
  },
  {
   "requirement_id": "IP-09",
   "components": [
    "therapyController"
   ],
   "rationale": "The therapy controller predicts battery and reservoir depletion from the status inputs and issues the warning 4 hours ahead."
  },
  {
   "requirement_id": "IP-10",
   "components": [
    "communicationModule"
   ],
   "rationale": "Pairing and authentication are enforced at the wireless interface before commands are forwarded."
  },
  {
   "requirement_id": "IP-11",
   "components": [
    "therapyController",
    "safetyMonitor",
    "deliveryMechanism",
    "powerSupply",
    "userInterface",
    "communicationModule"
   ],
   "rationale": "The development process requirement applies to the software of every internal component."
  }
 ],
 "verifications": [
  {
   "name": "verifyBasalProfile",
   "requirement_ids": [
    "IP-01"
   ],
   "method": "test",
   "description": "Program a 24-hour profile and check the commanded basal rate in every hour segment."
  },
  {
   "name": "verifyBolusRange",
   "requirement_ids": [
    "IP-02"
   ],
   "method": "test",
   "description": "Request boluses at 0.05 and 25 units (accepted) and just outside the range (rejected)."
  },
  {
   "name": "verifyCgmReception",
   "requirement_ids": [
    "IP-03"
   ],
   "method": "test",
   "description": "Feed a simulated CGM and check that the pump receives a reading every 5 minutes."
  },
  {
   "name": "verifyLowGlucoseSuspend",
   "requirement_ids": [
    "IP-04"
   ],
   "method": "test",
   "description": "Inject glucose values around 70 mg/dL and check that basal delivery is suspended below 70."
  },
  {
   "name": "verifyDisplayContent",
   "requirement_ids": [
    "IP-05"
   ],
   "method": "demonstration",
   "description": "Show that the display presents remaining insulin, battery status and last bolus."
  },
  {
   "name": "verifyOcclusionDetection",
   "requirement_ids": [
    "IP-06"
   ],
   "method": "test",
   "description": "Create an occlusion on a test bench and measure the missed insulin when the alarm is raised (at most 1 unit)."
  },
  {
   "name": "verifySingleFaultSafety",
   "requirement_ids": [
    "IP-07"
   ],
   "method": "analysis",
   "description": "FMEA/FTA and fault injection to show that no single fault leads to more than 0.5 units of excess delivery."
  },
  {
   "name": "verifyBolusAccuracy",
   "requirement_ids": [
    "IP-08"
   ],
   "method": "test",
   "description": "Gravimetric measurement of delivered volume for boluses of 1 unit or more, with a result within ±5 %."
  },
  {
   "name": "verifyDepletionWarning",
   "requirement_ids": [
    "IP-09"
   ],
   "method": "test",
   "description": "Drain the battery and reservoir at the maximum consumption rate and check the warning at least 4 hours before depletion."
  },
  {
   "name": "verifyPairingSecurity",
   "requirement_ids": [
    "IP-10"
   ],
   "method": "test",
   "description": "Send commands from paired and unpaired devices and check that only paired devices are accepted."
  },
  {
   "name": "verifyIec62304Compliance",
   "requirement_ids": [
    "IP-11"
   ],
   "method": "inspection",
   "description": "Audit the lifecycle documents and records against the IEC 62304 class C process."
  }
 ],
 "assumptions": [
  "The SafetyMonitor is independent of the TherapyController (separate processing channel or diverse implementation). This is an architectural choice to meet the single-fault requirement IP-07, which the requirements do not state.",
  "All delivery commands pass through the SafetyMonitor, which can inhibit delivery. The requirements do not state this gating topology.",
  "The occlusion is detected by the SafetyMonitor from DeliveryMechanism pressure or flow feedback. The sensing technique is not specified.",
  "Remaining insulin is derived from the DeliveryMechanism reservoir sensing. A separate Reservoir component is not needed.",
  "The 'last bolus' is stored by the TherapyController for display. No separate data-logging component is introduced.",
  "Depletion warnings for battery and reservoir are computed by the TherapyController from predicted runtime or volume at the current consumption rate, and presented by the UserInterface.",
  "Pairing is established by an unspecified user-initiated procedure and enforced in the CommunicationModule. The authentication mechanism is not specified.",
  "The CGM is connected wirelessly via the CommunicationModule. The CGM is treated as a paired device, but the CGM readings use a separate link port.",
  "Power distribution from the PowerSupply to the other components is not modelled as a logical connection. Only battery status is exchanged.",
  "The basal profile is programmed through the UserInterface or a paired device. The mechanism is not specified.",
  "Basal delivery resumes automatically when the glucose is no longer below 70 mg/dL. Resumption behaviour is not specified.",
  "IEC 62304 class C is allocated to all internal components, since all of them contain software.",
  "The ±5 % accuracy of IP-08 is allocated to the DeliveryMechanism hardware, while the SafetyMonitor only supervises gross deviations."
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

