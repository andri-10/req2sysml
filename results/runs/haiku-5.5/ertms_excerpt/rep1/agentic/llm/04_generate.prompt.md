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
  "normalized_text": "The ETCS on-board shall be capable of sending train integrity information, detected by a system outside ETCS, to the trackside.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.5.4",
  "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
  "normalized_text": "The driver shall be able to manually confirm the train integrity to the RBC, and this confirmation shall only be possible while the train is stationary.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.9.1",
  "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
  "normalized_text": "The ETCS on-board shall be capable of sending train data to the trackside after driver confirmation or when entering an RBC area.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.1",
  "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
  "normalized_text": "The system shall support revoking an already issued Movement Authority for a train, in a co-operative way between the RBC and the train.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.2",
  "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
  "normalized_text": "The co-operative revocation of the Movement Authority shall be possible to a new target location proposed by the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.3",
  "original_text": "The new target location shall be checked for acceptance by the on board.",
  "normalized_text": "The ETCS on-board shall check the proposed new target location for acceptance.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.4",
  "original_text": "If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.",
  "normalized_text": "If the train cannot stop at the proposed new target location, the train shall reject the revocation request and keep the old target location.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.1",
  "original_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
  "normalized_text": "The train shall be able to automatically transition from one RBC area to another without driver intervention.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.2",
  "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
  "normalized_text": "If the train is equipped with two operational radios, a transition from one RBC to another shall incur no performance penalty in train spacing or train speed.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "4.9.12.3",
  "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
  "normalized_text": "If the train is equipped with only one operational radio, a transition from one RBC to another shall still be possible, although it may result in a performance penalty.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.1",
  "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "normalized_text": "If trainborne equipment failures compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "5.2.1.2a",
  "original_text": "The occurrence of a failure shall be displayed on the DMI.",
  "normalized_text": "The ETCS trainborne equipment shall display the occurrence of a failure on the DMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.2c",
  "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
  "normalized_text": "In ETCS with RBC, the restriction on performance shall, if possible, be transmitted to the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "EtcsOnboard",
 "description": "EtcsOnboard is the ETCS trainborne equipment that supervises train movement in cooperation with Radio Block Centres (RBCs). It reports train integrity and train data to the trackside, co-operatively revokes Movement Authorities with proposed new target locations, transitions automatically between RBC areas (with or without dual radios), and handles trainborne equipment failures by commanding the brake, displaying the failure to the driver, and reporting performance restrictions to the RBC. Train integrity detection, driver input, the RBC, and the brake system are outside the system boundary.",
 "boundary": [
  "Inside: TrainIntegrityManager, TrainDataReporter, MovementAuthorityManager, RbcTransitionManager, RadioManager, FailureSupervisor, DriverInterface",
  "Outside: ExternalTrainIntegritySystem (detects train integrity), Driver (provides confirmation and commands), Rbc (trackside Radio Block Centre), BrakeSystem (executes braking)"
 ],
 "components": [
  {
   "name": "TrainIntegrityManager",
   "usage_name": "trainIntegrityManager",
   "description": "Receives train integrity status detected by an external system, accepts driver manual confirmation only while the train is stationary, and forwards the confirmed integrity to the RBC.",
   "ports": [
    {
     "name": "integrityIn",
     "port_type": "TrainIntegrityPort",
     "direction": "in",
     "items": [
      "IntegrityStatus"
     ]
    },
    {
     "name": "driverConfirm",
     "port_type": "DriverInputPort",
     "direction": "in",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "integrityStatusOut",
     "port_type": "TrainIntegrityPort",
     "direction": "out",
     "items": [
      "IntegrityStatus"
     ]
    },
    {
     "name": "trackside",
     "port_type": "TracksideLinkPort",
     "direction": "out",
     "items": [
      "TracksideMessage"
     ]
    }
   ],
   "attributes": [
    {
     "name": "trainSpeed",
     "type": "Real",
     "unit": "km/h",
     "source_requirement": "4.9.5.4"
    },
    {
     "name": "integrityConfirmed",
     "type": "Boolean",
     "source_requirement": "4.9.5.4"
    }
   ],
   "external": false
  },
  {
   "name": "TrainDataReporter",
   "usage_name": "trainDataReporter",
   "description": "Sends train data to the trackside after driver confirmation or on entry into an RBC area.",
   "ports": [
    {
     "name": "confirmIn",
     "port_type": "TrainIntegrityPort",
     "direction": "in",
     "items": [
      "IntegrityStatus"
     ]
    },
    {
     "name": "rbcAreaIn",
     "port_type": "RbcAreaPort",
     "direction": "in",
     "items": [
      "RbcAreaEvent"
     ]
    },
    {
     "name": "trackside",
     "port_type": "TracksideLinkPort",
     "direction": "out",
     "items": [
      "TracksideMessage",
      "TrainData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "MovementAuthorityManager",
   "usage_name": "movementAuthorityManager",
   "description": "Handles co-operative revocation of a Movement Authority: receives the RBC's proposed new target location, checks whether the train can stop there, and either accepts the revocation or rejects it and keeps the old target.",
   "ports": [
    {
     "name": "trackside",
     "port_type": "TracksideLinkPort",
     "direction": "inout",
     "items": [
      "TracksideMessage"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RbcTransitionManager",
   "usage_name": "rbcTransitionManager",
   "description": "Performs automatic handover from one RBC area to another without driver intervention, using the available radio(s); with a single radio the transition is still performed, possibly with a performance penalty.",
   "ports": [
    {
     "name": "areaOut",
     "port_type": "RbcAreaPort",
     "direction": "out",
     "items": [
      "RbcAreaEvent"
     ]
    },
    {
     "name": "radioLink",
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
   "name": "RadioManager",
   "usage_name": "radioManager",
   "description": "Manages the trainborne radio(s), routes application messages between onboard functions and the RBC, and supports simultaneous connections when two operational radios are fitted.",
   "ports": [
    {
     "name": "onboardBus",
     "port_type": "TracksideLinkPort",
     "direction": "inout",
     "items": [
      "TracksideMessage"
     ]
    },
    {
     "name": "rbcLink",
     "port_type": "TracksideLinkPort",
     "direction": "inout",
     "items": [
      "TracksideMessage"
     ]
    },
    {
     "name": "rbcTransitionCtl",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "RadioMessage"
     ]
    }
   ],
   "attributes": [
    {
     "name": "radioCount",
     "type": "Integer",
     "source_requirement": "4.9.12.2"
    }
   ],
   "external": false
  },
  {
   "name": "FailureSupervisor",
   "usage_name": "failureSupervisor",
   "description": "Detects trainborne equipment failures that compromise train supervision safety, immediately commands the brake, signals the failure to the DMI, and reports the resulting performance restriction to the RBC if possible.",
   "ports": [
    {
     "name": "trackside",
     "port_type": "TracksideLinkPort",
     "direction": "out",
     "items": [
      "TracksideMessage"
     ]
    },
    {
     "name": "brakeCmd",
     "port_type": "BrakeCommandPort",
     "direction": "out",
     "items": [
      "BrakeCommand"
     ]
    },
    {
     "name": "dmiOut",
     "port_type": "DisplayPort",
     "direction": "out",
     "items": [
      "FailureIndication"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DriverInterface",
   "usage_name": "driverInterface",
   "description": "Driver Machine Interface (DMI) that presents failure occurrences to the driver and carries the driver's manual integrity confirmation to the onboard logic.",
   "ports": [
    {
     "name": "driverIn",
     "port_type": "DriverInputPort",
     "direction": "in",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "confirmOut",
     "port_type": "DriverInputPort",
     "direction": "out",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "failureIn",
     "port_type": "DisplayPort",
     "direction": "in",
     "items": [
      "FailureIndication"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ExternalTrainIntegritySystem",
   "usage_name": "externalTrainIntegritySystem",
   "description": "System outside ETCS that detects train integrity.",
   "ports": [
    {
     "name": "integrityOut",
     "port_type": "TrainIntegrityPort",
     "direction": "out",
     "items": [
      "IntegrityStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Train driver who confirms train integrity and issues commands via the DMI.",
   "ports": [
    {
     "name": "driverCmd",
     "port_type": "DriverInputPort",
     "direction": "out",
     "items": [
      "DriverCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Rbc",
   "usage_name": "rbc",
   "description": "Trackside Radio Block Centre that issues Movement Authorities and receives train data and integrity status.",
   "ports": [
    {
     "name": "tracksideLink",
     "port_type": "TracksideLinkPort",
     "direction": "inout",
     "items": [
      "TracksideMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "BrakeSystem",
   "usage_name": "brakeSystem",
   "description": "Train brake system that executes brake commands from ETCS.",
   "ports": [
    {
     "name": "brakeIn",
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
  "TrainIntegrityPort",
  "DriverInputPort",
  "DisplayPort",
  "TracksideLinkPort",
  "RadioLinkPort",
  "RbcAreaPort",
  "BrakeCommandPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "integrityFeed",
   "source": "externalTrainIntegritySystem.integrityOut",
   "target": "trainIntegrityManager.integrityIn",
   "description": "Train integrity status detected outside ETCS is delivered to the onboard integrity function."
  },
  {
   "name": "driverEntry",
   "source": "driver.driverCmd",
   "target": "driverInterface.driverIn",
   "description": "Driver issues the integrity confirmation through the DMI."
  },
  {
   "name": "driverConfirmation",
   "source": "driverInterface.confirmOut",
   "target": "trainIntegrityManager.driverConfirm",
   "description": "Manual integrity confirmation forwarded to the integrity manager for stationary check and processing."
  },
  {
   "name": "integrityToData",
   "source": "trainIntegrityManager.integrityStatusOut",
   "target": "trainDataReporter.confirmIn",
   "description": "Confirmed integrity triggers the train data report."
  },
  {
   "name": "rbcAreaEvent",
   "source": "rbcTransitionManager.areaOut",
   "target": "trainDataReporter.rbcAreaIn",
   "description": "Entry into an RBC area triggers the train data report."
  },
  {
   "name": "integrityUplink",
   "source": "trainIntegrityManager.trackside",
   "target": "radioManager.onboardBus",
   "description": "Integrity status message to the RBC via the radio manager."
  },
  {
   "name": "dataUplink",
   "source": "trainDataReporter.trackside",
   "target": "radioManager.onboardBus",
   "description": "Train data message to the RBC via the radio manager."
  },
  {
   "name": "maUplink",
   "source": "movementAuthorityManager.trackside",
   "target": "radioManager.onboardBus",
   "description": "Movement Authority revocation exchange (proposal, acceptance or rejection) with the RBC via the radio manager."
  },
  {
   "name": "failureUplink",
   "source": "failureSupervisor.trackside",
   "target": "radioManager.onboardBus",
   "description": "Performance restriction report to the RBC, if possible."
  },
  {
   "name": "transitionControl",
   "source": "rbcTransitionManager.radioLink",
   "target": "radioManager.rbcTransitionCtl",
   "description": "Radio control for RBC handover, using one or two radios as available."
  },
  {
   "name": "rbcLink",
   "source": "radioManager.rbcLink",
   "target": "rbc.tracksideLink",
   "description": "Radio link between the train and the RBC."
  },
  {
   "name": "brakeCommand",
   "source": "failureSupervisor.brakeCmd",
   "target": "brakeSystem.brakeIn",
   "description": "Immediate brake command on failure compromising train supervision safety."
  },
  {
   "name": "failureDisplay",
   "source": "failureSupervisor.dmiOut",
   "target": "driverInterface.failureIn",
   "description": "Failure occurrence shown on the DMI."
  }
 ],
 "allocations": [
  {
   "requirement_id": "4.9.5.1",
   "components": [
    "trainIntegrityManager"
   ],
   "rationale": "Integrity status from the external detection system is handled and sent to the trackside by the integrity manager."
  },
  {
   "requirement_id": "4.9.5.4",
   "components": [
    "trainIntegrityManager"
   ],
   "rationale": "Driver confirmation logic, including the stationary-only check, belongs to the integrity manager; the DMI only relays the input."
  },
  {
   "requirement_id": "4.9.9.1",
   "components": [
    "trainDataReporter"
   ],
   "rationale": "Train data reporting is triggered by driver confirmation or RBC area entry, both handled by this component."
  },
  {
   "requirement_id": "4.9.10.1",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "Co-operative Movement Authority revocation is managed by the MA manager."
  },
  {
   "requirement_id": "4.9.10.2",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "Revocation to a new target location proposed by the RBC is handled by the MA manager."
  },
  {
   "requirement_id": "4.9.10.3",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "Acceptance check of the proposed target location is part of the MA manager's revocation logic."
  },
  {
   "requirement_id": "4.9.10.4",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "Rejection of the revocation and retention of the old target is decided by the MA manager."
  },
  {
   "requirement_id": "4.9.12.1",
   "components": [
    "rbcTransitionManager"
   ],
   "rationale": "Automatic RBC-to-RBC transition is performed by the transition manager."
  },
  {
   "requirement_id": "4.9.12.2",
   "components": [
    "radioManager"
   ],
   "rationale": "Dual-radio operation without performance penalty depends on the radio manager's use of two operational radios."
  },
  {
   "requirement_id": "4.9.12.3",
   "components": [
    "rbcTransitionManager"
   ],
   "rationale": "The transition must still be possible with one radio; the transition manager performs it using the single available radio."
  },
  {
   "requirement_id": "5.2.1.1",
   "components": [
    "failureSupervisor"
   ],
   "rationale": "The failure supervisor detects safety-relevant equipment failures and commands the brake immediately."
  },
  {
   "requirement_id": "5.2.1.2a",
   "components": [
    "driverInterface"
   ],
   "rationale": "The DMI displays failure occurrences to the driver."
  },
  {
   "requirement_id": "5.2.1.2c",
   "components": [
    "failureSupervisor"
   ],
   "rationale": "The failure supervisor owns the performance restriction and reports it to the RBC if possible."
  }
 ],
 "verifications": [
  {
   "name": "integrityReportingTest",
   "requirement_ids": [
    "4.9.5.1"
   ],
   "method": "test",
   "description": "Inject integrity status from the external system and verify it is transmitted to the RBC."
  },
  {
   "name": "driverConfirmationStationaryTest",
   "requirement_ids": [
    "4.9.5.4"
   ],
   "method": "test",
   "description": "Verify driver integrity confirmation is accepted only at zero speed and rejected when the train is moving."
  },
  {
   "name": "trainDataTriggerTest",
   "requirement_ids": [
    "4.9.9.1"
   ],
   "method": "test",
   "description": "Verify train data is sent after driver confirmation and on entry into an RBC area."
  },
  {
   "name": "maRevocationCooperativeTest",
   "requirement_ids": [
    "4.9.10.1",
    "4.9.10.2"
   ],
   "method": "test",
   "description": "Verify a Movement Authority can be revoked cooperatively with a new target location proposed by the RBC."
  },
  {
   "name": "maRevocationAcceptanceTest",
   "requirement_ids": [
    "4.9.10.3",
    "4.9.10.4"
   ],
   "method": "test",
   "description": "Verify the proposed target is checked for stoppability, that an unstoppable target is rejected, and that the old target is retained."
  },
  {
   "name": "rbcTransitionTest",
   "requirement_ids": [
    "4.9.12.1",
    "4.9.12.3"
   ],
   "method": "test",
   "description": "Verify automatic RBC transition without driver intervention with one radio, including the performance-penalty case."
  },
  {
   "name": "dualRadioTransitionAnalysis",
   "requirement_ids": [
    "4.9.12.2"
   ],
   "method": "analysis",
   "description": "Analyse timing and speed/spacing profiles for RBC transition with two operational radios to show no performance penalty."
  },
  {
   "name": "failureBrakeTest",
   "requirement_ids": [
    "5.2.1.1"
   ],
   "method": "test",
   "description": "Inject a safety-relevant equipment failure and verify the brake is commanded immediately and the train stops."
  },
  {
   "name": "failureDisplayInspection",
   "requirement_ids": [
    "5.2.1.2a"
   ],
   "method": "inspection",
   "description": "Inspect the DMI to confirm a failure occurrence is displayed."
  },
  {
   "name": "restrictionReportingTest",
   "requirement_ids": [
    "5.2.1.2c"
   ],
   "method": "test",
   "description": "Verify the performance restriction is transmitted to the RBC when possible."
  }
 ],
 "assumptions": [
  "The integrity detection system, driver, RBC and brake system are external actors; their internal behaviour is not part of the architecture.",
  "Movement Authority revocation acceptance (4.9.10.3) uses train speed, position and braking data that are assumed to be available from other ETCS onboard functions not modelled here.",
  "The stationary check in 4.9.5.4 uses a speed value supplied to TrainIntegrityManager; the source of that speed is not specified.",
  "Train integrity is confirmed by the driver through the DMI; the DMI relays input but does not own the confirmation logic.",
  "Failure detection of trainborne equipment is internal to FailureSupervisor; no separate diagnostic component is assumed.",
  "All trackside-bound messages share a single onboard bus provided by RadioManager, which is a modelling simplification.",
  "The radio count is a configuration attribute of RadioManager; single-radio operation is a degraded mode of the same components.",
  "Performance restriction reporting (5.2.1.2c) is 'if possible', so it is modelled as best-effort uplink without a separate acknowledgement path.",
  "Only the messages named in the requirements are modelled; detailed message content and encoding are not specified."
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

