# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| LK-1 | The smart lock shall open when an authorised NFC badge is presented. | functional | SmartLockSystem::credentialVerifier; SmartLockSystem::lockActuator; SmartLockSystem::nfcReader | nfcBadgeAuthorisationTest | linked | linked | - |
| LK-2 | The smart lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. | functional | SmartLockSystem::bleReceiver; SmartLockSystem::credentialVerifier; SmartLockSystem::lockActuator | bleUnlockCommandTest | linked | linked | - |
| LK-3 | The smart lock shall relock automatically 5 seconds after opening. | functional | SmartLockSystem::lockController | relockDelayMeasurement | linked | linked | - |
| LK-4 | The smart lock shall record every access attempt and upload the record via the gateway. | functional | SmartLockSystem::accessLogger; SmartLockSystem::gatewayLink | accessRecordUploadTest | linked | linked | - |
| LK-5 | The smart lock shall apply updated access rights within 1 minute of a change in the cloud access-control service. | non-functional (performance) | SmartLockSystem::accessRightsStore; SmartLockSystem::gatewayLink | rightsUpdateLatencyTest | linked | linked | - |
| LK-6 | The smart lock battery shall last for at least 40,000 openings. | non-functional (reliability) | SmartLockSystem::batteryPack | batteryEnduranceTest | linked | linked | - |
| LK-7 | The door shall always be openable from the inside without a credential. | non-functional (safety) | SmartLockSystem::insideRelease | insideReleaseDemonstration | linked | linked | - |
| LK-8 | The smart lock shall protect credentials against cloning and replay attacks. | non-functional (security) | SmartLockSystem::credentialVerifier | credentialSecurityAnalysis | linked | linked | - |
