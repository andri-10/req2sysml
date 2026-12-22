# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. | functional | CarParkSystem::spaceSensors | sensingAndDisplayTest | linked | linked | - |
| R-002 | The car park is open 24 hours a day. | functional | CarParkSystem::controller | operationTest | linked | linked | - |
| R-003 | The system shall show the number of free spaces per level on the display at the entrance of each level. | functional | CarParkSystem::controller; CarParkSystem::levelDisplays | sensingAndDisplayTest | linked | linked | - |
| R-004 | The system shall read the licence plate of each vehicle entering or leaving the car park. | functional | CarParkSystem::entryReader; CarParkSystem::exitReader | plateAndBarrierTest | linked | linked | - |
| R-005 | The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. | functional | CarParkSystem::controller; CarParkSystem::entryBarrier | plateAndBarrierTest | linked | linked | - |
| R-006 | Drivers shall be able to check the current number of free spaces in a mobile app before arriving. | functional | CarParkSystem::mobileApp | operationTest | linked | linked | - |
| R-007 | The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. | functional | CarParkSystem::controller; CarParkSystem::paymentInterface | operationTest | linked | linked | - |
| R-008 | Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. | functional | CarParkSystem::controller; CarParkSystem::levelDisplays | sensingAndDisplayTest | linked | linked | - |
| R-009 | Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. | functional | CarParkSystem::entryReader; CarParkSystem::exitReader | plateAndBarrierTest | linked | linked | - |
| R-010 | Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. | functional | CarParkSystem::spaceSensors | sensingAndDisplayTest | linked | linked | - |
| R-011 | Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. | functional | CarParkSystem::plateDataStore | plateAndBarrierTest | linked | linked | - |
