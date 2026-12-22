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
  "id": "4.9.5.1",
  "original_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS",
  "normalized_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.5.4",
  "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
  "normalized_text": "The ETCS shall allow the driver to confirm the train integrity to the RBC manually, and the confirmation shall require the train to be stationary.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.9.1",
  "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
  "normalized_text": "The ETCS on-board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.1",
  "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
  "normalized_text": "The ETCS shall allow a Movement Authority that has already been issued to a train to be revoked in a co-operative way between the RBC and the train.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.2",
  "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
  "normalized_text": "The ETCS shall allow the co-operative revocation of the Movement Authority to a new target location proposed by the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.3",
  "original_text": "The new target location shall be checked for acceptance by the on board.",
  "normalized_text": "The on-board shall check the new target location for acceptance.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.4",
  "original_text": "If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.",
  "normalized_text": "If a train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.1",
  "original_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
  "normalized_text": "The train shall be able to pass automatically from one RBC area to another without driver intervention.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.2",
  "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
  "normalized_text": "If the train is equipped with two operational radios, a transition from one RBC to another shall cause no performance penalty in train spacing and train speed.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "4.9.12.3",
  "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
  "normalized_text": "If the train is equipped with only one operational radio, the train shall still be able to pass from one RBC to another, possibly with a performance penalty.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "5.2.1.1",
  "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "normalized_text": "If failures of the trainborne equipment compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.2a",
  "original_text": "The occurrence of a failure shall be displayed on the DMI.",
  "normalized_text": "The ETCS shall display the occurrence of a failure on the DMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.2c",
  "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
  "normalized_text": "In ETCS with RBC, the ETCS trainborne equipment shall, if possible, transmit the restriction on performance to the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "EtcsOnboardTrackside",
 "description": "Logical architecture of the ETCS on-board subsystem and its interaction with the RBC (trackside). The on-board comprises an on-board supervisor (European Vital Computer function) that supervises the train, commands the brake and handles failures; a train integrity handler that accepts integrity information from an external system or driver confirmation; a train data handler that sends train data; a movement authority revocation handler that evaluates RBC-proposed target locations; an RBC transition manager that performs automatic RBC-to-RBC handover; a radio communication unit supporting one or two operational radios; and a DMI for driver interaction. The RBC, external train integrity monitoring system, driver and train brake are external.",
 "boundary": [
  "Inside: ETCS on-board equipment (OnboardSupervisor, TrainIntegrityHandler, TrainDataHandler, MaRevocationHandler, RbcTransitionManager, RadioCommunicationUnit, Dmi)",
  "Outside: Driver, Radio Block Centre (RBC) trackside, external train integrity monitoring system, train brake system, train odometry/speed source (ETCS-external or abstracted)"
 ],
 "components": [
  {
   "name": "OnboardSupervisor",
   "usage_name": "onboardSupervisor",
   "description": "Core on-board supervision function. Supervises train safety, detects failures of trainborne equipment that compromise supervision, commands the brake to stop the train, requests failure display, and reports performance restrictions to the RBC. Provides train standstill status.",
   "ports": [
    {
     "name": "brakeCmdPort",
     "port_type": "BrakeCommandPort",
     "direction": "out",
     "items": [
      "BrakeCommand"
     ]
    },
    {
     "name": "displayPort",
     "port_type": "DisplayPort",
     "direction": "out",
     "items": [
      "FailureIndication"
     ]
    },
    {
     "name": "statusPort",
     "port_type": "TrainStatusPort",
     "direction": "out",
     "items": [
      "TrainStatus"
     ]
    },
    {
     "name": "restrictionPort",
     "port_type": "RestrictionReportPort",
     "direction": "out",
     "items": [
      "PerformanceRestriction"
     ]
    },
    {
     "name": "targetCheckPort",
     "port_type": "TargetCheckPort",
     "direction": "in",
     "items": [
      "TargetCheckRequest",
      "TargetCheckResult"
     ]
    },
    {
     "name": "speedPort",
     "port_type": "TrainMotionPort",
     "direction": "in",
     "items": [
      "TrainMotionData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "safetyCompromised",
     "type": "Boolean",
     "source_requirement": "5.2.1.1"
    },
    {
     "name": "standstill",
     "type": "Boolean",
     "source_requirement": "4.9.5.4"
    }
   ],
   "external": false
  },
  {
   "name": "TrainIntegrityHandler",
   "usage_name": "trainIntegrityHandler",
   "description": "Collects train integrity information from an external integrity monitoring system or from manual driver confirmation (only accepted at standstill) and forwards it to the RBC.",
   "ports": [
    {
     "name": "externalIntegrityPort",
     "port_type": "IntegrityInputPort",
     "direction": "in",
     "items": [
      "ExternalIntegrityInfo"
     ]
    },
    {
     "name": "driverConfirmPort",
     "port_type": "DriverConfirmationPort",
     "direction": "in",
     "items": [
      "IntegrityConfirmation"
     ]
    },
    {
     "name": "statusPort",
     "port_type": "TrainStatusPort",
     "direction": "in",
     "items": [
      "TrainStatus"
     ]
    },
    {
     "name": "integrityOutPort",
     "port_type": "TrackMessagePort",
     "direction": "out",
     "items": [
      "TrainIntegrityReport"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TrainDataHandler",
   "usage_name": "trainDataHandler",
   "description": "Sends train data to the trackside after driver confirmation or on entering an RBC area.",
   "ports": [
    {
     "name": "driverConfirmPort",
     "port_type": "DriverConfirmationPort",
     "direction": "in",
     "items": [
      "TrainDataConfirmation"
     ]
    },
    {
     "name": "areaEntryPort",
     "port_type": "AreaEntryPort",
     "direction": "in",
     "items": [
      "RbcAreaEntryEvent"
     ]
    },
    {
     "name": "trainDataOutPort",
     "port_type": "TrackMessagePort",
     "direction": "out",
     "items": [
      "TrainData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "MaRevocationHandler",
   "usage_name": "maRevocationHandler",
   "description": "Handles co-operative Movement Authority revocation: receives a new target location proposed by the RBC, checks acceptability (ability to stop), accepts it or rejects and retains the old target location.",
   "ports": [
    {
     "name": "revocationInPort",
     "port_type": "TrackMessagePort",
     "direction": "in",
     "items": [
      "MaRevocationProposal"
     ]
    },
    {
     "name": "revocationOutPort",
     "port_type": "TrackMessagePort",
     "direction": "out",
     "items": [
      "MaRevocationResponse"
     ]
    },
    {
     "name": "targetCheckPort",
     "port_type": "TargetCheckPort",
     "direction": "out",
     "items": [
      "TargetCheckRequest",
      "TargetCheckResult"
     ]
    }
   ],
   "attributes": [
    {
     "name": "currentTargetLocation",
     "type": "Real",
     "unit": "m",
     "source_requirement": "4.9.10.4"
    }
   ],
   "external": false
  },
  {
   "name": "RbcTransitionManager",
   "usage_name": "rbcTransitionManager",
   "description": "Performs automatic handover between RBC areas without driver intervention, using one or two radios; with two radios there is no performance penalty, with one radio handover may incur a penalty.",
   "ports": [
    {
     "name": "handoverPort",
     "port_type": "TrackMessagePort",
     "direction": "inout",
     "items": [
      "HandoverMessage"
     ]
    },
    {
     "name": "areaEntryPort",
     "port_type": "AreaEntryPort",
     "direction": "out",
     "items": [
      "RbcAreaEntryEvent"
     ]
    },
    {
     "name": "radioControlPort",
     "port_type": "RadioControlPort",
     "direction": "out",
     "items": [
      "RadioSessionCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "operationalRadioCount",
     "type": "Integer",
     "source_requirement": "4.9.12.2"
    }
   ],
   "external": false
  },
  {
   "name": "RadioCommunicationUnit",
   "usage_name": "radioCommunicationUnit",
   "description": "Provides the radio link(s) to the RBC; one or two operational radios. Multiplexes outgoing on-board messages and distributes incoming RBC messages.",
   "ports": [
    {
     "name": "integrityIn",
     "port_type": "TrackMessagePort",
     "direction": "in",
     "items": [
      "TrainIntegrityReport"
     ]
    },
    {
     "name": "trainDataIn",
     "port_type": "TrackMessagePort",
     "direction": "in",
     "items": [
      "TrainData"
     ]
    },
    {
     "name": "restrictionIn",
     "port_type": "RestrictionReportPort",
     "direction": "in",
     "items": [
      "PerformanceRestriction"
     ]
    },
    {
     "name": "revocationToOnboard",
     "port_type": "TrackMessagePort",
     "direction": "out",
     "items": [
      "MaRevocationProposal"
     ]
    },
    {
     "name": "revocationFromOnboard",
     "port_type": "TrackMessagePort",
     "direction": "in",
     "items": [
      "MaRevocationResponse"
     ]
    },
    {
     "name": "handoverPort",
     "port_type": "TrackMessagePort",
     "direction": "inout",
     "items": [
      "HandoverMessage"
     ]
    },
    {
     "name": "radioControlPort",
     "port_type": "RadioControlPort",
     "direction": "in",
     "items": [
      "RadioSessionCommand"
     ]
    },
    {
     "name": "rbcLink",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "RadioMessage"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Dmi",
   "usage_name": "dmi",
   "description": "Driver-Machine Interface: displays failure occurrence and accepts driver confirmations (train integrity, train data).",
   "ports": [
    {
     "name": "displayPort",
     "port_type": "DisplayPort",
     "direction": "in",
     "items": [
      "FailureIndication"
     ]
    },
    {
     "name": "integrityConfirmOut",
     "port_type": "DriverConfirmationPort",
     "direction": "out",
     "items": [
      "IntegrityConfirmation"
     ]
    },
    {
     "name": "trainDataConfirmOut",
     "port_type": "DriverConfirmationPort",
     "direction": "out",
     "items": [
      "TrainDataConfirmation"
     ]
    },
    {
     "name": "driverPort",
     "port_type": "DriverInterfacePort",
     "direction": "inout",
     "items": [
      "DriverInput",
      "DriverDisplay"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Train driver (external actor).",
   "ports": [
    {
     "name": "driverPort",
     "port_type": "DriverInterfacePort",
     "direction": "inout",
     "items": [
      "DriverInput",
      "DriverDisplay"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Rbc",
   "usage_name": "rbc",
   "description": "Trackside Radio Block Centre (external).",
   "ports": [
    {
     "name": "rbcLink",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "RadioMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ExternalIntegritySystem",
   "usage_name": "externalIntegritySystem",
   "description": "System outside ETCS that detects train integrity (external).",
   "ports": [
    {
     "name": "integrityOut",
     "port_type": "IntegrityInputPort",
     "direction": "out",
     "items": [
      "ExternalIntegrityInfo"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "TrainBrake",
   "usage_name": "trainBrake",
   "description": "Train brake system commanded by ETCS (external).",
   "ports": [
    {
     "name": "brakeCmdPort",
     "port_type": "BrakeCommandPort",
     "direction": "in",
     "items": [
      "BrakeCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "BrakeCommandPort",
  "DisplayPort",
  "TrainStatusPort",
  "RestrictionReportPort",
  "TargetCheckPort",
  "TrainMotionPort",
  "IntegrityInputPort",
  "DriverConfirmationPort",
  "TrackMessagePort",
  "AreaEntryPort",
  "RadioControlPort",
  "RadioLinkPort",
  "DriverInterfacePort"
 ],
 "interfaces": [
  "BrakeCommandInterface",
  "DisplayInterface",
  "TrainStatusInterface",
  "RestrictionReportInterface",
  "TargetCheckInterface",
  "IntegrityInputInterface",
  "DriverConfirmationInterface",
  "TrackMessageInterface",
  "AreaEntryInterface",
  "RadioControlInterface",
  "RadioLinkInterface",
  "DriverInterface"
 ],
 "connections": [
  {
   "name": "supervisorToBrake",
   "source": "onboardSupervisor.brakeCmdPort",
   "target": "trainBrake.brakeCmdPort",
   "interface": "BrakeCommandInterface",
   "description": "Emergency/service brake command on safety-compromising failure."
  },
  {
   "name": "supervisorToDmi",
   "source": "onboardSupervisor.displayPort",
   "target": "dmi.displayPort",
   "interface": "DisplayInterface",
   "description": "Failure indication to DMI."
  },
  {
   "name": "supervisorStatusToIntegrity",
   "source": "onboardSupervisor.statusPort",
   "target": "trainIntegrityHandler.statusPort",
   "interface": "TrainStatusInterface",
   "description": "Standstill status for manual integrity confirmation."
  },
  {
   "name": "supervisorRestrictionToRadio",
   "source": "onboardSupervisor.restrictionPort",
   "target": "radioCommunicationUnit.restrictionIn",
   "interface": "RestrictionReportInterface",
   "description": "Performance restriction report to RBC."
  },
  {
   "name": "revocationTargetCheck",
   "source": "maRevocationHandler.targetCheckPort",
   "target": "onboardSupervisor.targetCheckPort",
   "interface": "TargetCheckInterface",
   "description": "Check whether the train can stop at the proposed target."
  },
  {
   "name": "externalIntegrityToHandler",
   "source": "externalIntegritySystem.integrityOut",
   "target": "trainIntegrityHandler.externalIntegrityPort",
   "interface": "IntegrityInputInterface",
   "description": "Externally detected train integrity information."
  },
  {
   "name": "dmiIntegrityConfirm",
   "source": "dmi.integrityConfirmOut",
   "target": "trainIntegrityHandler.driverConfirmPort",
   "interface": "DriverConfirmationInterface",
   "description": "Driver integrity confirmation."
  },
  {
   "name": "dmiTrainDataConfirm",
   "source": "dmi.trainDataConfirmOut",
   "target": "trainDataHandler.driverConfirmPort",
   "interface": "DriverConfirmationInterface",
   "description": "Driver train data confirmation."
  },
  {
   "name": "driverToDmi",
   "source": "driver.driverPort",
   "target": "dmi.driverPort",
   "interface": "DriverInterface",
   "description": "Driver interaction."
  },
  {
   "name": "integrityToRadio",
   "source": "trainIntegrityHandler.integrityOutPort",
   "target": "radioCommunicationUnit.integrityIn",
   "interface": "TrackMessageInterface",
   "description": "Integrity report to RBC."
  },
  {
   "name": "trainDataToRadio",
   "source": "trainDataHandler.trainDataOutPort",
   "target": "radioCommunicationUnit.trainDataIn",
   "interface": "TrackMessageInterface",
   "description": "Train data to RBC."
  },
  {
   "name": "radioToRevocation",
   "source": "radioCommunicationUnit.revocationToOnboard",
   "target": "maRevocationHandler.revocationInPort",
   "interface": "TrackMessageInterface",
   "description": "RBC proposal of new target location."
  },
  {
   "name": "revocationToRadio",
   "source": "maRevocationHandler.revocationOutPort",
   "target": "radioCommunicationUnit.revocationFromOnboard",
   "interface": "TrackMessageInterface",
   "description": "Accept/reject response."
  },
  {
   "name": "handoverToRadio",
   "source": "rbcTransitionManager.handoverPort",
   "target": "radioCommunicationUnit.handoverPort",
   "interface": "TrackMessageInterface",
   "description": "RBC handover messages."
  },
  {
   "name": "radioControl",
   "source": "rbcTransitionManager.radioControlPort",
   "target": "radioCommunicationUnit.radioControlPort",
   "interface": "RadioControlInterface",
   "description": "Session establishment/termination across radios."
  },
  {
   "name": "areaEntryToTrainData",
   "source": "rbcTransitionManager.areaEntryPort",
   "target": "trainDataHandler.areaEntryPort",
   "interface": "AreaEntryInterface",
   "description": "RBC area entry triggers train data sending."
  },
  {
   "name": "radioToRbc",
   "source": "radioCommunicationUnit.rbcLink",
   "target": "rbc.rbcLink",
   "interface": "RadioLinkInterface",
   "description": "Radio link to trackside."
  }
 ],
 "allocations": [
  {
   "requirement_id": "4.9.5.1",
   "components": [
    "trainIntegrityHandler"
   ],
   "rationale": "Receives externally detected integrity and forwards it to trackside."
  },
  {
   "requirement_id": "4.9.5.4",
   "components": [
    "trainIntegrityHandler"
   ],
   "rationale": "Accepts manual driver confirmation only when standstill is indicated."
  },
  {
   "requirement_id": "4.9.9.1",
   "components": [
    "trainDataHandler"
   ],
   "rationale": "Triggers train data sending on driver confirmation or RBC area entry."
  },
  {
   "requirement_id": "4.9.10.1",
   "components": [
    "maRevocationHandler"
   ],
   "rationale": "Implements co-operative MA revocation on board."
  },
  {
   "requirement_id": "4.9.10.2",
   "components": [
    "maRevocationHandler"
   ],
   "rationale": "Processes RBC-proposed new target location."
  },
  {
   "requirement_id": "4.9.10.3",
   "components": [
    "maRevocationHandler"
   ],
   "rationale": "Checks the proposed target for acceptance (using supervisor stopping capability)."
  },
  {
   "requirement_id": "4.9.10.4",
   "components": [
    "maRevocationHandler"
   ],
   "rationale": "Rejects and keeps the old target if the train cannot stop."
  },
  {
   "requirement_id": "4.9.12.1",
   "components": [
    "rbcTransitionManager"
   ],
   "rationale": "Automatic handover without driver intervention."
  },
  {
   "requirement_id": "4.9.12.2",
   "components": [
    "rbcTransitionManager",
    "radioCommunicationUnit"
   ],
   "rationale": "Two radios enable seamless handover without penalty."
  },
  {
   "requirement_id": "4.9.12.3",
   "components": [
    "rbcTransitionManager"
   ],
   "rationale": "Single radio handover with possible penalty."
  },
  {
   "requirement_id": "5.2.1.1",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "Failure detection and brake command."
  },
  {
   "requirement_id": "5.2.1.2a",
   "components": [
    "dmi"
   ],
   "rationale": "DMI displays failure occurrence indicated by supervisor."
  },
  {
   "requirement_id": "5.2.1.2c",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "Supervisor produces the performance restriction report; radio unit only transports it."
  }
 ],
 "verifications": [
  {
   "name": "externalIntegrityForwardingTest",
   "requirement_ids": [
    "4.9.5.1"
   ],
   "method": "test",
   "description": "Inject external integrity info and verify the report reaches the RBC."
  },
  {
   "name": "manualIntegrityConfirmationTest",
   "requirement_ids": [
    "4.9.5.4"
   ],
   "method": "test",
   "description": "Driver confirmation is accepted at standstill and refused when moving."
  },
  {
   "name": "trainDataTriggerTest",
   "requirement_ids": [
    "4.9.9.1"
   ],
   "method": "test",
   "description": "Train data sent after driver confirmation and on RBC area entry."
  },
  {
   "name": "maRevocationTest",
   "requirement_ids": [
    "4.9.10.1",
    "4.9.10.2",
    "4.9.10.3",
    "4.9.10.4"
   ],
   "method": "test",
   "description": "RBC proposes new targets: reachable one accepted; unreachable one rejected with old target retained."
  },
  {
   "name": "automaticHandoverTest",
   "requirement_ids": [
    "4.9.12.1"
   ],
   "method": "demonstration",
   "description": "Run across an RBC boundary and observe no driver action."
  },
  {
   "name": "twoRadioHandoverPerformanceTest",
   "requirement_ids": [
    "4.9.12.2"
   ],
   "method": "test",
   "description": "Measure spacing and speed impact with two radios."
  },
  {
   "name": "singleRadioHandoverTest",
   "requirement_ids": [
    "4.9.12.3"
   ],
   "method": "test",
   "description": "Handover with a single radio completes, penalty measured."
  },
  {
   "name": "failureBrakeTest",
   "requirement_ids": [
    "5.2.1.1"
   ],
   "method": "test",
   "description": "Inject safety-compromising failures and verify brake command and stop."
  },
  {
   "name": "failureDisplayTest",
   "requirement_ids": [
    "5.2.1.2a"
   ],
   "method": "test",
   "description": "Inject failure and verify DMI indication."
  },
  {
   "name": "restrictionReportTest",
   "requirement_ids": [
    "5.2.1.2c"
   ],
   "method": "test",
   "description": "Inject performance-limiting failure and verify the restriction is sent to the RBC when radio is available."
  }
 ],
 "assumptions": [
  "The ETCS on-board is the system of interest; the RBC is modelled as an external trackside system.",
  "Train data and integrity confirmations are separate driver inputs via the DMI.",
  "Standstill status is derived by the OnboardSupervisor from odometry/speed data (speedPort), whose source is outside the modelled boundary.",
  "The OnboardSupervisor owns stopping-distance/braking-curve computation and answers target acceptability checks from MaRevocationHandler.",
  "Radio unit handles transport only; it contains no application logic, and RBC handover logic resides in RbcTransitionManager.",
  "The number of operational radios (one or two) is a configuration parameter of the train.",
  "Performance restriction is transmitted 'if possible', i.e. only when a radio session is available.",
  "Requirement 4.9.12.2 is allocated jointly to RbcTransitionManager and RadioCommunicationUnit because performance without penalty depends on the second radio.",
  "The Driver component is external; the DMI is part of the ETCS boundary.",
  "The speedPort on OnboardSupervisor has no connected source in this model; the odometry source is left abstract."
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

