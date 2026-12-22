# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and for night. | functional | GreenhouseClimateSystem::climateComputer::setpointStore; GreenhouseClimateSystem::climateComputer::temperatureController | setpointTrackingTest | linked | linked | - |
| R-002 | The system shall open the roof vents when the humidity is too high. | functional | GreenhouseClimateSystem::climateComputer::ventController | humidityVentOpeningTest | linked | linked | - |
| R-003 | The system shall close the energy screen at night to reduce heat loss. | functional | GreenhouseClimateSystem::climateComputer::energyScreenController | nightScreenClosureTest | linked | linked | - |
| CO2 | The system shall dose CO2 during daylight when the vents are closed. | functional | GreenhouseClimateSystem::climateComputer::co2DosingController | daylightCo2DosingTest | linked | linked | - |
| CO2-2 | The system shall allow the grower to change setpoints from the office PC. | functional | GreenhouseClimateSystem::officeInterface | officeSetpointDemonstration | linked | linked | - |
| CO2-3 | The system should minimise its energy use. | non-functional (performance) | GreenhouseClimateSystem::climateComputer | energyUseAnalysis | linked | linked | - |
| R-007 | If the climate computer fails, the system shall move the vents to a safe position. | non-functional (safety) | GreenhouseClimateSystem::failSafeWatchdog | computerFailureFaultInjectionTest | linked | linked | - |
| R-008 | The system's software screens should be clear and not overloaded. | non-functional (usability) | GreenhouseClimateSystem::officeInterface | screenUsabilityInspection | linked | linked | - |
