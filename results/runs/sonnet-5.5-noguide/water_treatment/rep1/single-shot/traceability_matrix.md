# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| WT-1 | The system shall dose hypochlorite proportionally to the measured water flow. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-2 | The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-3 | The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-4 | The system shall warn the operator when the hypochlorite tank level falls below 15 %. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-5 | The system shall transmit measured values and alarms to the utility SCADA system. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-6 | Operators shall be able to switch between automatic and manual dosing on the local HMI. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-7 | Dosing shall stop automatically when the water flow is zero. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-8 | The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-9 | Remote access to the controller shall be protected according to IEC 62443 security level 2. | functional | - | - | missing | missing | unsatisfied; unverified |
| WT-10 | Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 161: 'satisfy requirement 'WT-1' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 162: 'satisfy requirement 'WT-2' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 163: 'satisfy requirement 'WT-3' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 164: 'satisfy requirement 'WT-4' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 165: 'satisfy requirement 'WT-5' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 166: 'satisfy requirement 'WT-6' by plant.chlorination.hmi;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 167: 'satisfy requirement 'WT-7' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 168: 'satisfy requirement 'WT-8' by plant.chlorination.analyser;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 169: 'satisfy requirement 'WT-9' by plant.chlorination.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 170: 'satisfy requirement 'WT-10' by plant.chlorination.logger;' declares a new requirement instead of referencing an existing one
