# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. | functional | climateComputer | VerifyAirTemperatureSetpoint | linked | linked | - |
| R-002 | The greenhouse covers 2 hectares. | functional | greenhouseSite | VerifyGreenhouseArea | linked | linked | - |
| R-003 | The roof vents shall open when the humidity is too high. | functional | roofVent | VerifyVentsOpenOnHighHumidity | linked | linked | - |
| R-004 | The energy screen shall close at night to reduce heat loss. | functional | energyScreen | VerifyEnergyScreenClosesAtNight | linked | linked | - |
| R-005 | CO2 shall be dosed during daylight when the vents are closed. | functional | co2Doser | VerifyCo2DosingInDaylight | linked | linked | - |
| R-006 | Tomatoes are grown year-round. | functional | greenhouseSite | VerifyYearRoundTomatoes | linked | linked | - |
| R-007 | The grower shall be able to change setpoints from the office PC. | functional | officePC | VerifySetpointChangeFromOfficePC | linked | linked | - |
| R-008 | The system should use as little energy as possible. | functional | climateControl | VerifyMinimiseEnergyUse | linked | linked | - |
| R-009 | If the climate computer fails, the vents shall move to a safe position. | functional | roofVent | VerifyVentsSafeOnComputerFailure | linked | linked | - |
| R-010 | The screens of the software should be clear and not overloaded. | functional | officePC | VerifyClearUncluttereScreens | linked | linked | - |
