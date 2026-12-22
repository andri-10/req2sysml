# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| WT-1 | The system shall dose hypochlorite proportionally to the measured water flow. | functional | ChlorinationControlSystem::controller; ChlorinationControlSystem::pump | - | linked | missing | unverified |
| WT-2 | The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. | functional | ChlorinationControlSystem::controller | - | linked | missing | unverified |
| WT-3 | The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. | functional | ChlorinationControlSystem::controller | - | linked | missing | unverified |
| WT-4 | The system shall warn the operator when the hypochlorite tank level falls below 15 %. | functional | ChlorinationControlSystem::controller | - | linked | missing | unverified |
| WT-5 | The system shall transmit measured values and alarms to the utility SCADA system. | functional | ChlorinationControlSystem::controller | - | linked | missing | unverified |
| WT-6 | Operators shall be able to switch between automatic and manual dosing on the local HMI. | functional | ChlorinationControlSystem::controller; ChlorinationControlSystem::hmi | - | linked | missing | unverified |
| WT-7 | Dosing shall stop automatically when the water flow is zero. | functional | ChlorinationControlSystem::controller; ChlorinationControlSystem::pump | - | linked | missing | unverified |
| WT-8 | The chlorine analyser shall have a measurement accuracy of +/-0.02 mg/L. | functional | ChlorinationControlSystem::analyser | - | linked | missing | unverified |
| WT-9 | Remote access to the controller shall be protected according to IEC 62443 security level 2. | functional | ChlorinationControlSystem::controller | - | linked | missing | unverified |
| WT-10 | Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. | functional | ChlorinationControlSystem::logger | - | linked | missing | unverified |
