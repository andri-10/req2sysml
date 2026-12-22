# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall equip each parking space with a sensor that detects whether a vehicle occupies it. | functional | CarParkManagementSystem::spaceSensor | verifySpaceOccupancyDetection | linked | linked | - |
| R-002 | The system shall show the number of free spaces per level on the display at the entrance of each level. | functional | CarParkManagementSystem::levelDisplay | verifyLevelFreeCountDisplay | linked | linked | - |
| R-003 | The system shall read the licence plate of each vehicle entering or leaving the car park. | functional | CarParkManagementSystem::plateReader | verifyPlateCapture | linked | linked | - |
| R-004 | The system shall keep the entry barrier closed when the car park is full, except for vehicles with a valid season ticket. | functional | CarParkManagementSystem::barrierController | verifyBarrierFullPolicy | linked | linked | - |
| R-005 | The system shall allow drivers to check the current number of free spaces in a mobile app before arriving. | functional | CarParkManagementSystem::mobileApp | verifyMobileAppFreeCount | linked | linked | - |
| R-006 | The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. | functional | CarParkManagementSystem::parkingSessionManager | verifyDurationTransmission | linked | linked | - |
| R-007 | The system shall update displayed occupancy figures no later than 5 seconds after a parking space changes state. | non-functional (other) | CarParkManagementSystem::occupancyManager | verifyOccupancyUpdateLatency | linked | linked | - |
| R-008 | The system shall recognise licence plates correctly in at least 98 percent of passages in daylight. | non-functional (other) | CarParkManagementSystem::plateReader | verifyDaylightRecognitionRate | linked | linked | - |
| R-009 | The system space sensors shall operate at ambient temperatures between -20 °C and 50 °C. | non-functional (environmental) | CarParkManagementSystem::spaceSensor | verifySensorEnvironmentalRange | linked | linked | - |
| R-010 | The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding. | non-functional (privacy) | CarParkManagementSystem::licencePlateRetentionManager | verifyPlateDataRetention | linked | linked | - |
