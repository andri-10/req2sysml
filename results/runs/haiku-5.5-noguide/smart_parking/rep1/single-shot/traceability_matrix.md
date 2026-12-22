# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 12
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. | functional | spaces | - | linked | missing | unverified |
| R-002 | The car park is open 24 hours a day. | functional | controller | - | linked | missing | unverified |
| R-003 | The system shall show the number of free spaces per level on the display at the entrance of each level. | functional | display | - | linked | missing | unverified |
| R-004 | The system shall read the licence plate of each vehicle entering or leaving the car park. | functional | entryPlateReader | - | linked | missing | unverified |
| R-005 | The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. | functional | entryBarrier | - | linked | missing | unverified |
| R-006 | Approximately 3,000 vehicles use the car park on a typical weekday. | functional | smartParkingSystem | - | linked | missing | unverified |
| R-007 | Drivers shall be able to check the current number of free spaces in a mobile app before arriving. | functional | mobileApp | - | linked | missing | unverified |
| R-008 | The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. | functional | controller | - | linked | missing | unverified |
| R-009 | Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. | functional | controller | - | linked | missing | unverified |
| R-010 | Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. | functional | entryPlateReader | - | linked | missing | unverified |
| R-011 | Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. | functional | spaces | - | linked | missing | unverified |
| R-012 | Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. | functional | plateStore | - | linked | missing | unverified |
