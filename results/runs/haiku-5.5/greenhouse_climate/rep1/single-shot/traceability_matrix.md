# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. | functional | GreenhouseClimateControlSystem::airTemperatureSensor; GreenhouseClimateControlSystem::climateComputer; GreenhouseClimateControlSystem::heatingValve | testTemperatureSetpointControl | linked | linked | - |
| R-002 | The roof vents shall open when the humidity is too high. | functional | GreenhouseClimateControlSystem::climateComputer; GreenhouseClimateControlSystem::humiditySensor; GreenhouseClimateControlSystem::roofVents | testRoofVentHumidityOpening | linked | linked | - |
| R-003 | The energy screen shall close at night to reduce heat loss. | functional | GreenhouseClimateControlSystem::climateComputer; GreenhouseClimateControlSystem::daylightSensor; GreenhouseClimateControlSystem::energyScreen | testEnergyScreenNightClosing | linked | linked | - |
| R-004 | CO2 shall be dosed during daylight when the vents are closed. | functional | GreenhouseClimateControlSystem::climateComputer; GreenhouseClimateControlSystem::co2Doser; GreenhouseClimateControlSystem::daylightSensor; GreenhouseClimateControlSystem::roofVents | testCo2DosingDaylight | linked | linked | - |
| R-005 | The grower shall be able to change setpoints from the office PC. | functional | GreenhouseClimateControlSystem::climateComputer; GreenhouseClimateControlSystem::officePc | testSetpointChangeFromOfficePc | linked | linked | - |
| R-006 | The system should use as little energy as possible. | functional | GreenhouseClimateControlSystem::climateComputer | testMinimumEnergyUse | linked | linked | - |
| R-007 | If the climate computer fails, the vents shall move to a safe position. | functional | GreenhouseClimateControlSystem::climateComputer; GreenhouseClimateControlSystem::roofVents | testVentSafePositionOnFailure | linked | linked | - |
| R-008 | The screens of the software should be clear and not overloaded. | functional | GreenhouseClimateControlSystem::climateSoftware | testClearSoftwareScreens | linked | linked | - |
