# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| FT-01 | Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. | functional | telematicsUnit | VerifyReportPosition | linked | linked | - |
| FT-02 | The system shall log the cargo temperature every 2 minutes. | functional | telematicsUnit | VerifyLogCargoTemperature | linked | linked | - |
| FT-03 | The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. | functional | backend | VerifyAlertOnTemperatureExcursion | linked | linked | - |
| FT-04 | Dispatchers shall see all trucks on a live map. | functional | dispatcherConsole | VerifyShowLiveMap | linked | linked | - |
| FT-05 | Drivers shall receive new transport orders on the in-cab tablet. | functional | driverTablet | VerifyDeliverOrdersToDriver | linked | linked | - |
| FT-06 | The system shall download driving and rest times from the digital tachograph. | functional | tachograph | VerifyDownloadTachographData | linked | linked | - |
| FT-07 | Delivery confirmations shall be forwarded to the customer TMS. | functional | backend | VerifyForwardDeliveryConfirmation | linked | linked | - |
| FT-08 | The telematics unit shall store up to 30 days of data while out of network coverage. | functional | telematicsUnit | VerifyStoreDataOffline | linked | linked | - |
| FT-09 | Driver location data outside working hours shall not be visible to dispatchers. | functional | backend | VerifyRestrictLocationVisibility | linked | linked | - |
| FT-10 | The backend shall provide a REST API for integration with third-party TMS products. | functional | backend | VerifyProvideRestApi | linked | linked | - |
