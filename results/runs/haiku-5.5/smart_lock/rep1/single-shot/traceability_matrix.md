# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| LK-1 | The lock shall open when an authorised NFC badge is presented. | functional | SmartLock::actuator; SmartLock::controller; SmartLock::nfcReader | nfcUnlockTest | linked | linked | - |
| LK-2 | The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. | functional | SmartLock::actuator; SmartLock::bleModule; SmartLock::controller | bleUnlockTest | linked | linked | - |
| LK-3 | The lock shall relock automatically 5 seconds after opening. | functional | SmartLock::actuator | autoRelockTest | linked | linked | - |
| LK-4 | The lock shall record every access attempt and upload it via the gateway. | functional | SmartLock::controller; SmartLock::gateway | accessLoggingTest | linked | linked | - |
| LK-5 | Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. | functional | SmartLock::controller; SmartLock::gateway; cloudService | rightsUpdateLatencyTest | linked | linked | - |
| LK-6 | The battery shall last for at least 40,000 openings. | functional | SmartLock::battery | batteryLifeTest | linked | linked | - |
| LK-7 | The door shall always be openable from the inside without a credential. | functional | SmartLock::actuator; SmartLock::interiorHandle | interiorReleaseTest | linked | linked | - |
| LK-8 | Credentials shall be protected against cloning and replay attacks. | functional | SmartLock::bleModule; SmartLock::controller; SmartLock::nfcReader | credentialProtectionTest | linked | linked | - |
