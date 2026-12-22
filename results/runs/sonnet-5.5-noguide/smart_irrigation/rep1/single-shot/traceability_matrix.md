# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall measure the soil moisture in each zone. | functional | Orchard::zones | VerifyR001 | linked | linked | - |
| R-002 | The system shall open the valve of a zone when its soil moisture falls below the configured threshold. | functional | Orchard::controller | VerifyR002 | linked | linked | - |
| R-003 | The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. | functional | Orchard::controller | VerifyR003 | linked | linked | - |
| R-004 | The pump shall only run while at least one zone valve is open. | functional | Orchard::controller | VerifyR004 | linked | linked | - |
| R-005 | The system shall record the water volume used per zone and per day. | functional | Orchard::controller | VerifyR005 | linked | linked | - |
| R-006 | The farmer shall be able to view moisture levels and water consumption on a web dashboard. | functional | Orchard::dashboard | VerifyR006 | linked | linked | - |
| R-007 | The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. | functional | Orchard::controller | VerifyR007 | linked | linked | - |
| R-008 | Sensor nodes shall operate for at least two years on one battery set. | functional | Orchard::zones | VerifyR008 | linked | linked | - |
| R-009 | The dashboard should be simple enough for farmers with little computer experience. Assumed measurable proxy: any data view is reachable in at most 3 steps. | functional | Orchard::dashboard | VerifyR009 | linked | linked | - |
