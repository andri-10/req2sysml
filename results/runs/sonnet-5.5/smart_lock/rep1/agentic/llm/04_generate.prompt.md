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
    "unit": "seconds",
    "source_quote": "5 seconds after opening",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-4",
  "original_text": "LK-4: The lock shall record every access attempt and upload it via the gateway.",
  "normalized_text": "The lock shall record every access attempt and upload it via the gateway.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-5",
  "original_text": "LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.",
  "normalized_text": "The system shall apply updated access rights to the lock within 1 minute of a change in the cloud service.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "access rights propagation time",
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
  "normalized_text": "The lock battery shall last for at least 40,000 openings.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "battery life",
    "operator": ">=",
    "value": "40,000",
    "unit": "openings",
    "source_quote": "at least 40,000 openings",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-7",
  "original_text": "LK-7: The door shall always be openable from the inside without a credential.",
  "normalized_text": "The door shall always be openable from the inside without a credential.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "LK-8",
  "original_text": "LK-8: Credentials shall be protected against cloning and replay attacks.",
  "normalized_text": "The system shall protect credentials against cloning and replay attacks.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "SmartLockSystem",
 "description": "A battery-powered smart door lock that opens for authorised NFC badges and authorised smartphones using BLE. It relocks 5 seconds after opening and logs every access attempt. The log is uploaded through a gateway to a cloud service, which is the source of access rights. Rights changes are pushed back through the gateway to the lock within 1 minute. A purely mechanical inside release always opens the door without a credential. Credential checking uses cryptographic challenge-response, which protects against cloning and replay.",
 "boundary": [
  "Inside: LockUnit (NfcReader, BleRadio, AccessController, AccessLogger, LockActuator, InsideRelease, Battery) and Gateway",
  "Outside: CloudService (holds the master access rights and receives the access log)",
  "Outside: NfcBadge (user credential carrier)",
  "Outside: Smartphone (user credential carrier and BLE unlock client)",
  "Outside: the door, frame and occupants, apart from the interface to the mechanical release"
 ],
 "components": [
  {
   "name": "LockUnit",
   "usage_name": "lockUnit",
   "description": "Door-mounted lock assembly that groups all lock-side parts.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "NfcReader",
   "usage_name": "nfcReader",
   "description": "Reads NFC badges and runs the cryptographic challenge-response exchange with the badge. Passes the result to the AccessController.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "rf",
     "port_type": "NfcRfPort",
     "direction": "inout",
     "items": [
      "NfcFrame"
     ]
    },
    {
     "name": "credentialOut",
     "port_type": "CredentialPort",
     "direction": "out",
     "items": [
      "CredentialPresentation"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BleRadio",
   "usage_name": "bleRadio",
   "description": "BLE transceiver. It receives authenticated unlock commands from smartphones. It also carries log uploads and rights updates between the lock and the gateway.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "air",
     "port_type": "BlePort",
     "direction": "inout",
     "items": [
      "BleFrame"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "CredentialPort",
     "direction": "out",
     "items": [
      "CredentialPresentation"
     ]
    },
    {
     "name": "rightsOut",
     "port_type": "RightsPort",
     "direction": "out",
     "items": [
      "AccessRightsUpdate"
     ]
    },
    {
     "name": "uploadIn",
     "port_type": "LogPort",
     "direction": "in",
     "items": [
      "AccessLogRecord"
     ]
    },
    {
     "name": "gatewayLink",
     "port_type": "BlePort",
     "direction": "inout",
     "items": [
      "BleFrame"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AccessController",
   "usage_name": "accessController",
   "description": "Decision and security core. It validates credentials (authenticity, freshness and cloning and replay protection) against a local cache of access rights. It commands the actuator to unlock, times the automatic relock, applies rights updates and emits an access event for every attempt.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "nfcIn",
     "port_type": "CredentialPort",
     "direction": "in",
     "items": [
      "CredentialPresentation"
     ]
    },
    {
     "name": "bleIn",
     "port_type": "CredentialPort",
     "direction": "in",
     "items": [
      "CredentialPresentation"
     ]
    },
    {
     "name": "rightsIn",
     "port_type": "RightsPort",
     "direction": "in",
     "items": [
      "AccessRightsUpdate"
     ]
    },
    {
     "name": "actuationOut",
     "port_type": "ActuationPort",
     "direction": "out",
     "items": [
      "ActuationCommand"
     ]
    },
    {
     "name": "logOut",
     "port_type": "LogPort",
     "direction": "out",
     "items": [
      "AccessLogRecord"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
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
    },
    {
     "name": "maxRightsPropagationTime",
     "type": "DurationValue",
     "value": "60",
     "unit": "s",
     "source_requirement": "LK-5"
    }
   ],
   "external": false
  },
  {
   "name": "AccessLogger",
   "usage_name": "accessLogger",
   "description": "Stores a record of every access attempt (granted or denied) and queues the records for upload through the gateway. Retains records until upload is acknowledged.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "eventIn",
     "port_type": "LogPort",
     "direction": "in",
     "items": [
      "AccessLogRecord"
     ]
    },
    {
     "name": "uploadOut",
     "port_type": "LogPort",
     "direction": "out",
     "items": [
      "AccessLogRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LockActuator",
   "usage_name": "lockActuator",
   "description": "Electromechanical bolt drive that locks and unlocks the door on command from the controller. The inside release can retract the bolt independently of it.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "ActuationPort",
     "direction": "in",
     "items": [
      "ActuationCommand"
     ]
    },
    {
     "name": "mechIn",
     "port_type": "MechanicalPort",
     "direction": "in",
     "items": [
      "MechanicalRelease"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "InsideRelease",
   "usage_name": "insideRelease",
   "description": "Mechanical inside handle or thumb-turn that retracts the bolt without any credential, electrical power or software.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "mechOut",
     "port_type": "MechanicalPort",
     "direction": "out",
     "items": [
      "MechanicalRelease"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Battery",
   "usage_name": "battery",
   "description": "Primary energy source of the lock unit, sized for the required number of openings.",
   "parent": "lockUnit",
   "ports": [
    {
     "name": "powerOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minOpeningsPerCharge",
     "type": "Integer",
     "value": "40000",
     "unit": "openings",
     "source_requirement": "LK-6"
    }
   ],
   "external": false
  },
  {
   "name": "Gateway",
   "usage_name": "gateway",
   "description": "Bridge between the lock (BLE) and the cloud service (IP backhaul). It forwards access log records upstream and pushes rights updates downstream promptly.",
   "ports": [
    {
     "name": "lockLink",
     "port_type": "BlePort",
     "direction": "inout",
     "items": [
      "BleFrame"
     ]
    },
    {
     "name": "cloudLink",
     "port_type": "BackhaulPort",
     "direction": "inout",
     "items": [
      "AccessLogRecord",
      "AccessRightsUpdate"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CloudService",
   "usage_name": "cloudService",
   "description": "External service that owns the master access rights and stores the uploaded access logs.",
   "ports": [
    {
     "name": "gatewayLink",
     "port_type": "BackhaulPort",
     "direction": "inout",
     "items": [
      "AccessLogRecord",
      "AccessRightsUpdate"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "NfcBadge",
   "usage_name": "nfcBadge",
   "description": "External user NFC badge carrying a credential.",
   "ports": [
    {
     "name": "rf",
     "port_type": "NfcRfPort",
     "direction": "inout",
     "items": [
      "NfcFrame"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Smartphone",
   "usage_name": "smartphone",
   "description": "External user smartphone that sends unlock commands via BLE.",
   "ports": [
    {
     "name": "ble",
     "port_type": "BlePort",
     "direction": "inout",
     "items": [
      "BleFrame"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "NfcRfPort",
  "BlePort",
  "CredentialPort",
  "RightsPort",
  "ActuationPort",
  "LogPort",
  "PowerPort",
  "MechanicalPort",
  "BackhaulPort"
 ],
 "interfaces": [
  "NfcInterface",
  "BleInterface",
  "CredentialInterface",
  "RightsInterface",
  "ActuationInterface",
  "LogInterface",
  "PowerInterface",
  "MechanicalInterface",
  "BackhaulInterface"
 ],
 "connections": [
  {
   "name": "badgeToReader",
   "source": "nfcBadge.rf",
   "target": "nfcReader.rf",
   "interface": "NfcInterface",
   "description": "Badge presented to the NFC reader."
  },
  {
   "name": "phoneToRadio",
   "source": "smartphone.ble",
   "target": "bleRadio.air",
   "interface": "BleInterface",
   "description": "Smartphone sends the authenticated unlock command over BLE."
  },
  {
   "name": "readerToController",
   "source": "nfcReader.credentialOut",
   "target": "accessController.nfcIn",
   "interface": "CredentialInterface",
   "description": "Verified NFC credential presentation to the controller."
  },
  {
   "name": "radioToController",
   "source": "bleRadio.commandOut",
   "target": "accessController.bleIn",
   "interface": "CredentialInterface",
   "description": "BLE unlock command to the controller."
  },
  {
   "name": "radioRightsToController",
   "source": "bleRadio.rightsOut",
   "target": "accessController.rightsIn",
   "interface": "RightsInterface",
   "description": "Access rights updates received from the gateway."
  },
  {
   "name": "controllerToActuator",
   "source": "accessController.actuationOut",
   "target": "lockActuator.cmdIn",
   "interface": "ActuationInterface",
   "description": "Unlock and relock commands."
  },
  {
   "name": "controllerToLogger",
   "source": "accessController.logOut",
   "target": "accessLogger.eventIn",
   "interface": "LogInterface",
   "description": "One event per access attempt."
  },
  {
   "name": "loggerToRadio",
   "source": "accessLogger.uploadOut",
   "target": "bleRadio.uploadIn",
   "interface": "LogInterface",
   "description": "Queued log records to be uploaded."
  },
  {
   "name": "radioToGateway",
   "source": "bleRadio.gatewayLink",
   "target": "gateway.lockLink",
   "interface": "BleInterface",
   "description": "BLE link between the lock and the gateway for logs and rights updates."
  },
  {
   "name": "gatewayToCloud",
   "source": "gateway.cloudLink",
   "target": "cloudService.gatewayLink",
   "interface": "BackhaulInterface",
   "description": "IP backhaul carrying logs upstream and rights updates downstream."
  },
  {
   "name": "insideReleaseToActuator",
   "source": "insideRelease.mechOut",
   "target": "lockActuator.mechIn",
   "interface": "MechanicalInterface",
   "description": "Credential-free mechanical retraction of the bolt."
  },
  {
   "name": "batteryToReader",
   "source": "battery.powerOut",
   "target": "nfcReader.powerIn",
   "interface": "PowerInterface",
   "description": "Power supply."
  },
  {
   "name": "batteryToRadio",
   "source": "battery.powerOut",
   "target": "bleRadio.powerIn",
   "interface": "PowerInterface",
   "description": "Power supply."
  },
  {
   "name": "batteryToController",
   "source": "battery.powerOut",
   "target": "accessController.powerIn",
   "interface": "PowerInterface",
   "description": "Power supply."
  },
  {
   "name": "batteryToActuator",
   "source": "battery.powerOut",
   "target": "lockActuator.powerIn",
   "interface": "PowerInterface",
   "description": "Power supply."
  }
 ],
 "allocations": [
  {
   "requirement_id": "LK-1",
   "components": [
    "nfcReader",
    "accessController"
   ],
   "rationale": "NfcReader acquires the badge credential and AccessController authorises it and commands the unlock."
  },
  {
   "requirement_id": "LK-2",
   "components": [
    "bleRadio",
    "accessController"
   ],
   "rationale": "BleRadio receives the unlock command and AccessController authorises it and commands the unlock."
  },
  {
   "requirement_id": "LK-3",
   "components": [
    "accessController"
   ],
   "rationale": "The controller owns the relock timer (5 s) and issues the relock command."
  },
  {
   "requirement_id": "LK-4",
   "components": [
    "accessLogger",
    "gateway"
   ],
   "rationale": "AccessLogger records every attempt and Gateway forwards the records to the cloud."
  },
  {
   "requirement_id": "LK-5",
   "components": [
    "gateway",
    "accessController"
   ],
   "rationale": "Gateway delivers rights changes promptly and AccessController applies them on receipt."
  },
  {
   "requirement_id": "LK-6",
   "components": [
    "battery"
   ],
   "rationale": "Battery capacity is sized for at least 40,000 openings."
  },
  {
   "requirement_id": "LK-7",
   "components": [
    "insideRelease"
   ],
   "rationale": "A purely mechanical path that is independent of electronics, power and credentials."
  },
  {
   "requirement_id": "LK-8",
   "components": [
    "accessController"
   ],
   "rationale": "The controller enforces authentication, freshness (nonce or counter) and cryptographic credential verification."
  }
 ],
 "verifications": [
  {
   "name": "nfcOpenTest",
   "requirement_ids": [
    "LK-1"
   ],
   "method": "test",
   "description": "Present authorised and unauthorised NFC badges. Verify that the lock opens only for authorised ones."
  },
  {
   "name": "bleOpenTest",
   "requirement_ids": [
    "LK-2"
   ],
   "method": "test",
   "description": "Send unlock commands over BLE from authorised and unauthorised smartphones. Verify that the lock opens only for authorised ones."
  },
  {
   "name": "relockTimingTest",
   "requirement_ids": [
    "LK-3"
   ],
   "method": "test",
   "description": "Measure the time from opening to relock over repeated cycles and verify it is 5 s within tolerance."
  },
  {
   "name": "accessLogUploadTest",
   "requirement_ids": [
    "LK-4"
   ],
   "method": "test",
   "description": "Perform granted and denied attempts via NFC and BLE. Verify that each appears in the cloud log, including after a temporary gateway outage."
  },
  {
   "name": "rightsPropagationTest",
   "requirement_ids": [
    "LK-5"
   ],
   "method": "test",
   "description": "Grant and revoke a right in the cloud service. Verify that the lock behaviour changes within 1 minute."
  },
  {
   "name": "batteryLifeAnalysis",
   "requirement_ids": [
    "LK-6"
   ],
   "method": "analysis",
   "description": "Build an energy budget from per-opening, idle, radio and logging consumption, with margin, to show at least 40,000 openings. Confirm with an accelerated cycle test."
  },
  {
   "name": "insideReleaseDemonstration",
   "requirement_ids": [
    "LK-7"
   ],
   "method": "demonstration",
   "description": "Open the door from the inside with no credential, with battery removed, and with the controller in a fault state."
  },
  {
   "name": "securityAnalysisAndPenTest",
   "requirement_ids": [
    "LK-8"
   ],
   "method": "test",
   "description": "Replay captured NFC and BLE exchanges and attempt to clone a badge. Combine this with a protocol analysis of the credential scheme."
  }
 ],
 "assumptions": [
  "The lock and gateway communicate over BLE through the lock's BleRadio, so no separate gateway radio is added to the lock.",
  "The cloud service, NFC badge and smartphone are outside the system boundary. The smartphone app and the cloud back-end are out of scope.",
  "The cloud service pushes rights changes to the gateway, and the gateway forwards them to the lock without waiting for a polling interval. The 1-minute limit is treated as an end-to-end budget covering the cloud-to-gateway, gateway-to-lock and application time.",
  "The 1-minute limit applies to the Gateway and the lock-side AccessController. The cloud's own processing time is assumed to be negligible or included in the budget.",
  "The AccessController keeps a local cache of access rights so it can decide offline. The cache is part of the controller rather than a separate component.",
  "Credential protection (cloning and replay) is implemented as cryptographic challenge-response with a nonce or counter and a secure key store. A secure element is part of AccessController.",
  "The inside release is purely mechanical and acts directly on the bolt, so LK-7 does not depend on power, software or the controller.",
  "Denied attempts are also logged. 'Every access attempt' is interpreted as both granted and denied attempts.",
  "The logger buffers records locally and retries uploads when the gateway is unreachable. Buffer size is not specified.",
  "Opening is counted per unlock event. Battery life is the number of openings under typical standby and radio load.",
  "The relock delay of 5 s is counted from the moment the bolt is released. Relocking occurs even if the door has not been physically opened.",
  "The lock actuator is the only element that moves the bolt electrically. The relock command is issued by the controller on timer expiry.",
  "Power is distributed from one battery to the NFC reader, BLE radio, controller and actuator. Battery replacement or charging is outside the scope of the requirements.",
  "[consistency] component lockActuator satisfies no requirement (possibly unnecessary)"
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

