# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AQ-01 | Each station shall measure NO2 and O3 concentrations. | functional | Station::gasSensor | verifyStationMeasurement | linked | linked | - |
| AQ-02 | Each station shall measure PM2.5 and PM10 concentrations. | functional | Station::particulateSensor | verifyStationMeasurement | linked | linked | - |
| AQ-03 | Stations shall transmit 10-minute averages to the data platform. | functional | Station::dataLogger; Station::transmitter | verifyStationMeasurement | linked | linked | - |
| AQ-04 | The data platform shall flag measurements that fail plausibility checks. | functional | DataPlatform::validator | verifyPlatformProcessing | linked | linked | - |
| AQ-05 | Validated hourly values shall be published on the open-data portal. | functional | DataPlatform::publisher; UrbanAirQualityNetwork::openDataPortal | verifyNetworkPublication | linked | linked | - |
| AQ-06 | The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³. | functional | DataPlatform::alerting | verifyPlatformProcessing | linked | linked | - |
| AQ-07 | Stations shall operate autonomously on solar power for at least 5 days without sunshine. | functional | Station::solarPower | verifyStationMeasurement | linked | linked | - |
| AQ-08 | Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value. | functional | Station::gasSensor | verifyStationMeasurement | linked | linked | - |
| AQ-09 | Stations shall buffer at least 7 days of data locally when the mobile network is unavailable. | functional | Station::dataLogger | verifyStationMeasurement | linked | linked | - |
| AQ-10 | Data exports shall follow the INSPIRE data specification for environmental monitoring facilities. | functional | UrbanAirQualityNetwork::openDataPortal | verifyNetworkPublication | linked | linked | - |
