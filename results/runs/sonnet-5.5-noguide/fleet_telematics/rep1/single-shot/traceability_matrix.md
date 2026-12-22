# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| FT-01 | Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. | functional | - | PositionReportingTest | missing | linked | unsatisfied |
| FT-02 | The system shall log the cargo temperature every 2 minutes. | functional | - | TemperatureLoggingTest | missing | linked | unsatisfied |
| FT-03 | The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. | functional | - | TemperatureAlertTest | missing | linked | unsatisfied |
| FT-04 | Dispatchers shall see all trucks on a live map. | functional | - | LiveMapTest | missing | linked | unsatisfied |
| FT-05 | Drivers shall receive new transport orders on the in-cab tablet. | functional | - | OrderDeliveryTest | missing | linked | unsatisfied |
| FT-06 | The system shall download driving and rest times from the digital tachograph. | functional | - | TachographDownloadTest | missing | linked | unsatisfied |
| FT-07 | Delivery confirmations shall be forwarded to the customer TMS. | functional | - | DeliveryConfirmationTest | missing | linked | unsatisfied |
| FT-08 | The telematics unit shall store up to 30 days of data while out of network coverage. | functional | - | OfflineStorageTest | missing | linked | unsatisfied |
| FT-09 | Driver location data outside working hours shall not be visible to dispatchers. | functional | - | LocationPrivacyTest | missing | linked | unsatisfied |
| FT-10 | The backend shall provide a REST API for integration with third-party TMS products. | functional | - | RestApiTest | missing | linked | unsatisfied |

## Model-level findings

- **satisfy_declares_new_requirement**: line 134: 'satisfy requirement positionReportingSat : positionReporting by fleetSystem.trucks.telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 135: 'satisfy requirement temperatureLoggingSat : temperatureLogging by fleetSystem.trucks.telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 136: 'satisfy requirement temperatureAlertSat : temperatureAlert by fleetSystem.alerts;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 137: 'satisfy requirement liveMapSat : liveMap by fleetSystem.liveMap;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 138: 'satisfy requirement orderDeliverySat : orderDelivery by fleetSystem.trucks.tablet;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 139: 'satisfy requirement tachographDownloadSat : tachographDownload by fleetSystem.trucks.telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 140: 'satisfy requirement deliveryConfirmationSat : deliveryConfirmationForwarding by fleetSystem.backend;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 141: 'satisfy requirement offlineStorageSat : offlineStorage by fleetSystem.trucks.telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 142: 'satisfy requirement locationPrivacySat : locationPrivacy by fleetSystem.accessControl;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 143: 'satisfy requirement restApiSat : restApi by fleetSystem.restApiService;' declares a new requirement instead of referencing an existing one
