# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| LK-1 | The lock shall open when an authorised NFC badge is presented. | functional | LockUnit::accessController; LockUnit::nfcReader | nfcOpenTest | linked | linked | - |
| LK-2 | The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. | functional | LockUnit::accessController; LockUnit::bleRadio | bleOpenTest | linked | linked | - |
| LK-3 | The lock shall relock automatically 5 seconds after opening. | functional | LockUnit::accessController | relockTimingTest | linked | linked | - |
| LK-4 | The lock shall record every access attempt and upload it via the gateway. | functional | LockUnit::accessLogger; SmartLockSystem::gateway | accessLogUploadTest | linked | linked | - |
| LK-5 | The system shall apply updated access rights to the lock within 1 minute of a change in the cloud service. | non-functional (performance) | LockUnit::accessController; SmartLockSystem::gateway | rightsPropagationTest | linked | linked | - |
| LK-6 | The lock battery shall last for at least 40,000 openings. | non-functional (environmental) | LockUnit::battery | batteryLifeAnalysis | linked | linked | - |
| LK-7 | The door shall always be openable from the inside without a credential. | non-functional (safety) | LockUnit::insideRelease | insideReleaseDemonstration | linked | linked | - |
| LK-8 | The system shall protect credentials against cloning and replay attacks. | non-functional (security) | LockUnit::accessController | securityAnalysisAndPenTest | linked | linked | - |
