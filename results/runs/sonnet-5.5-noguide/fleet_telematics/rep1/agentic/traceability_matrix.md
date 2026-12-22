# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| FT-01 | Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. | functional | FleetTelematicsSystem::telematicsUnit; FleetTelematicsSystem::telemetryService | verifyPositionInterval | linked | linked | - |
| FT-02 | The system shall log the cargo temperature every 2 minutes. | functional | FleetTelematicsSystem::telematicsUnit | verifyTemperatureLoggingInterval | linked | linked | - |
| FT-03 | The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. | functional | FleetTelematicsSystem::alertService | verifyTemperatureAlert | linked | linked | - |
| FT-04 | The system shall display all trucks to dispatchers on a live map. | functional | FleetTelematicsSystem::dispatcherConsole | verifyLiveMap | linked | linked | - |
| FT-05 | The system shall deliver new transport orders to drivers on the in-cab tablet. | functional | FleetTelematicsSystem::inCabTablet; FleetTelematicsSystem::orderService | verifyOrderDelivery | linked | linked | - |
| FT-06 | The system shall download driving and rest times from the digital tachograph. | functional | FleetTelematicsSystem::telematicsUnit | verifyTachographDownload | linked | linked | - |
| FT-07 | The system shall forward delivery confirmations to the customer TMS. | functional | FleetTelematicsSystem::orderService; FleetTelematicsSystem::tmsIntegrationApi | verifyDeliveryForwarding | linked | linked | - |
| FT-08 | The telematics unit shall store up to 30 days of data while out of network coverage. | non-functional (reliability) | FleetTelematicsSystem::telematicsUnit | verifyOfflineStorage | linked | linked | - |
| FT-09 | The system shall not make driver location data outside working hours visible to dispatchers. | non-functional (privacy) | FleetTelematicsSystem::visibilityFilter | verifyLocationPrivacy | linked | linked | - |
| FT-10 | The backend shall provide a REST API for integration with third-party TMS products. | non-functional (interoperability) | FleetTelematicsSystem::tmsIntegrationApi | verifyRestApi | linked | linked | - |
