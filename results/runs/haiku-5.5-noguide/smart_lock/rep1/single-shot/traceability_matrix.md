# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| LK-1 | The lock shall open when an authorised NFC badge is presented. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-2 | The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-3 | The lock shall relock automatically 5 seconds after opening. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-4 | The lock shall record every access attempt and upload it via the gateway. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-5 | Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-6 | The battery shall last for at least 40,000 openings. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-7 | The door shall always be openable from the inside without a credential. | functional | - | - | missing | missing | unsatisfied; unverified |
| LK-8 | Credentials shall be protected against cloning and replay attacks. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 119: 'satisfy requirement lk1OpenOnNfcBadge by smartLock.nfcReader;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 120: 'satisfy requirement lk2OpenOnBleCommand by smartLock.bleModule;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 121: 'satisfy requirement lk3RelockAfter5Seconds by smartLock.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 122: 'satisfy requirement lk4RecordAndUploadAccess by smartLock.accessLogger;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 123: 'satisfy requirement lk5RightsUpdateWithin1Minute by smartLock.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 124: 'satisfy requirement lk6BatteryOpenings40000 by smartLock.battery;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 125: 'satisfy requirement lk7InsideOpenWithoutCredential by smartLock.insideHandle;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 126: 'satisfy requirement lk8CredentialAntiCloning by smartLock.controller;' declares a new requirement instead of referencing an existing one
