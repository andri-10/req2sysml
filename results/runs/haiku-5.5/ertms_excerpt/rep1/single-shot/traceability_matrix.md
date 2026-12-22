# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| 4.9.5.1 | The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS | functional | EtcsSystem::externalIntegrity; EtcsSystem::onboard | trainIntegrityTest | linked | linked | - |
| 4.9.5.4 | The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. | functional | EtcsSystem::dmi; EtcsSystem::onboard | trainIntegrityTest | linked | linked | - |
| 4.9.9.1 | The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area | functional | EtcsSystem::onboard; EtcsSystem::rbc | trainDataTest | linked | linked | - |
| 4.9.10.1 | It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. | functional | EtcsSystem::onboard; EtcsSystem::rbc | maRevocationTest | linked | linked | - |
| 4.9.10.2 | The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. | functional | EtcsSystem::onboard; EtcsSystem::rbc | maRevocationTest | linked | linked | - |
| 4.9.10.3 | The new target location shall be checked for acceptance by the on board. | functional | EtcsSystem::onboard | maRevocationTest | linked | linked | - |
| 4.9.10.4 | If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. | functional | EtcsSystem::onboard | maRevocationTest | linked | linked | - |
| 4.9.12.1 | The train shall be able to automatically pass from one RBC area to another without driver intervention. | functional | EtcsSystem::onboard; EtcsSystem::rbc | rbcHandoverTest | linked | linked | - |
| 4.9.12.2 | If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). | functional | EtcsSystem::onboard | rbcHandoverTest | linked | linked | - |
| 4.9.12.3 | If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. | functional | EtcsSystem::onboard | rbcHandoverTest | linked | linked | - |
| 5.2.1.1 | If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. | functional | EtcsSystem::brakeSystem; EtcsSystem::onboard | trainborneFailureTest | linked | linked | - |
| 5.2.1.2a | The occurrence of a failure shall be displayed on the DMI. | functional | EtcsSystem::dmi | trainborneFailureTest | linked | linked | - |
| 5.2.1.2c | In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. | functional | EtcsSystem::onboard; EtcsSystem::rbc | trainborneFailureTest | linked | linked | - |
