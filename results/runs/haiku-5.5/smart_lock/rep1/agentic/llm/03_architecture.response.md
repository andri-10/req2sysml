```json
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
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "NfcReader",
      "usage_name": "nfcReader",
      "description": "Reads an NFC badge and forwards the presented credential to the credential verifier.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "radioIn", "port_type": "NfcRadioPort", "direction": "in", "items": ["Credential"]},
        {"name": "credentialOut", "port_type": "CredentialPort", "direction": "out", "items": ["Credential"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BleInterface",
      "usage_name": "bleInterface",
      "description": "Receives BLE unlock commands from smartphones and forwards them to the credential verifier.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "radioIn", "port_type": "BleRadioPort", "direction": "in", "items": ["UnlockCommand"]},
        {"name": "commandOut", "port_type": "CommandPort", "direction": "out", "items": ["UnlockCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CredentialVerifier",
      "usage_name": "credentialVerifier",
      "description": "Authenticates NFC and BLE credentials against cached access rights, applies clone and replay protection, and emits an access decision and an attempt record for every request.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "nfcIn", "port_type": "CredentialPort", "direction": "in", "items": ["Credential"]},
        {"name": "bleIn", "port_type": "CommandPort", "direction": "in", "items": ["UnlockCommand"]},
        {"name": "rightsIn", "port_type": "RightsPort", "direction": "in", "items": ["AccessRights"]},
        {"name": "decisionOut", "port_type": "AccessDecisionPort", "direction": "out", "items": ["AccessDecision"]},
        {"name": "attemptOut", "port_type": "RecordPort", "direction": "out", "items": ["AccessRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AccessRightsStore",
      "usage_name": "accessRightsStore",
      "description": "Holds the locally cached access rights and applies updates received from the cloud service via the gateway link.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "updateIn", "port_type": "RightsPort", "direction": "in", "items": ["AccessRights"]},
        {"name": "rightsOut", "port_type": "RightsPort", "direction": "out", "items": ["AccessRights"]}
      ],
      "attributes": [
        {"name": "propagationLimit", "type": "DurationValue", "value": "1", "unit": "minute", "source_requirement": "LK-5"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LockController",
      "usage_name": "lockController",
      "description": "Acts on access decisions by commanding the actuator to open and runs the timer that relocks the door 5 seconds after opening.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "decisionIn", "port_type": "AccessDecisionPort", "direction": "in", "items": ["AccessDecision"]},
        {"name": "actuatorOut", "port_type": "ActuatorPort", "direction": "out", "items": ["ActuatorCommand"]}
      ],
      "attributes": [
        {"name": "relockDelay", "type": "DurationValue", "value": "5", "unit": "s", "source_requirement": "LK-3"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LockActuator",
      "usage_name": "lockActuator",
      "description": "Electromechanical bolt mechanism that opens and locks the door on command, with a mechanical inside release that opens the door without power or credential.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "commandIn", "port_type": "ActuatorPort", "direction": "in", "items": ["ActuatorCommand"]},
        {"name": "powerIn", "port_type": "PowerPort", "direction": "in", "items": ["Energy"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AccessLogger",
      "usage_name": "accessLogger",
      "description": "Stores a record of every access attempt, including accepted and rejected ones, until it is uploaded.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "attemptIn", "port_type": "RecordPort", "direction": "in", "items": ["AccessRecord"]},
        {"name": "recordOut", "port_type": "RecordPort", "direction": "out", "items": ["AccessRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GatewayLink",
      "usage_name": "gatewayLink",
      "description": "Maintains the communication link to the gateway. It uploads access records to the cloud and passes access-rights updates received from the cloud to the rights store.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "recordIn", "port_type": "RecordPort", "direction": "in", "items": ["AccessRecord"]},
        {"name": "rightsOut", "port_type": "RightsPort", "direction": "out", "items": ["AccessRights"]},
        {"name": "cloudPort", "port_type": "GatewayPort", "direction": "inout", "items": ["CloudUpdate", "AccessRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Primary battery supplying the lock. Its capacity must support at least 40,000 openings.",
      "parent": "smartDoorLock",
      "ports": [
        {"name": "powerOut", "port_type": "PowerPort", "direction": "out", "items": ["Energy"]}
      ],
      "attributes": [
        {"name": "openingCapacity", "type": "Integer", "value": "40000", "unit": "openings", "source_requirement": "LK-6"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "NfcBadge",
      "usage_name": "nfcBadge",
      "description": "External NFC badge carried by a user.",
      "parent": null,
      "ports": [
        {"name": "radioOut", "port_type": "NfcRadioPort", "direction": "out", "items": ["Credential"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Smartphone",
      "usage_name": "smartphone",
      "description": "External authorised smartphone that sends BLE unlock commands.",
      "parent": null,
      "ports": [
        {"name": "radioOut", "port_type": "BleRadioPort", "direction": "out", "items": ["UnlockCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "CloudService",
      "usage_name": "cloudService",
      "description": "External cloud access-rights service that manages rights and stores access records, reached through the gateway.",
      "parent": null,
      "ports": [
        {"name": "link", "port_type": "GatewayPort", "direction": "inout", "items": ["CloudUpdate", "AccessRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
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
      "interface": null,
      "description": "NFC badge presents its credential to the reader over the NFC radio link."
    },
    {
      "name": "phoneToBle",
      "source": "smartphone.radioOut",
      "target": "bleInterface.radioIn",
      "interface": null,
      "description": "Smartphone sends an unlock command over BLE."
    },
    {
      "name": "readerToVerifier",
      "source": "nfcReader.credentialOut",
      "target": "credentialVerifier.nfcIn",
      "interface": null,
      "description": "Read NFC credential passed to verification."
    },
    {
      "name": "bleToVerifier",
      "source": "bleInterface.commandOut",
      "target": "credentialVerifier.bleIn",
      "interface": null,
      "description": "Received BLE unlock command passed to verification."
    },
    {
      "name": "rightsToVerifier",
      "source": "accessRightsStore.rightsOut",
      "target": "credentialVerifier.rightsIn",
      "interface": null,
      "description": "Cached access rights used to authorise each request."
    },
    {
      "name": "cloudRightsToStore",
      "source": "gatewayLink.rightsOut",
      "target": "accessRightsStore.updateIn",
      "interface": null,
      "description": "Access-rights updates received from the cloud are applied to the local store."
    },
    {
      "name": "decisionToController",
      "source": "credentialVerifier.decisionOut",
      "target": "lockController.decisionIn",
      "interface": null,
      "description": "Access decision drives the lock controller."
    },
    {
      "name": "commandToActuator",
      "source": "lockController.actuatorOut",
      "target": "lockActuator.commandIn",
      "interface": null,
      "description": "Open and relock commands sent to the actuator."
    },
    {
      "name": "attemptToLogger",
      "source": "credentialVerifier.attemptOut",
      "target": "accessLogger.attemptIn",
      "interface": null,
      "description": "Every access attempt is recorded."
    },
    {
      "name": "recordToGateway",
      "source": "accessLogger.recordOut",
      "target": "gatewayLink.recordIn",
      "interface": null,
      "description": "Stored access records passed to the gateway link for upload."
    },
    {
      "name": "gatewayToCloud",
      "source": "gatewayLink.cloudPort",
      "target": "cloudService.link",
      "interface": null,
      "description": "Bidirectional link carrying rights updates down and access records up."
    },
    {
      "name": "powerToActuator",
      "source": "batteryPack.powerOut",
      "target": "lockActuator.powerIn",
      "interface": null,
      "description": "Battery energy supplied to the actuator. Other components are also powered from the battery, shown here for the actuator only."
    }
  ],
  "allocations": [
    {
      "requirement_id": "LK-1",
      "components": ["nfcReader", "credentialVerifier", "lockController"],
      "rationale": "The reader captures the badge, the verifier authorises it, and the controller commands the opening. The three are genuinely shared in this path."
    },
    {
      "requirement_id": "LK-2",
      "components": ["bleInterface", "credentialVerifier", "lockController"],
      "rationale": "The BLE interface receives the command, the verifier authorises the smartphone, and the controller commands the opening."
    },
    {
      "requirement_id": "LK-3",
      "components": ["lockController"],
      "rationale": "The controller owns the relock timer that starts on opening and holds the 5 s relock delay attribute."
    },
    {
      "requirement_id": "LK-4",
      "components": ["accessLogger", "gatewayLink"],
      "rationale": "The logger records every attempt and the gateway link uploads the records."
    },
    {
      "requirement_id": "LK-5",
      "components": ["accessRightsStore", "gatewayLink"],
      "rationale": "The gateway link receives cloud changes and the rights store applies them within the 1 minute propagation limit."
    },
    {
      "requirement_id": "LK-6",
      "components": ["batteryPack"],
      "rationale": "Battery capacity determines the number of openings achievable."
    },
    {
      "requirement_id": "LK-7",
      "components": ["lockActuator"],
      "rationale": "The mechanical inside release is part of the actuator and does not depend on credentials or electronics."
    },
    {
      "requirement_id": "LK-8",
      "components": ["credentialVerifier"],
      "rationale": "The verifier applies clone and replay protection to all credentials, so it is the most specific realising component."
    }
  ],
  "verifications": [
    {
      "name": "verifyNfcUnlock",
      "requirement_ids": ["LK-1"],
      "method": "test",
      "description": "Present authorised and unauthorised badges to the reader. Confirm the lock opens only for authorised badges."
    },
    {
      "name": "verifyBleUnlock",
      "requirement_ids": ["LK-2"],
      "method": "test",
      "description": "Send unlock commands from authorised and unauthorised smartphones over BLE. Confirm the lock opens only for authorised devices."
    },
    {
      "name": "verifyRelockDelay",
      "requirement_ids": ["LK-3"],
      "method": "test",
      "description": "Measure the time from opening to relocking across repeated openings. Confirm it is 5 s."
    },
    {
      "name": "verifyAccessLogging",
      "requirement_ids": ["LK-4"],
      "method": "demonstration",
      "description": "Generate accepted and rejected attempts, including offline periods. Confirm every attempt is recorded and uploaded through the gateway."
    },
    {
      "name": "verifyRightsLatency",
      "requirement_ids": ["LK-5"],
      "method": "test",
      "description": "Change access rights in the cloud and measure the time until the lock enforces them. Confirm it is within 1 minute."
    },
    {
      "name": "verifyBatteryCycles",
      "requirement_ids": ["LK-6"],
      "method": "analysis",
      "description": "Analyse battery capacity against per-opening energy consumption, and confirm by cycle test that at least 40,000 openings are supported."
    },
    {
      "name": "verifyInsideRelease",
      "requirement_ids": ["LK-7"],
      "method": "inspection",
      "description": "Inspect the inside release mechanism and test it with no power and no credential. Confirm the door opens at all times, including with a depleted battery."
    },
    {
      "name": "verifyCredentialSecurity",
      "requirement_ids": ["LK-8"],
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
```