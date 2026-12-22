# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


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
    "parameter": "access rights update latency",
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
 "system_name": "SmartDoorLockSystem",
 "description": "A battery-powered electronic door lock that opens for authorised NFC badges and authorised smartphones (BLE), relocks automatically after 5 seconds, and can always be released mechanically from the inside. A gateway connects the lock to a cloud service. The cloud service holds the access rights and pushes changes to the lock within 1 minute. The lock records every access attempt and uploads the records through the gateway. Credential checks use cryptographic challenge-response so that cloned or replayed credentials are rejected.",
 "boundary": [
  "Inside: LockUnit (NfcReader, BleInterface, AccessController, LockActuator, InsideHandle, PowerSupply), Gateway, CloudService",
  "Outside (external actors): NfcBadge, Smartphone (authorised user's phone), Occupant (person inside the door)",
  "Outside: the door, frame, and bolt hardware, the building network and internet, and the administration user interface used to edit access rights. Only the resulting change in the cloud service is in scope."
 ],
 "components": [
  {
   "name": "LockUnit",
   "usage_name": "lockUnit",
   "description": "Door-mounted assembly containing all lock-side parts. It is a composition container and has no ports of its own.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "NfcReader",
   "usage_name": "nfcReader",
   "description": "Powers and reads NFC badges, runs the NFC challenge-response exchange, and passes the credential data to the AccessController.",
   "parent": "LockUnit",
   "ports": [
    {
     "name": "rfPort",
     "port_type": "NfcRfPort",
     "direction": "inout",
     "items": [
      "NfcCredentialExchange"
     ]
    },
    {
     "name": "credentialOut",
     "port_type": "CredentialPort",
     "direction": "out",
     "items": [
      "CredentialPresentation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BleInterface",
   "usage_name": "bleInterface",
   "description": "BLE radio and link-layer endpoint. It receives unlock commands from smartphones, runs the secure session setup, and passes the command to the AccessController.",
   "parent": "LockUnit",
   "ports": [
    {
     "name": "radioPort",
     "port_type": "BleRadioPort",
     "direction": "inout",
     "items": [
      "BleUnlockCommand"
     ]
    },
    {
     "name": "credentialOut",
     "port_type": "CredentialPort",
     "direction": "out",
     "items": [
      "CredentialPresentation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AccessController",
   "usage_name": "accessController",
   "description": "Lock logic. It authenticates credentials (anti-clone and anti-replay), checks them against the locally cached access rights, commands unlock and the 5 s relock, records every access attempt, uploads the log, and applies access-rights updates.",
   "parent": "LockUnit",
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
     "name": "actuationOut",
     "port_type": "ActuationPort",
     "direction": "out",
     "items": [
      "UnlockCommand",
      "LockCommand"
     ]
    },
    {
     "name": "backhaulPort",
     "port_type": "BackhaulPort",
     "direction": "inout",
     "items": [
      "AccessLogRecord",
      "AccessRightsUpdate"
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
    }
   ],
   "external": false
  },
  {
   "name": "LockActuator",
   "usage_name": "lockActuator",
   "description": "Electromechanical bolt drive that locks and unlocks the door on command. It can also be released by the inside handle without any electrical command.",
   "parent": "LockUnit",
   "ports": [
    {
     "name": "actuationIn",
     "port_type": "ActuationPort",
     "direction": "in",
     "items": [
      "UnlockCommand",
      "LockCommand"
     ]
    },
    {
     "name": "mechIn",
     "port_type": "MechanicalPort",
     "direction": "in",
     "items": [
      "MechanicalRelease"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "InsideHandle",
   "usage_name": "insideHandle",
   "description": "Inside handle or thumb-turn with a purely mechanical path to the bolt. It needs no power or credential, so the door can always be opened from inside.",
   "parent": "LockUnit",
   "ports": [
    {
     "name": "handleIn",
     "port_type": "MechanicalPort",
     "direction": "in",
     "items": [
      "MechanicalRelease"
     ]
    },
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
   "name": "PowerSupply",
   "usage_name": "powerSupply",
   "description": "Battery pack supplying the lock unit. It is sized for at least 40,000 openings.",
   "parent": "LockUnit",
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
     "name": "minimumOpenings",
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
   "description": "Relay between the lock and the cloud service. It forwards access logs upstream and access-rights updates downstream.",
   "ports": [
    {
     "name": "lockSidePort",
     "port_type": "BackhaulPort",
     "direction": "inout",
     "items": [
      "AccessLogRecord",
      "AccessRightsUpdate"
     ]
    },
    {
     "name": "cloudSidePort",
     "port_type": "CloudLinkPort",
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
   "description": "Holds the master access rights and the uploaded access logs. When rights change, it pushes the update towards the lock.",
   "ports": [
    {
     "name": "gatewayPort",
     "port_type": "CloudLinkPort",
     "direction": "inout",
     "items": [
      "AccessLogRecord",
      "AccessRightsUpdate"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxRightsPropagationTime",
     "type": "DurationValue",
     "value": "1",
     "unit": "min",
     "source_requirement": "LK-5"
    }
   ],
   "external": false
  },
  {
   "name": "NfcBadge",
   "usage_name": "nfcBadge",
   "description": "External user NFC badge.",
   "ports": [
    {
     "name": "nfcPort",
     "port_type": "NfcRfPort",
     "direction": "inout",
     "items": [
      "NfcCredentialExchange"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Smartphone",
   "usage_name": "smartphone",
   "description": "External authorised user smartphone running a BLE unlock app.",
   "ports": [
    {
     "name": "blePort",
     "port_type": "BleRadioPort",
     "direction": "inout",
     "items": [
      "BleUnlockCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Occupant",
   "usage_name": "occupant",
   "description": "Person inside who needs to leave through the door.",
   "ports": [
    {
     "name": "handleOut",
     "port_type": "MechanicalPort",
     "direction": "out",
     "items": [
      "MechanicalRelease"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "NfcRfPort",
  "BleRadioPort",
  "CredentialPort",
  "ActuationPort",
  "MechanicalPort",
  "PowerPort",
  "BackhaulPort",
  "CloudLinkPort"
 ],
 "interfaces": [
  "NfcRfInterface",
  "BleRadioInterface",
  "CredentialInterface",
  "ActuationInterface",
  "MechanicalInterface",
  "PowerInterface",
  "BackhaulInterface",
  "CloudLinkInterface"
 ],
 "connections": [
  {
   "name": "badgeToReader",
   "source": "nfcBadge.nfcPort",
   "target": "nfcReader.rfPort",
   "interface": "NfcRfInterface",
   "description": "Badge presented to the NFC reader."
  },
  {
   "name": "phoneToBle",
   "source": "smartphone.blePort",
   "target": "bleInterface.radioPort",
   "interface": "BleRadioInterface",
   "description": "Smartphone sends the unlock command over BLE."
  },
  {
   "name": "readerToController",
   "source": "nfcReader.credentialOut",
   "target": "accessController.nfcIn",
   "interface": "CredentialInterface",
   "description": "NFC credential data forwarded for the access decision."
  },
  {
   "name": "bleToController",
   "source": "bleInterface.credentialOut",
   "target": "accessController.bleIn",
   "interface": "CredentialInterface",
   "description": "BLE credential and unlock request forwarded for the access decision."
  },
  {
   "name": "controllerToActuator",
   "source": "accessController.actuationOut",
   "target": "lockActuator.actuationIn",
   "interface": "ActuationInterface",
   "description": "Unlock and relock commands."
  },
  {
   "name": "occupantToHandle",
   "source": "occupant.handleOut",
   "target": "insideHandle.handleIn",
   "interface": "MechanicalInterface",
   "description": "Occupant operates the inside handle."
  },
  {
   "name": "handleToActuator",
   "source": "insideHandle.mechOut",
   "target": "lockActuator.mechIn",
   "interface": "MechanicalInterface",
   "description": "Mechanical release path that bypasses the electronics."
  },
  {
   "name": "batteryToController",
   "source": "powerSupply.powerOut",
   "target": "accessController.powerIn",
   "interface": "PowerInterface",
   "description": "Battery supply to the lock electronics. Distribution to the reader, BLE and actuator is internal."
  },
  {
   "name": "controllerToGateway",
   "source": "accessController.backhaulPort",
   "target": "gateway.lockSidePort",
   "interface": "BackhaulInterface",
   "description": "Access log upload and access-rights updates between lock and gateway."
  },
  {
   "name": "gatewayToCloud",
   "source": "gateway.cloudSidePort",
   "target": "cloudService.gatewayPort",
   "interface": "CloudLinkInterface",
   "description": "Gateway to cloud link."
  }
 ],
 "allocations": [
  {
   "requirement_id": "LK-1",
   "components": [
    "nfcReader",
    "accessController",
    "lockActuator"
   ],
   "rationale": "The reader captures the badge, the controller decides, and the actuator opens the bolt."
  },
  {
   "requirement_id": "LK-2",
   "components": [
    "bleInterface",
    "accessController",
    "lockActuator"
   ],
   "rationale": "The BLE interface receives the command, the controller decides, and the actuator opens the bolt."
  },
  {
   "requirement_id": "LK-3",
   "components": [
    "accessController"
   ],
   "rationale": "The controller owns the relock timer and issues the lock command 5 s after opening."
  },
  {
   "requirement_id": "LK-4",
   "components": [
    "accessController",
    "gateway"
   ],
   "rationale": "The controller records each attempt and the gateway relays the records to the cloud."
  },
  {
   "requirement_id": "LK-5",
   "components": [
    "cloudService",
    "gateway",
    "accessController"
   ],
   "rationale": "The end-to-end propagation chain is cloud push, gateway relay, and application in the controller's local rights store."
  },
  {
   "requirement_id": "LK-6",
   "components": [
    "powerSupply"
   ],
   "rationale": "Battery capacity determines the number of openings. The energy budget of the other lock parts is a design input."
  },
  {
   "requirement_id": "LK-7",
   "components": [
    "insideHandle"
   ],
   "rationale": "The mechanical release path provides credential-free, power-independent opening from inside."
  },
  {
   "requirement_id": "LK-8",
   "components": [
    "accessController",
    "nfcReader",
    "bleInterface"
   ],
   "rationale": "Anti-cloning and anti-replay protection spans the credential exchange on both radio interfaces and the verification in the controller."
  }
 ],
 "verifications": [
  {
   "name": "verifyNfcOpen",
   "requirement_ids": [
    "LK-1"
   ],
   "method": "test",
   "description": "Present authorised and unauthorised NFC badges. Check that the lock opens only for authorised ones."
  },
  {
   "name": "verifyBleOpen",
   "requirement_ids": [
    "LK-2"
   ],
   "method": "test",
   "description": "Send unlock commands from authorised and unauthorised smartphones over BLE. Check that the lock opens only for authorised ones."
  },
  {
   "name": "verifyRelockDelay",
   "requirement_ids": [
    "LK-3"
   ],
   "method": "test",
   "description": "Measure the time from opening to relock for both credential types. It must equal 5 s within the timer tolerance."
  },
  {
   "name": "verifyAccessLogging",
   "requirement_ids": [
    "LK-4"
   ],
   "method": "test",
   "description": "Perform granted and denied attempts on both interfaces. Check that every attempt appears in the cloud log through the gateway, including attempts made while the gateway is offline and uploaded later."
  },
  {
   "name": "verifyRightsUpdateLatency",
   "requirement_ids": [
    "LK-5"
   ],
   "method": "test",
   "description": "Change or revoke a right in the cloud service. Measure the time until the lock applies it, and check that it is at most 1 minute over repeated trials."
  },
  {
   "name": "verifyBatteryLife",
   "requirement_ids": [
    "LK-6"
   ],
   "method": "analysis",
   "description": "Energy budget analysis (per-opening energy, standby drain, communication overhead, battery capacity and derating), supported by measurement of per-opening current. Show at least 40,000 openings."
  },
  {
   "name": "verifyInsideRelease",
   "requirement_ids": [
    "LK-7"
   ],
   "method": "demonstration",
   "description": "With the lock locked, then with the battery removed and with the controller faulted, check that the door opens from inside using only the handle."
  },
  {
   "name": "verifyCredentialSecurity",
   "requirement_ids": [
    "LK-8"
   ],
   "method": "test",
   "description": "Security tests: attempt to open with a cloned badge or phone credential, and with replayed NFC and BLE exchanges. All must be rejected. Complement with a cryptographic design review."
  }
 ],
 "assumptions": [
  "The cloud service and gateway are inside the system boundary, because LK-4 and LK-5 constrain them. The admin UI that edits rights is outside and not modelled.",
  "The lock keeps a local copy of the access rights and decides offline. A cloud query per attempt would not be compatible with the battery requirement.",
  "The cloud pushes rights changes through the gateway (push rather than polling). The gateway is assumed to be connected and available. The lock-to-gateway radio technology is not specified.",
  "Attempts made while the gateway is unreachable are stored in the lock and uploaded when the link returns. No buffer size is specified.",
  "The 5 s relock starts when the bolt is commanded open, as 'after opening' is not further defined. The relock does not depend on the door being physically opened.",
  "Anti-cloning and anti-replay are achieved by cryptographic challenge-response or rolling-code authentication with diversified per-credential keys. The algorithm and key management are left to detailed design.",
  "The inside release is a purely mechanical path, independent of power and electronics, to satisfy LK-7 under battery depletion or electronic faults.",
  "The 40,000-opening battery life covers standby, radio, logging and sync energy as well as actuation. A battery type and operating conditions are not specified.",
  "Power distribution from PowerSupply to NfcReader, BleInterface and LockActuator is internal to LockUnit and is modelled by a single power connection to AccessController.",
  "Authorisation checks use only credential identity and cached rights. Time-of-day schedules are not required.",
  "One lock unit, one gateway, and one cloud service are modelled. The multiplicity of locks per gateway is not specified.",
  "[consistency] component nfcReader has unknown parent LockUnit",
  "[consistency] component bleInterface has unknown parent LockUnit",
  "[consistency] component accessController has unknown parent LockUnit",
  "[consistency] component lockActuator has unknown parent LockUnit",
  "[consistency] component insideHandle has unknown parent LockUnit",
  "[consistency] component powerSupply has unknown parent LockUnit",
  "[consistency] component lockUnit satisfies no requirement (possibly unnecessary)"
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

