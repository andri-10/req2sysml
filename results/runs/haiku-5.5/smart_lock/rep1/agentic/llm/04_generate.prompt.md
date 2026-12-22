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
  "id": "LK-1",
  "original_text": "LK-1: The lock shall open when an authorised NFC badge is presented.",
  "normalized_text": "The lock shall open when an authorised NFC badge is presented.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-2",
  "original_text": "LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
  "normalized_text": "The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-3",
  "original_text": "LK-3: The lock shall relock automatically 5 seconds after opening.",
  "normalized_text": "The lock shall relock automatically 5 seconds after opening.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "relock delay after opening",
    "operator": "=",
    "value": "5",
    "unit": "s",
    "source_quote": "relock automatically 5 seconds after opening",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-4",
  "original_text": "LK-4: The lock shall record every access attempt and upload it via the gateway.",
  "normalized_text": "The lock shall record every access attempt and upload the record via the gateway.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-5",
  "original_text": "LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.",
  "normalized_text": "The lock shall apply updated access rights within 1 minute of a change in the cloud service.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "time to apply updated access rights after a cloud service change",
    "operator": "<=",
    "value": "1",
    "unit": "minute",
    "source_quote": "within 1 minute of a change in the cloud service",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-6",
  "original_text": "LK-6: The battery shall last for at least 40,000 openings.",
  "normalized_text": "The battery shall support at least 40,000 openings.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "LK-7",
  "original_text": "LK-7: The door shall always be openable from the inside without a credential.",
  "normalized_text": "The lock shall keep the door openable from the inside without a credential at all times.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "LK-8",
  "original_text": "LK-8: Credentials shall be protected against cloning and replay attacks.",
  "normalized_text": "The lock shall protect credentials against cloning and replay attacks.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "SmartDoorLock",
 "description": "A battery-powered electronic door lock that grants access by two credential paths, an NFC badge read locally and a BLE unlock command from an authorised smartphone. A credential verifier checks each request against a locally cached set of access rights, which the gateway keeps current from the cloud service. A lock controller drives the actuator and runs the 5-second auto-relock. Every access attempt is recorded and uploaded through the gateway. A mechanical inside release keeps the door openable without any credential. The cloud service, gateway, badges and smartphones are outside the boundary.",
 "boundary": [
  "Inside: NFC reader, BLE interface, credential verifier, access rights store, lock controller, lock actuator with inside release, access logger, gateway link, battery pack",
  "Outside: NFC badge holder and badge, authorised smartphone, cloud access-rights service, gateway infrastructure, the door leaf and frame"
 ],
 "components": [
  {
   "name": "SmartDoorLock",
   "usage_name": "smartDoorLock",
   "description": "Top-level system of interest comprising all internal lock components.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "NfcReader",
   "usage_name": "nfcReader",
   "description": "Reads an NFC badge and forwards the presented credential to the credential verifier.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "radioIn",
     "port_type": "NfcRadioPort",
     "direction": "in",
     "items": [
      "Credential"
     ]
    },
    {
     "name": "credentialOut",
     "port_type": "CredentialPort",
     "direction": "out",
     "items": [
      "Credential"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BleInterface",
   "usage_name": "bleInterface",
   "description": "Receives BLE unlock commands from smartphones and forwards them to the credential verifier.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "radioIn",
     "port_type": "BleRadioPort",
     "direction": "in",
     "items": [
      "UnlockCommand"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "UnlockCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CredentialVerifier",
   "usage_name": "credentialVerifier",
   "description": "Authenticates NFC and BLE credentials against cached access rights, applies clone and replay protection, and emits an access decision and an attempt record for every request.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "nfcIn",
     "port_type": "CredentialPort",
     "direction": "in",
     "items": [
      "Credential"
     ]
    },
    {
     "name": "bleIn",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "UnlockCommand"
     ]
    },
    {
     "name": "rightsIn",
     "port_type": "RightsPort",
     "direction": "in",
     "items": [
      "AccessRights"
     ]
    },
    {
     "name": "decisionOut",
     "port_type": "AccessDecisionPort",
     "direction": "out",
     "items": [
      "AccessDecision"
     ]
    },
    {
     "name": "attemptOut",
     "port_type": "RecordPort",
     "direction": "out",
     "items": [
      "AccessRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AccessRightsStore",
   "usage_name": "accessRightsStore",
   "description": "Holds the locally cached access rights and applies updates received from the cloud service via the gateway link.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "updateIn",
     "port_type": "RightsPort",
     "direction": "in",
     "items": [
      "AccessRights"
     ]
    },
    {
     "name": "rightsOut",
     "port_type": "RightsPort",
     "direction": "out",
     "items": [
      "AccessRights"
     ]
    }
   ],
   "attributes": [
    {
     "name": "propagationLimit",
     "type": "DurationValue",
     "value": "1",
     "unit": "minute",
     "source_requirement": "LK-5"
    }
   ],
   "external": false
  },
  {
   "name": "LockController",
   "usage_name": "lockController",
   "description": "Acts on access decisions by commanding the actuator to open and runs the timer that relocks the door 5 seconds after opening.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "decisionIn",
     "port_type": "AccessDecisionPort",
     "direction": "in",
     "items": [
      "AccessDecision"
     ]
    },
    {
     "name": "actuatorOut",
     "port_type": "ActuatorPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "relockDelay",
     "type": "DurationValue",
     "value": "5",
     "unit": "s",
     "source_requirement": "LK-3"
    }
   ],
   "external": false
  },
  {
   "name": "LockActuator",
   "usage_name": "lockActuator",
   "description": "Electromechanical bolt mechanism that opens and locks the door on command, with a mechanical inside release that opens the door without power or credential.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ActuatorPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "Energy"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AccessLogger",
   "usage_name": "accessLogger",
   "description": "Stores a record of every access attempt, including accepted and rejected ones, until it is uploaded.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "attemptIn",
     "port_type": "RecordPort",
     "direction": "in",
     "items": [
      "AccessRecord"
     ]
    },
    {
     "name": "recordOut",
     "port_type": "RecordPort",
     "direction": "out",
     "items": [
      "AccessRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "GatewayLink",
   "usage_name": "gatewayLink",
   "description": "Maintains the communication link to the gateway. It uploads access records to the cloud and passes access-rights updates received from the cloud to the rights store.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "RecordPort",
     "direction": "in",
     "items": [
      "AccessRecord"
     ]
    },
    {
     "name": "rightsOut",
     "port_type": "RightsPort",
     "direction": "out",
     "items": [
      "AccessRights"
     ]
    },
    {
     "name": "cloudPort",
     "port_type": "GatewayPort",
     "direction": "inout",
     "items": [
      "CloudUpdate",
      "AccessRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BatteryPack",
   "usage_name": "batteryPack",
   "description": "Primary battery supplying the lock. Its capacity must support at least 40,000 openings.",
   "parent": "smartDoorLock",
   "ports": [
    {
     "name": "powerOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "Energy"
     ]
    }
   ],
   "attributes": [
    {
     "name": "openingCapacity",
     "type": "Integer",
     "value": "40000",
     "unit": "openings",
     "source_requirement": "LK-6"
    }
   ],
   "external": false
  },
  {
   "name": "NfcBadge",
   "usage_name": "nfcBadge",
   "description": "External NFC badge carried by a user.",
   "ports": [
    {
     "name": "radioOut",
     "port_type": "NfcRadioPort",
     "direction": "out",
     "items": [
      "Credential"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Smartphone",
   "usage_name": "smartphone",
   "description": "External authorised smartphone that sends BLE unlock commands.",
   "ports": [
    {
     "name": "radioOut",
     "port_type": "BleRadioPort",
     "direction": "out",
     "items": [
      "UnlockCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CloudService",
   "usage_name": "cloudService",
   "description": "External cloud access-rights service that manages rights and stores access records, reached through the gateway.",
   "ports": [
    {
     "name": "link",
     "port_type": "GatewayPort",
     "direction": "inout",
     "items": [
      "CloudUpdate",
      "AccessRecord"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "NfcRadioPort",
  "BleRadioPort",
  "CredentialPort",
  "CommandPort",
  "RightsPort",
  "AccessDecisionPort",
  "RecordPort",
  "ActuatorPort",
  "PowerPort",
  "GatewayPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "badgeToReader",
   "source": "nfcBadge.radioOut",
   "target": "nfcReader.radioIn",
   "description": "NFC badge presents its credential to the reader over the NFC radio link."
  },
  {
   "name": "phoneToBle",
   "source": "smartphone.radioOut",
   "target": "bleInterface.radioIn",
   "description": "Smartphone sends an unlock command over BLE."
  },
  {
   "name": "readerToVerifier",
   "source": "nfcReader.credentialOut",
   "target": "credentialVerifier.nfcIn",
   "description": "Read NFC credential passed to verification."
  },
  {
   "name": "bleToVerifier",
   "source": "bleInterface.commandOut",
   "target": "credentialVerifier.bleIn",
   "description": "Received BLE unlock command passed to verification."
  },
  {
   "name": "rightsToVerifier",
   "source": "accessRightsStore.rightsOut",
   "target": "credentialVerifier.rightsIn",
   "description": "Cached access rights used to authorise each request."
  },
  {
   "name": "cloudRightsToStore",
   "source": "gatewayLink.rightsOut",
   "target": "accessRightsStore.updateIn",
   "description": "Access-rights updates received from the cloud are applied to the local store."
  },
  {
   "name": "decisionToController",
   "source": "credentialVerifier.decisionOut",
   "target": "lockController.decisionIn",
   "description": "Access decision drives the lock controller."
  },
  {
   "name": "commandToActuator",
   "source": "lockController.actuatorOut",
   "target": "lockActuator.commandIn",
   "description": "Open and relock commands sent to the actuator."
  },
  {
   "name": "attemptToLogger",
   "source": "credentialVerifier.attemptOut",
   "target": "accessLogger.attemptIn",
   "description": "Every access attempt is recorded."
  },
  {
   "name": "recordToGateway",
   "source": "accessLogger.recordOut",
   "target": "gatewayLink.recordIn",
   "description": "Stored access records passed to the gateway link for upload."
  },
  {
   "name": "gatewayToCloud",
   "source": "gatewayLink.cloudPort",
   "target": "cloudService.link",
   "description": "Bidirectional link carrying rights updates down and access records up."
  },
  {
   "name": "powerToActuator",
   "source": "batteryPack.powerOut",
   "target": "lockActuator.powerIn",
   "description": "Battery energy supplied to the actuator. Other components are also powered from the battery, shown here for the actuator only."
  }
 ],
 "allocations": [
  {
   "requirement_id": "LK-1",
   "components": [
    "nfcReader",
    "credentialVerifier",
    "lockController"
   ],
   "rationale": "The reader captures the badge, the verifier authorises it, and the controller commands the opening. The three are genuinely shared in this path."
  },
  {
   "requirement_id": "LK-2",
   "components": [
    "bleInterface",
    "credentialVerifier",
    "lockController"
   ],
   "rationale": "The BLE interface receives the command, the verifier authorises the smartphone, and the controller commands the opening."
  },
  {
   "requirement_id": "LK-3",
   "components": [
    "lockController"
   ],
   "rationale": "The controller owns the relock timer that starts on opening and holds the 5 s relock delay attribute."
  },
  {
   "requirement_id": "LK-4",
   "components": [
    "accessLogger",
    "gatewayLink"
   ],
   "rationale": "The logger records every attempt and the gateway link uploads the records."
  },
  {
   "requirement_id": "LK-5",
   "components": [
    "accessRightsStore",
    "gatewayLink"
   ],
   "rationale": "The gateway link receives cloud changes and the rights store applies them within the 1 minute propagation limit."
  },
  {
   "requirement_id": "LK-6",
   "components": [
    "batteryPack"
   ],
   "rationale": "Battery capacity determines the number of openings achievable."
  },
  {
   "requirement_id": "LK-7",
   "components": [
    "lockActuator"
   ],
   "rationale": "The mechanical inside release is part of the actuator and does not depend on credentials or electronics."
  },
  {
   "requirement_id": "LK-8",
   "components": [
    "credentialVerifier"
   ],
   "rationale": "The verifier applies clone and replay protection to all credentials, so it is the most specific realising component."
  }
 ],
 "verifications": [
  {
   "name": "verifyNfcUnlock",
   "requirement_ids": [
    "LK-1"
   ],
   "method": "test",
   "description": "Present authorised and unauthorised badges to the reader. Confirm the lock opens only for authorised badges."
  },
  {
   "name": "verifyBleUnlock",
   "requirement_ids": [
    "LK-2"
   ],
   "method": "test",
   "description": "Send unlock commands from authorised and unauthorised smartphones over BLE. Confirm the lock opens only for authorised devices."
  },
  {
   "name": "verifyRelockDelay",
   "requirement_ids": [
    "LK-3"
   ],
   "method": "test",
   "description": "Measure the time from opening to relocking across repeated openings. Confirm it is 5 s."
  },
  {
   "name": "verifyAccessLogging",
   "requirement_ids": [
    "LK-4"
   ],
   "method": "demonstration",
   "description": "Generate accepted and rejected attempts, including offline periods. Confirm every attempt is recorded and uploaded through the gateway."
  },
  {
   "name": "verifyRightsLatency",
   "requirement_ids": [
    "LK-5"
   ],
   "method": "test",
   "description": "Change access rights in the cloud and measure the time until the lock enforces them. Confirm it is within 1 minute."
  },
  {
   "name": "verifyBatteryCycles",
   "requirement_ids": [
    "LK-6"
   ],
   "method": "analysis",
   "description": "Analyse battery capacity against per-opening energy consumption, and confirm by cycle test that at least 40,000 openings are supported."
  },
  {
   "name": "verifyInsideRelease",
   "requirement_ids": [
    "LK-7"
   ],
   "method": "inspection",
   "description": "Inspect the inside release mechanism and test it with no power and no credential. Confirm the door opens at all times, including with a depleted battery."
  },
  {
   "name": "verifyCredentialSecurity",
   "requirement_ids": [
    "LK-8"
   ],
   "method": "analysis",
   "description": "Review the credential protocol for cloning and replay resistance. Confirm by test that captured credentials cannot be reused or duplicated."
  }
 ],
 "assumptions": [
  "The lock is battery-powered with a single primary battery pack. The 40,000-opening figure is treated as a stated capacity target, and its source quote was not verified.",
  "NFC credentials use a cryptographic challenge-response rather than a static identifier, which is how clone and replay protection (LK-8) is assumed to be met.",
  "BLE unlock commands use an authenticated and encrypted link with per-command freshness, such as a nonce or rolling counter, to prevent replay.",
  "The credential verifier works offline from a locally cached copy of access rights. Rights updates arriving through the gateway refresh that cache.",
  "Access records are buffered locally when the gateway is unavailable and uploaded when connectivity returns.",
  "The relock timer starts when the actuator confirms opening, and the relock command is issued by the lock controller.",
  "The inside release is a purely mechanical path, independent of the battery, the electronics and the credential verifier.",
  "The gateway is a transparent relay between the lock and the cloud service and performs no access decisions itself.",
  "Access rights are pushed or polled from the cloud at intervals short enough to meet the 1-minute propagation limit (LK-5).",
  "Access attempts include both accepted and rejected requests, since LK-4 requires every attempt to be recorded.",
  "Power is supplied from the battery pack to all electronic components. Only the actuator connection is shown explicitly to limit diagram clutter."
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

