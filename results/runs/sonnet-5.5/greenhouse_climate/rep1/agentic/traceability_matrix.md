# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. | functional | GreenhouseClimateControlSystem::climateController; GreenhouseClimateControlSystem::heatingSystem | temperatureSetpointTracking | linked | linked | - |
| R-002 | The system shall open the roof vents when the humidity is too high. | functional | GreenhouseClimateControlSystem::climateController; GreenhouseClimateControlSystem::roofVentActuator | humidityVentOpening | linked | linked | - |
| R-003 | The system shall close the energy screen at night to reduce heat loss. | functional | GreenhouseClimateControlSystem::climateController; GreenhouseClimateControlSystem::energyScreenActuator | nightScreenClosure | linked | linked | - |
| CO2 | The system shall dose CO2 during daylight when the vents are closed. | functional | GreenhouseClimateControlSystem::climateController; GreenhouseClimateControlSystem::co2Doser | co2DosingConditions | linked | linked | - |
| CO2-2 | The system shall allow the grower to change setpoints from the office PC. | functional | GreenhouseClimateControlSystem::growerInterface | remoteSetpointChange | linked | linked | - |
| CO2-3 | The system should use as little energy as possible. | non-functional (other) | GreenhouseClimateControlSystem::climateController | energyUseEvaluation | linked | linked | - |
| R-007 | If the climate computer fails, the system shall move the vents to a safe position. | non-functional (reliability) | GreenhouseClimateControlSystem::failsafeUnit; GreenhouseClimateControlSystem::roofVentActuator | controllerFailureSafeVents | linked | linked | - |
| R-008 | The software screens should be clear and not overloaded. | non-functional (usability) | GreenhouseClimateControlSystem::growerInterface | screenUsabilityReview | linked | linked | - |
