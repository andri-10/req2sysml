# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall equip each parking space with a sensor that detects whether a vehicle occupies it. | functional | SmartCarParkSystem::spaceSensor | verifySpaceDetection | linked | linked | - |
| R-002 | The system shall show the number of free spaces per level on the display at the entrance of each level. | functional | SmartCarParkSystem::levelDisplay; SmartCarParkSystem::occupancyManager | verifyLevelDisplay | linked | linked | - |
| R-003 | The system shall read the licence plate of each vehicle entering or leaving the car park. | functional | SmartCarParkSystem::plateReader | verifyPlateReading | linked | linked | - |
| R-004 | The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. | functional | SmartCarParkSystem::accessController; SmartCarParkSystem::entryBarrier | verifyFullBarrierBehaviour | linked | linked | - |
| R-005 | The system shall allow drivers to check the current number of free spaces in a mobile app before arriving. | functional | SmartCarParkSystem::mobileApp; SmartCarParkSystem::occupancyManager | verifyMobileAppCount | linked | linked | - |
| R-006 | The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. | functional | SmartCarParkSystem::parkingSessionManager | verifyDurationTransmission | linked | linked | - |
| R-007 | The system shall update displayed occupancy figures no later than 5 seconds after a space changes state. | non-functional (performance) | SmartCarParkSystem::occupancyManager | verifyUpdateLatency | linked | linked | - |
| R-008 | The system shall recognise licence plates correctly in at least 98 percent of passages in daylight. | non-functional (performance) | SmartCarParkSystem::plateReader | verifyRecognitionRate | linked | linked | - |
| R-009 | The space sensors shall operate at ambient temperatures between -20 °C and 50 °C. | non-functional (environmental) | SmartCarParkSystem::spaceSensor | verifySensorTemperatureRange | linked | linked | - |
| R-010 | The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding. | non-functional (privacy) | SmartCarParkSystem::parkingSessionManager | verifyPlateDataDeletion | linked | linked | - |
