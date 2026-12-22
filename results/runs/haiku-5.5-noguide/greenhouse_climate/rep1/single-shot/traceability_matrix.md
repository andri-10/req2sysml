# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 8
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. | functional | GreenhouseClimateContext::climateControlSystem | - | linked | missing | unverified |
| R-002 | The roof vents shall open when the humidity is too high. | functional | GreenhouseClimateContext::climateControlSystem | - | linked | missing | unverified |
| R-003 | The energy screen shall close at night to reduce heat loss. | functional | GreenhouseClimateContext::climateControlSystem | - | linked | missing | unverified |
| R-004 | CO2 shall be dosed during daylight when the vents are closed. | functional | GreenhouseClimateContext::climateControlSystem | - | linked | missing | unverified |
| R-005 | The grower shall be able to change setpoints from the office PC. | functional | GreenhouseClimateContext::officePC | - | linked | missing | unverified |
| R-006 | The system should use as little energy as possible. | functional | GreenhouseClimateContext::climateControlSystem | - | linked | missing | unverified |
| R-007 | If the climate computer fails, the vents shall move to a safe position. | functional | GreenhouseClimateContext::climateControlSystem | - | linked | missing | unverified |
| R-008 | The screens of the software should be clear and not overloaded. | functional | GreenhouseClimateContext::officePC | - | linked | missing | unverified |

## Model-level findings

- **dangling_verify**: line 267: verify of vcR001::obj::maintainAirTemperatureSetpoint outside a verification case
- **dangling_verify**: line 273: verify of vcR002::obj::openRoofVentsOnHighHumidity outside a verification case
- **dangling_verify**: line 279: verify of vcR003::obj::closeEnergyScreenAtNight outside a verification case
- **dangling_verify**: line 285: verify of vcR004::obj::dosCO2InDaylightWhenVentsClosed outside a verification case
- **dangling_verify**: line 291: verify of vcR005::obj::changeSetpointsFromOfficePC outside a verification case
- **dangling_verify**: line 297: verify of vcR006::obj::minimiseEnergyUse outside a verification case
- **dangling_verify**: line 303: verify of vcR007::obj::ventsSafeOnControllerFailure outside a verification case
- **dangling_verify**: line 309: verify of vcR008::obj::clearUncluttedSoftwareScreens outside a verification case
