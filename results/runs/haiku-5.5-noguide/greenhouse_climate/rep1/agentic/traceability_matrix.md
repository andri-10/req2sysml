# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The climate control system shall keep the greenhouse air temperature at the day and night setpoints chosen by the grower. | functional | ClimateControlSystem::climateComputer | - | linked | missing | unverified |
| R-002 | The climate control system shall open the roof vents when humidity is too high. | functional | ClimateControlSystem::ventDrive | - | linked | missing | unverified |
| R-003 | The climate control system shall close the energy screen at night. | functional | ClimateControlSystem::energyScreenDrive | - | linked | missing | unverified |
| CO2 | The climate control system shall dose CO2 during daylight when the vents are closed. | functional | ClimateControlSystem::co2Doser | - | linked | missing | unverified |
| CO2-2 | The climate control system shall allow the grower to change setpoints from the office PC. | functional | ClimateControlSystem::setpointEditor | - | linked | missing | unverified |
| CO2-3 | The climate control system should minimise its energy consumption. | non-functional (performance) | ClimateControlSystem::climateComputer | - | linked | missing | unverified |
| R-007 | The climate control system shall move the vents to a safe position if the climate computer fails. | non-functional (safety) | ClimateControlSystem::failsafeWatchdog | - | linked | missing | unverified |
| R-008 | The climate control software user screens should be clear and not overloaded. | non-functional (usability) | ClimateControlSystem::userInterface | - | linked | missing | unverified |

## Model-level findings

- **invalid_requirement_id**: top-level requirement temperatureSetpointControl has no ID
