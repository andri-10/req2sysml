# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| LK-1 | The lock shall open when an authorised NFC badge is presented. | functional | SmartDoorLock::credentialVerifier; SmartDoorLock::lockController; SmartDoorLock::nfcReader | verifyNfcUnlock | linked | linked | - |
| LK-2 | The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. | functional | SmartDoorLock::bleInterface; SmartDoorLock::credentialVerifier; SmartDoorLock::lockController | verifyBleUnlock | linked | linked | - |
| LK-3 | The lock shall relock automatically 5 seconds after opening. | functional | SmartDoorLock::lockController | verifyRelockDelay | linked | linked | - |
| LK-4 | The lock shall record every access attempt and upload the record via the gateway. | functional | SmartDoorLock::accessLogger; SmartDoorLock::gatewayLink | verifyAccessLogging | linked | linked | - |
| LK-5 | The lock shall apply updated access rights within 1 minute of a change in the cloud service. | non-functional (performance) | SmartDoorLock::accessRightsStore; SmartDoorLock::gatewayLink | verifyRightsLatency | linked | linked | - |
| LK-6 | The battery shall support at least 40,000 openings. | non-functional (reliability) | SmartDoorLock::batteryPack | verifyBatteryCycles | linked | linked | - |
| LK-7 | The lock shall keep the door openable from the inside without a credential at all times. | non-functional (safety) | SmartDoorLock::lockActuator | verifyInsideRelease | linked | linked | - |
| LK-8 | The lock shall protect credentials against cloning and replay attacks. | non-functional (security) | SmartDoorLock::credentialVerifier | verifyCredentialSecurity | linked | linked | - |
