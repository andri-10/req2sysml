# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| 4.9.5.1 | The ETCS on-board equipment shall be capable of sending train integrity information, detected by a system outside ETCS, to the trackside. | functional | EtcsOnboardEquipment::trainIntegrityManager | integrityReportingTest | linked | linked | - |
| 4.9.5.4 | The driver shall be able to manually confirm train integrity to the RBC, and this confirmation shall only be possible while the train is stationary. | functional | EtcsOnboardEquipment::trainIntegrityManager | stationaryConfirmationTest | linked | linked | - |
| 4.9.9.1 | The ETCS on-board equipment shall be capable of sending train data to the trackside after the driver confirms it, or when the train enters the RBC area. | functional | EtcsOnboardEquipment::trainDataReporter | trainDataTriggerDemonstration | linked | linked | - |
| 4.9.10.1 | The system shall support revoking a Movement Authority already issued to a train, performed co-operatively between the RBC and the train. | functional | EtcsOnboardEquipment::movementAuthorityManager | revocationCooperativeTest | linked | linked | - |
| 4.9.10.2 | The co-operative revocation of a Movement Authority shall be possible to a new target location proposed by the RBC. | functional | EtcsOnboardEquipment::movementAuthorityManager | revocationNewTargetTest | linked | linked | - |
| 4.9.10.3 | The ETCS on-board equipment shall check the proposed new target location for acceptance. | functional | EtcsOnboardEquipment::movementAuthorityManager | targetAcceptanceAnalysis | linked | linked | - |
| 4.9.10.4 | If the train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location. | functional | EtcsOnboardEquipment::movementAuthorityManager | targetRejectionTest | linked | linked | - |
| 4.9.12.1 | The train shall be able to automatically transition from one RBC area to another without driver intervention. | functional | EtcsOnboardEquipment::rbcHandoverController | automaticHandoverDemonstration | linked | linked | - |
| 4.9.12.2 | If the train is equipped with two operational radios, a transition from one RBC to another shall result in no performance penalty to train spacing or train speed. | non-functional (performance) | EtcsOnboardEquipment::radioChannelManager | twoRadioPerformanceAnalysis | linked | linked | - |
| 4.9.12.3 | If the train is equipped with only one operational radio, the train shall still be able to pass from one RBC to another, although this may result in a performance penalty. | non-functional (performance) | EtcsOnboardEquipment::radioChannelManager | singleRadioHandoverTest | linked | linked | - |
| 5.2.1.1 | If trainborne equipment failures compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. | non-functional (safety) | EtcsOnboardEquipment::trainSupervisionFailureMonitor | failureBrakeAnalysis | linked | linked | - |
| 5.2.1.2a | The occurrence of a failure shall be displayed on the Driver Machine Interface (DMI). | functional | EtcsOnboardEquipment::driverMachineInterface | failureDisplayInspection | linked | linked | - |
| 5.2.1.2c | In an ETCS configuration with RBC, the ETCS trainborne equipment shall, where possible, transmit the performance restriction to the RBC. | functional | EtcsOnboardEquipment::trainSupervisionFailureMonitor | restrictionTransmissionTest | linked | linked | - |
