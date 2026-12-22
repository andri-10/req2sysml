# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| 4.9.5.1 | The ETCS on-board shall be capable of sending train integrity information, detected by a system outside ETCS, to the trackside. | functional | EtcsOnboard::trainIntegrityManager | integrityReportingTest | linked | linked | - |
| 4.9.5.4 | The driver shall be able to manually confirm the train integrity to the RBC, and this confirmation shall only be possible while the train is stationary. | functional | EtcsOnboard::trainIntegrityManager | driverConfirmationStationaryTest | linked | linked | - |
| 4.9.9.1 | The ETCS on-board shall be capable of sending train data to the trackside after driver confirmation or when entering an RBC area. | functional | EtcsOnboard::trainDataReporter | trainDataTriggerTest | linked | linked | - |
| 4.9.10.1 | The system shall support revoking an already issued Movement Authority for a train, in a co-operative way between the RBC and the train. | functional | EtcsOnboard::movementAuthorityManager | maRevocationCooperativeTest | linked | linked | - |
| 4.9.10.2 | The co-operative revocation of the Movement Authority shall be possible to a new target location proposed by the RBC. | functional | EtcsOnboard::movementAuthorityManager | maRevocationCooperativeTest | linked | linked | - |
| 4.9.10.3 | The ETCS on-board shall check the proposed new target location for acceptance. | functional | EtcsOnboard::movementAuthorityManager | maRevocationAcceptanceTest | linked | linked | - |
| 4.9.10.4 | If the train cannot stop at the proposed new target location, the train shall reject the revocation request and keep the old target location. | functional | EtcsOnboard::movementAuthorityManager | maRevocationAcceptanceTest | linked | linked | - |
| 4.9.12.1 | The train shall be able to automatically transition from one RBC area to another without driver intervention. | functional | EtcsOnboard::rbcTransitionManager | rbcTransitionTest | linked | linked | - |
| 4.9.12.2 | If the train is equipped with two operational radios, a transition from one RBC to another shall incur no performance penalty in train spacing or train speed. | non-functional (performance) | EtcsOnboard::radioManager | dualRadioTransitionAnalysis | linked | linked | - |
| 4.9.12.3 | If the train is equipped with only one operational radio, a transition from one RBC to another shall still be possible, although it may result in a performance penalty. | functional | EtcsOnboard::rbcTransitionManager | rbcTransitionTest | linked | linked | - |
| 5.2.1.1 | If trainborne equipment failures compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. | non-functional (safety) | EtcsOnboard::failureSupervisor | failureBrakeTest | linked | linked | - |
| 5.2.1.2a | The ETCS trainborne equipment shall display the occurrence of a failure on the DMI. | functional | EtcsOnboard::driverInterface | failureDisplayInspection | linked | linked | - |
| 5.2.1.2c | In ETCS with RBC, the restriction on performance shall, if possible, be transmitted to the RBC. | functional | EtcsOnboard::failureSupervisor | restrictionReportingTest | linked | linked | - |
