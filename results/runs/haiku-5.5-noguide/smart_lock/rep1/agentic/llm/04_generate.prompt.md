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
  "normalized_text": "The smart lock shall open when an authorised NFC badge is presented.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-2",
  "original_text": "LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
  "normalized_text": "The smart lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-3",
  "original_text": "LK-3: The lock shall relock automatically 5 seconds after opening.",
  "normalized_text": "The smart lock shall relock automatically 5 seconds after opening.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "relock delay after opening",
    "operator": "=",
    "value": "5",
    "unit": "seconds",
    "source_quote": "relock automatically 5 seconds after opening",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-4",
  "original_text": "LK-4: The lock shall record every access attempt and upload it via the gateway.",
  "normalized_text": "The smart lock shall record every access attempt and upload the record via the gateway.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-5",
  "original_text": "LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.",
  "normalized_text": "The smart lock shall apply updated access rights within 1 minute of a change in the cloud access-control service.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "time to apply updated access rights after a change in the cloud service",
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
  "normalized_text": "The smart lock battery shall last for at least 40,000 openings.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "battery life in openings",
    "operator": ">=",
    "value": "40,000",
    "unit": "openings",
    "source_quote": "The battery shall last for at least 40,000 openings",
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
  "normalized_text": "The smart lock shall protect credentials against cloning and replay attacks.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "SmartLockSystem",
 "description": "A battery-powered electronic door lock that grants access through an NFC badge reader and a Bluetooth Low Energy smartphone link, and always permits exit through a mechanical inside release. A credential verifier checks each presented credential against locally stored access rights, with anti-clone and anti-replay protection. A lock controller drives the actuator and relocks it 5 seconds after opening. Every access attempt is recorded and uploaded through a gateway, and access-rights updates from the cloud access-control service are pulled down through the same gateway link and applied within 1 minute.",
 "boundary": [
  "Inside: NfcReader, BleReceiver, CredentialVerifier, LockController, LockActuator, InsideRelease, AccessRightsStore, AccessLogger, GatewayLink, BatteryPack",
  "Outside: NfcBadge (user credential carrier), Smartphone (BLE unlock source), Gateway (network bridge), CloudAccessService (source of access-control changes and record sink)",
  "Outside: the door leaf, frame and mechanical bolt hardware, except where the lock actuator engages them",
  "Outside: the cloud access-control policy and the user-management process that decides who is authorised"
 ],
 "components": [
  {
   "name": "NfcReader",
   "usage_name": "nfcReader",
   "description": "Reads NFC badge presentations and forwards the credential to the credential verifier.",
   "ports": [
    {
     "name": "nfcLink",
     "port_type": "NfcPort",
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
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BleReceiver",
   "usage_name": "bleReceiver",
   "description": "Receives BLE unlock commands from paired smartphones and forwards them to the credential verifier.",
   "ports": [
    {
     "name": "bleLink",
     "port_type": "BlePort",
     "direction": "inout",
     "items": [
      "BleFrame"
     ]
    },
    {
     "name": "unlockOut",
     "port_type": "CredentialPort",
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
   "description": "Authorises NFC and BLE requests against stored access rights, rejects cloned or replayed credentials, and emits open grants and access events.",
   "ports": [
    {
     "name": "credentialIn",
     "port_type": "CredentialPort",
     "direction": "in",
     "items": [
      "CredentialPresentation"
     ]
    },
    {
     "name": "unlockIn",
     "port_type": "CredentialPort",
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
     "name": "grantOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "OpenGrant"
     ]
    },
    {
     "name": "eventOut",
     "port_type": "LogPort",
     "direction": "out",
     "items": [
      "AccessEvent"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LockController",
   "usage_name": "lockController",
   "description": "Converts open grants into actuator open commands and runs the automatic relock timer.",
   "ports": [
    {
     "name": "grantIn",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "OpenGrant"
     ]
    },
    {
     "name": "openOut",
     "port_type": "ActuationPort",
     "direction": "out",
     "items": [
      "OpenCommand"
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
   "description": "Motor and bolt mechanism that retracts and extends the lock bolt on command. It also accepts the mechanical release path and the battery feed.",
   "ports": [
    {
     "name": "openIn",
     "port_type": "ActuationPort",
     "direction": "in",
     "items": [
      "OpenCommand"
     ]
    },
    {
     "name": "releaseIn",
     "port_type": "ReleasePort",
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
      "PowerFeed"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "InsideRelease",
   "usage_name": "insideRelease",
   "description": "Purely mechanical inside handle that retracts the bolt without electronics or credentials.",
   "ports": [
    {
     "name": "releaseOut",
     "port_type": "ReleasePort",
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
   "name": "AccessRightsStore",
   "usage_name": "accessRightsStore",
   "description": "Holds the current access rights downloaded from the cloud and serves them to the credential verifier.",
   "ports": [
    {
     "name": "rightsIn",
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
     "name": "rightsUpdateLatency",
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
   "description": "Stores a record of every access attempt, whether granted or denied, until it is uploaded.",
   "ports": [
    {
     "name": "eventIn",
     "port_type": "LogPort",
     "direction": "in",
     "items": [
      "AccessEvent"
     ]
    },
    {
     "name": "recordOut",
     "port_type": "LogPort",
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
   "description": "Lock-side client for the gateway. It uploads access records and receives access-rights updates.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "LogPort",
     "direction": "in",
     "items": [
      "AccessRecord"
     ]
    },
    {
     "name": "uplinkOut",
     "port_type": "GatewayPort",
     "direction": "inout",
     "items": [
      "AccessRecord",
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
   "attributes": [],
   "external": false
  },
  {
   "name": "BatteryPack",
   "usage_name": "batteryPack",
   "description": "Battery supply that powers the lock. It is sized to meet the minimum opening-count life.",
   "ports": [
    {
     "name": "powerOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "PowerFeed"
     ]
    }
   ],
   "attributes": [
    {
     "name": "openingLife",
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
   "description": "External user NFC badge that presents a credential to the reader.",
   "ports": [
    {
     "name": "radioPort",
     "port_type": "NfcPort",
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
   "description": "External user smartphone that sends BLE unlock commands to an authorised lock.",
   "ports": [
    {
     "name": "blePort",
     "port_type": "BlePort",
     "direction": "inout",
     "items": [
      "BleFrame"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Gateway",
   "usage_name": "gateway",
   "description": "External network bridge between the lock and the cloud access-control service.",
   "ports": [
    {
     "name": "lockPort",
     "port_type": "GatewayPort",
     "direction": "inout",
     "items": [
      "AccessRecord",
      "AccessRights"
     ]
    },
    {
     "name": "cloudPort",
     "port_type": "GatewayPort",
     "direction": "inout",
     "items": [
      "AccessRecord",
      "AccessRights"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CloudAccessService",
   "usage_name": "cloudAccessService",
   "description": "External cloud service that holds the authoritative access-control policy and receives access records.",
   "ports": [
    {
     "name": "gatewayPort",
     "port_type": "GatewayPort",
     "direction": "inout",
     "items": [
      "AccessRecord",
      "AccessRights"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "NfcPort",
  "BlePort",
  "CredentialPort",
  "ControlPort",
  "ActuationPort",
  "ReleasePort",
  "PowerPort",
  "LogPort",
  "RightsPort",
  "GatewayPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "badgeRadioLink",
   "source": "nfcBadge.radioPort",
   "target": "nfcReader.nfcLink",
   "description": "NFC radio link carrying the badge presentation."
  },
  {
   "name": "nfcCredentialFeed",
   "source": "nfcReader.credentialOut",
   "target": "credentialVerifier.credentialIn",
   "description": "Credential presented at the NFC reader, passed for authorisation."
  },
  {
   "name": "phoneBleLink",
   "source": "smartphone.blePort",
   "target": "bleReceiver.bleLink",
   "description": "BLE link from the smartphone to the lock."
  },
  {
   "name": "bleUnlockFeed",
   "source": "bleReceiver.unlockOut",
   "target": "credentialVerifier.unlockIn",
   "description": "Unlock command received over BLE, passed for authorisation."
  },
  {
   "name": "openGrantFeed",
   "source": "credentialVerifier.grantOut",
   "target": "lockController.grantIn",
   "description": "Open grant issued once a credential is authorised."
  },
  {
   "name": "openCommandFeed",
   "source": "lockController.openOut",
   "target": "lockActuator.openIn",
   "description": "Open command driving the bolt retraction."
  },
  {
   "name": "insideReleaseFeed",
   "source": "insideRelease.releaseOut",
   "target": "lockActuator.releaseIn",
   "description": "Mechanical inside release path that bypasses electronics and credentials."
  },
  {
   "name": "batteryFeed",
   "source": "batteryPack.powerOut",
   "target": "lockActuator.powerIn",
   "description": "Battery power supply to the actuator. Other electronic components are assumed to draw from the same supply."
  },
  {
   "name": "accessEventFeed",
   "source": "credentialVerifier.eventOut",
   "target": "accessLogger.eventIn",
   "description": "Access attempt events, granted or denied, sent to the logger."
  },
  {
   "name": "accessRecordFeed",
   "source": "accessLogger.recordOut",
   "target": "gatewayLink.recordIn",
   "description": "Stored access records passed to the gateway link for upload."
  },
  {
   "name": "lockUplink",
   "source": "gatewayLink.uplinkOut",
   "target": "gateway.lockPort",
   "description": "Lock-side gateway link carrying records up and access-rights updates down."
  },
  {
   "name": "cloudUplink",
   "source": "gateway.cloudPort",
   "target": "cloudAccessService.gatewayPort",
   "description": "Gateway-to-cloud link carrying access records and access-rights updates."
  },
  {
   "name": "rightsDownlink",
   "source": "gatewayLink.rightsOut",
   "target": "accessRightsStore.rightsIn",
   "description": "Access-rights updates received from the cloud, stored locally."
  },
  {
   "name": "rightsToVerifier",
   "source": "accessRightsStore.rightsOut",
   "target": "credentialVerifier.rightsIn",
   "description": "Current access rights used to authorise credentials."
  }
 ],
 "allocations": [
  {
   "requirement_id": "LK-1",
   "components": [
    "nfcReader",
    "credentialVerifier",
    "lockActuator"
   ],
   "rationale": "The NFC reader captures the badge, the credential verifier authorises it, and the actuator opens the lock. The reader is the most specific component for the presentation, and the verifier owns the authorisation decision."
  },
  {
   "requirement_id": "LK-2",
   "components": [
    "bleReceiver",
    "credentialVerifier",
    "lockActuator"
   ],
   "rationale": "The BLE receiver takes the smartphone command, the credential verifier authorises it, and the actuator opens the lock."
  },
  {
   "requirement_id": "LK-3",
   "components": [
    "lockController"
   ],
   "rationale": "The relock delay is a timing behaviour of the lock controller, which commands the actuator after an open event."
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
   "rationale": "The gateway link receives the updates from the cloud and the rights store applies them to local authorisation within the latency bound."
  },
  {
   "requirement_id": "LK-6",
   "components": [
    "batteryPack"
   ],
   "rationale": "Battery capacity and chemistry determine the number of openings the lock can support."
  },
  {
   "requirement_id": "LK-7",
   "components": [
    "insideRelease"
   ],
   "rationale": "A mechanical inside release that does not depend on any electronic component or credential satisfies the unconditional exit requirement."
  },
  {
   "requirement_id": "LK-8",
   "components": [
    "credentialVerifier"
   ],
   "rationale": "Clone and replay protection is performed when the verifier checks each presented credential."
  }
 ],
 "verifications": [
  {
   "name": "nfcBadgeAuthorisationTest",
   "requirement_ids": [
    "LK-1"
   ],
   "method": "test",
   "description": "Present authorised and unauthorised badges at the reader and confirm the lock opens only for authorised badges."
  },
  {
   "name": "bleUnlockCommandTest",
   "requirement_ids": [
    "LK-2"
   ],
   "method": "test",
   "description": "Send unlock commands from authorised and unauthorised smartphones over BLE and confirm the lock responds correctly."
  },
  {
   "name": "relockDelayMeasurement",
   "requirement_ids": [
    "LK-3"
   ],
   "method": "test",
   "description": "Measure the time from opening to automatic relock and confirm it is 5 seconds."
  },
  {
   "name": "accessRecordUploadTest",
   "requirement_ids": [
    "LK-4"
   ],
   "method": "test",
   "description": "Generate granted and denied attempts and confirm each record appears at the cloud service via the gateway."
  },
  {
   "name": "rightsUpdateLatencyTest",
   "requirement_ids": [
    "LK-5"
   ],
   "method": "test",
   "description": "Change access rights in the cloud and measure the time until the lock enforces the change; it must be no more than 1 minute."
  },
  {
   "name": "batteryEnduranceTest",
   "requirement_ids": [
    "LK-6"
   ],
   "method": "test",
   "description": "Run an accelerated open/close cycle until end of life and confirm at least 40,000 openings, or use an analysis of battery capacity and energy per opening."
  },
  {
   "name": "insideReleaseDemonstration",
   "requirement_ids": [
    "LK-7"
   ],
   "method": "demonstration",
   "description": "Demonstrate opening from the inside with no credential, with the electronics unpowered and with a flat battery."
  },
  {
   "name": "credentialSecurityAnalysis",
   "requirement_ids": [
    "LK-8"
   ],
   "method": "analysis",
   "description": "Analyse the credential protocol for cloning and replay resistance, and test replayed and cloned credentials against the verifier."
  }
 ],
 "assumptions": [
  "The NFC and BLE paths share a single credential verifier and actuator. Separate verification paths per modality were not required.",
  "The relock timer is in the lock controller and starts when the open command is issued. The 5-second delay is measured from the start of opening.",
  "Access rights are held in a local store so the lock can keep working when the gateway is offline. The 1-minute update latency is met by a push or short-interval pull via the gateway.",
  "Access records are buffered locally until the gateway accepts them. No maximum buffer size or retention period is specified.",
  "Anti-clone and anti-replay use per-credential challenge-response or rolling counters with cryptographic verification. The specific scheme is not stated in the requirements.",
  "The inside release is a purely mechanical path that bypasses the actuator's electronic control. It is assumed to exist only as a mechanical linkage to the bolt.",
  "The battery supplies all electronic components. The energy budget per opening is not specified, so the 40,000-opening target is treated as a design constraint.",
  "The gateway is external to the lock and is assumed to provide the network bridge. Its internal design is out of scope.",
  "The cloud access-control service is the authoritative source for access rights and the sink for access records.",
  "The door hardware (leaf, frame and bolt keep) is outside the system boundary. The lock actuator is assumed to drive a bolt that engages the existing keep.",
  "Timing and performance values are assumed to apply under nominal conditions unless otherwise specified."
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

