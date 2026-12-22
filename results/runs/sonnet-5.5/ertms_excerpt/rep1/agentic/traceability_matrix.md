# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| 4.9.5.1 | The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS. | functional | EtcsOnboardTrackside::trainIntegrityHandler | externalIntegrityForwardingTest | linked | linked | - |
| 4.9.5.4 | The ETCS shall allow the driver to confirm the train integrity to the RBC manually, and the confirmation shall require the train to be stationary. | functional | EtcsOnboardTrackside::trainIntegrityHandler | manualIntegrityConfirmationTest | linked | linked | - |
| 4.9.9.1 | The ETCS on-board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area. | functional | EtcsOnboardTrackside::trainDataHandler | trainDataTriggerTest | linked | linked | - |
| 4.9.10.1 | The ETCS shall allow a Movement Authority that has already been issued to a train to be revoked in a co-operative way between the RBC and the train. | functional | EtcsOnboardTrackside::maRevocationHandler | maRevocationTest | linked | linked | - |
| 4.9.10.2 | The ETCS shall allow the co-operative revocation of the Movement Authority to a new target location proposed by the RBC. | functional | EtcsOnboardTrackside::maRevocationHandler | maRevocationTest | linked | linked | - |
| 4.9.10.3 | The on-board shall check the new target location for acceptance. | functional | EtcsOnboardTrackside::maRevocationHandler | maRevocationTest | linked | linked | - |
| 4.9.10.4 | If a train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location. | functional | EtcsOnboardTrackside::maRevocationHandler | maRevocationTest | linked | linked | - |
| 4.9.12.1 | The train shall be able to pass automatically from one RBC area to another without driver intervention. | functional | EtcsOnboardTrackside::rbcTransitionManager | automaticHandoverTest | linked | linked | - |
| 4.9.12.2 | If the train is equipped with two operational radios, a transition from one RBC to another shall cause no performance penalty in train spacing and train speed. | non-functional (performance) | EtcsOnboardTrackside::radioCommunicationUnit; EtcsOnboardTrackside::rbcTransitionManager | twoRadioHandoverPerformanceTest | linked | linked | - |
| 4.9.12.3 | If the train is equipped with only one operational radio, the train shall still be able to pass from one RBC to another, possibly with a performance penalty. | non-functional (performance) | EtcsOnboardTrackside::rbcTransitionManager | singleRadioHandoverTest | linked | linked | - |
| 5.2.1.1 | If failures of the trainborne equipment compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. | functional | EtcsOnboardTrackside::onboardSupervisor | failureBrakeTest | linked | linked | - |
| 5.2.1.2a | The ETCS shall display the occurrence of a failure on the DMI. | functional | EtcsOnboardTrackside::dmi | failureDisplayTest | linked | linked | - |
| 5.2.1.2c | In ETCS with RBC, the ETCS trainborne equipment shall, if possible, transmit the restriction on performance to the RBC. | functional | EtcsOnboardTrackside::onboardSupervisor | restrictionReportTest | linked | linked | - |
