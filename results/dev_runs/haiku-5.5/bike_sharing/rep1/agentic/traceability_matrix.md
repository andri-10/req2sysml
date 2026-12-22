# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| BS-01 | The system shall allow users to unlock a bike with the app or with a contactless card at the station terminal. | functional | BikeSharingSystem::customerApp; BikeSharingSystem::rentalService; BikeSharingSystem::stationTerminal | verifyUnlockViaAppAndCard | linked | linked | - |
| BS-02 | The system shall end a rental when the bike is locked into any docking point. | functional | BikeSharingSystem::dockingStation; BikeSharingSystem::rentalService | verifyRentalEndOnDocking | linked | linked | - |
| BS-03 | Docking stations shall charge the battery of each docked e-bike. | functional | BikeSharingSystem::dockingStation | verifyDockedBatteryCharging | linked | linked | - |
| BS-04 | The app shall show the number of available bikes and free docks at each station in real time. | functional | BikeSharingSystem::availabilityService | verifyRealTimeAvailability | linked | linked | - |
| BS-05 | The system shall charge the user through the external payment service provider (PSP) at the end of each rental. | functional | BikeSharingSystem::paymentAdapter | verifyEndOfRentalCharge | linked | linked | - |
| BS-06 | The system shall release a bike within 3 seconds after a valid unlock request. | non-functional (performance) | BikeSharingSystem::dockingStation | verifyBikeReleaseTime | linked | linked | - |
| BS-07 | The system shall provide at least 50 km of assisted range for a fully charged e-bike. | non-functional (performance) | BikeSharingSystem::ebike | verifyAssistedRange | linked | linked | - |
| BS-08 | The operator's systems shall never store payment card data. | non-functional (security) | BikeSharingSystem::paymentAdapter | verifyNoCardDataStorage | linked | linked | - |
| BS-09 | Stations and bikes shall be weatherproof to IP65. | non-functional (physical) | BikeSharingSystem::dockingStation; BikeSharingSystem::ebike | verifyIp65Rating | linked | linked | - |
