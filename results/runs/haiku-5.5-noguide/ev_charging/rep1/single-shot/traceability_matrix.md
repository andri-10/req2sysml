# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EVC-001 | The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-002 | The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-003 | The station shall deliver DC charging power of up to 150 kW. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-004 | The station shall measure the energy delivered in each session. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-005 | The display shall show the state of charge, the delivered energy and the elapsed time during charging. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-006 | The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-007 | The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-008 | The station shall interrupt charging within 100 ms when an insulation fault is detected. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-009 | The energy meter shall be calibration-law compliant (MID class B). | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-010 | The station shall achieve an availability of at least 97 % per calendar year. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-011 | The station shall operate at ambient temperatures from -25 °C to 45 °C. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-012 | Communication with the CPO back-end shall use TLS with client certificates. | functional | - | - | missing | missing | unsatisfied; unverified |
| EVC-013 | User instructions on the display shall be available in at least English and German. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 238: 'satisfy requirement authoriseSession by dcFastChargingStation.authorisationModule;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 239: 'satisfy requirement negotiateChargingParameters by dcFastChargingStation.iso15118Controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 240: 'satisfy requirement dcChargingPower by dcFastChargingStation.powerConverter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 241: 'satisfy requirement measureEnergy by dcFastChargingStation.energyMeter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 242: 'satisfy requirement displaySessionState by dcFastChargingStation.display;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 243: 'satisfy requirement reportToCPO by dcFastChargingStation.ocppGateway;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 244: 'satisfy requirement stopEnergyTransfer by dcFastChargingStation.stopControl;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 245: 'satisfy requirement insulationFaultInterrupt by dcFastChargingStation.insulationMonitor;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 246: 'satisfy requirement meterCalibrationCompliance by dcFastChargingStation.energyMeter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 247: 'satisfy requirement availability by dcFastChargingStation;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 248: 'satisfy requirement operatingTemperature by dcFastChargingStation;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 249: 'satisfy requirement secureCPOCommunication by dcFastChargingStation.tlsChannel;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 250: 'satisfy requirement multilingualInstructions by dcFastChargingStation.display;' declares a new requirement instead of referencing an existing one
