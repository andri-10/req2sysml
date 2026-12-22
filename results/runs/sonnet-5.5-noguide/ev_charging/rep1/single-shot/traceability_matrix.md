# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EVC-001 | The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. | functional | controller | - | linked | missing | unverified |
| EVC-002 | The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. | functional | controller | - | linked | missing | unverified |
| EVC-003 | The station shall deliver DC charging power of up to 150 kW. | functional | powerModule | - | linked | missing | unverified |
| EVC-004 | The station shall measure the energy delivered in each session. | functional | energyMeter | - | linked | missing | unverified |
| EVC-005 | The display shall show the state of charge, the delivered energy and the elapsed time during charging. | functional | display | - | linked | missing | unverified |
| EVC-006 | The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. | functional | commUnit | - | linked | missing | unverified |
| EVC-007 | The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. | functional | controller | - | linked | missing | unverified |
| EVC-008 | The station shall interrupt charging within 100 ms when an insulation fault is detected. | functional | insulationMonitor | - | linked | missing | unverified |
| EVC-009 | The energy meter shall be calibration-law compliant (MID class B). | functional | energyMeter | - | linked | missing | unverified |
| EVC-010 | The station shall achieve an availability of at least 97 % per calendar year. | functional | chargingStationSystem | - | linked | missing | unverified |
| EVC-011 | The station shall operate at ambient temperatures from -25 °C to 45 °C. | functional | chargingStationSystem | - | linked | missing | unverified |
| EVC-012 | Communication with the CPO back-end shall use TLS with client certificates. | functional | commUnit | - | linked | missing | unverified |
| EVC-013 | User instructions on the display shall be available in at least English and German. | functional | display | - | linked | missing | unverified |
