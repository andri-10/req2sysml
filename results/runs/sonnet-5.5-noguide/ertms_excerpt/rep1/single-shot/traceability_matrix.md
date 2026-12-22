# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| 4.9.5.1 | The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.5.4 | The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.9.1 | The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.10.1 | It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.10.2 | The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.10.3 | The new target location shall be checked for acceptance by the on board. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.10.4 | If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.12.1 | The train shall be able to automatically pass from one RBC area to another without driver intervention. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.12.2 | If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 4.9.12.3 | If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 5.2.1.1 | If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 5.2.1.2a | The occurrence of a failure shall be displayed on the DMI. [M] | functional | - | - | missing | missing | unsatisfied; unverified |
| 5.2.1.2c | In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. [M] | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 218: 'satisfy Requirements::integrityInfoToTrackside by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 219: 'satisfy Requirements::manualIntegrityConfirmation by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 220: 'satisfy Requirements::sendTrainData by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 221: 'satisfy Requirements::cooperativeRevocation by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 222: 'satisfy Requirements::revocationToNewTarget by etcs.trackside;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 223: 'satisfy Requirements::newTargetAcceptanceCheck by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 224: 'satisfy Requirements::rejectKeepOldTarget by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 225: 'satisfy Requirements::automaticRbcHandover by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 226: 'satisfy Requirements::twoRadiosNoPenalty by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 227: 'satisfy Requirements::oneRadioHandoverPossible by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 228: 'satisfy Requirements::safetyFailureBrake by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 229: 'satisfy Requirements::failureDisplayedOnDmi by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 230: 'satisfy Requirements::restrictionToRbc by etcs.onBoard;' declares a new requirement instead of referencing an existing one
- **dangling_verify**: line 236: verify 'Requirements::integrityInfoToTrackside;' does not resolve to a requirement
- **dangling_verify**: line 240: verify 'Requirements::manualIntegrityConfirmation;' does not resolve to a requirement
- **dangling_verify**: line 244: verify 'Requirements::sendTrainData;' does not resolve to a requirement
- **dangling_verify**: line 248: verify 'Requirements::cooperativeRevocation;' does not resolve to a requirement
- **dangling_verify**: line 252: verify 'Requirements::revocationToNewTarget;' does not resolve to a requirement
- **dangling_verify**: line 256: verify 'Requirements::newTargetAcceptanceCheck;' does not resolve to a requirement
- **dangling_verify**: line 260: verify 'Requirements::rejectKeepOldTarget;' does not resolve to a requirement
- **dangling_verify**: line 264: verify 'Requirements::automaticRbcHandover;' does not resolve to a requirement
- **dangling_verify**: line 268: verify 'Requirements::twoRadiosNoPenalty;' does not resolve to a requirement
- **dangling_verify**: line 272: verify 'Requirements::oneRadioHandoverPossible;' does not resolve to a requirement
- **dangling_verify**: line 276: verify 'Requirements::safetyFailureBrake;' does not resolve to a requirement
- **dangling_verify**: line 280: verify 'Requirements::failureDisplayedOnDmi;' does not resolve to a requirement
- **dangling_verify**: line 284: verify 'Requirements::restrictionToRbc;' does not resolve to a requirement
