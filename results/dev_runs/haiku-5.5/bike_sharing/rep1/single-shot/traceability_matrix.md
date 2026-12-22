# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| BS-01 | Users shall be able to unlock a bike with the app or with a contactless card at the station terminal. | functional | RentalSystem::app; RentalSystem::station | unlockVerification | linked | linked | - |
| BS-02 | The system shall end a rental when the bike is locked into any docking point. | functional | RentalSystem::bike; RentalSystem::rentalCore; RentalSystem::station | rentalEndVerification | linked | linked | - |
| BS-03 | Docking stations shall charge the battery of each docked e-bike. | functional | RentalSystem::station | availabilityAndChargingVerification | linked | linked | - |
| BS-04 | The app shall show the number of available bikes and free docks at each station in real time. | functional | RentalSystem::app; RentalSystem::station | availabilityAndChargingVerification | linked | linked | - |
| BS-05 | The system shall charge the user through the PSP at the end of each rental. | functional | RentalSystem::psp; RentalSystem::rentalCore | rentalEndVerification | linked | linked | - |
| BS-06 | A bike shall be released within 3 seconds after a valid unlock request. | functional | RentalSystem::station | unlockVerification | linked | linked | - |
| BS-07 | A fully charged e-bike shall provide at least 50 km of assisted range. | functional | RentalSystem::bike | fleetPropertiesVerification | linked | linked | - |
| BS-08 | Payment card data shall never be stored by the operator's systems. | functional | RentalSystem::psp | availabilityAndChargingVerification | linked | linked | - |
| BS-09 | Stations and bikes shall be weatherproof to IP65. | functional | RentalSystem::bike; RentalSystem::station | fleetPropertiesVerification | linked | linked | - |
