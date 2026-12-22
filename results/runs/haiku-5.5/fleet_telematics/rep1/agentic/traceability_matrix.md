# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| FT-01 | The truck telematics unit shall report its position to the fleet backend every 60 seconds while the ignition is on. | functional | FleetTelematicsSystem::telematicsUnit | verifyPositionReportingInterval | linked | linked | - |
| FT-02 | The telematics system shall log the cargo temperature every 2 minutes. | functional | FleetTelematicsSystem::telematicsUnit | verifyTemperatureLoggingInterval | linked | linked | - |
| FT-03 | The telematics system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. | functional | FleetTelematicsSystem::cargoAlertService | verifyTemperatureExcursionAlert | linked | linked | - |
| FT-04 | The dispatcher interface shall display all trucks on a live map. | functional | FleetTelematicsSystem::dispatcherInterface | verifyDispatcherLiveMap | linked | linked | - |
| FT-05 | The system shall deliver new transport orders to drivers on the in-cab tablet. | functional | FleetTelematicsSystem::orderDispatchService | verifyTransportOrderDelivery | linked | linked | - |
| FT-06 | The telematics system shall download driving and rest times from the digital tachograph. | functional | FleetTelematicsSystem::telematicsUnit | verifyTachographDownload | linked | linked | - |
| FT-07 | The telematics system shall forward delivery confirmations to the customer TMS. | functional | FleetTelematicsSystem::tmsIntegrationAdapter | verifyDeliveryConfirmationForwarding | linked | linked | - |
| FT-08 | The telematics unit shall store up to 30 days of data while out of network coverage. | non-functional (reliability) | FleetTelematicsSystem::telematicsUnit | verifyOfflineDataStorage | linked | linked | - |
| FT-09 | The system shall not make driver location data outside working hours visible to dispatchers. | non-functional (privacy) | FleetTelematicsSystem::fleetTrackingService | verifyWorkingHoursLocationPrivacy | linked | linked | - |
| FT-10 | The fleet backend shall provide a REST API for integration with third-party TMS products. | non-functional (interoperability) | FleetTelematicsSystem::fleetApiGateway | verifyThirdPartyRestApi | linked | linked | - |
