# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EVC-001 | The station shall authorise a charging session either by RFID card or by a remote start command from the CPO back-end. | functional | ChargingStation::chargingController | verifySessionAuthorisation | linked | linked | - |
| EVC-002 | The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. | functional | ChargingStation::vehicleCommModule | verifyIso15118Negotiation | linked | linked | - |
| EVC-003 | The station shall deliver DC charging power of up to 150 kW. | non-functional (performance) | ChargingStation::powerConversionUnit | verifyDcPowerRating | linked | linked | - |
| EVC-004 | The station shall measure the energy delivered in each session. | functional | ChargingStation::energyMeter | verifyEnergyMeasurement | linked | linked | - |
| EVC-005 | The station display shall show the state of charge, the delivered energy and the elapsed time during charging. | functional | ChargingStation::userInterface | verifyDisplayContent | linked | linked | - |
| EVC-006 | The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. | functional | ChargingStation::ocppGateway | verifyOcppReporting | linked | linked | - |
| EVC-007 | The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. | functional | ChargingStation::chargingController | verifySessionStop | linked | linked | - |
| EVC-008 | The station shall interrupt charging within 100 ms when an insulation fault is detected. | non-functional (safety) | ChargingStation::insulationMonitor; ChargingStation::powerConversionUnit | verifyInsulationInterruptTime | linked | linked | - |
| EVC-009 | The energy meter shall be calibration-law compliant, meeting MID class B. | non-functional (compliance) | ChargingStation::energyMeter | verifyMidClassB | linked | linked | - |
| EVC-010 | The station shall achieve an availability of at least 97 % per calendar year. | non-functional (reliability) | chargingStation | analyseAvailability | linked | linked | - |
| EVC-011 | The station shall operate at ambient temperatures from -25 °C to 45 °C. | non-functional (environmental) | ChargingStation::enclosure | testAmbientRange | linked | linked | - |
| EVC-012 | The station shall use TLS with client certificates for communication with the CPO back-end. | non-functional (security) | ChargingStation::ocppGateway | verifyTlsClientCertificates | linked | linked | - |
| EVC-013 | The station display shall present user instructions in at least English and German. | non-functional (usability) | ChargingStation::userInterface | inspectBilingualInstructions | linked | linked | - |
