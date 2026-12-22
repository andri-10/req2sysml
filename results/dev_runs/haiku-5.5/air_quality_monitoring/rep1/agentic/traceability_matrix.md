# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AQ-01 | The station shall measure NO2 and O3 concentrations. | functional | AirQualityMonitoringSystem::gasAnalyser | verifyGasMeasurement | linked | linked | - |
| AQ-02 | The station shall measure PM2.5 and PM10 concentrations. | functional | AirQualityMonitoringSystem::particulateMonitor | verifyParticulateMeasurement | linked | linked | - |
| AQ-03 | The station shall transmit 10-minute averages to the data platform. | functional | AirQualityMonitoringSystem::dataLogger; AirQualityMonitoringSystem::telemetryModem | verifyAveragingAndTransmission | linked | linked | - |
| AQ-04 | The data platform shall flag measurements that fail plausibility checks. | functional | AirQualityMonitoringSystem::dataValidator | verifyPlausibilityFlagging | linked | linked | - |
| AQ-05 | The data platform shall publish validated hourly values on the open-data portal. | functional | AirQualityMonitoringSystem::openDataPublisher | verifyHourlyPublication | linked | linked | - |
| AQ-06 | The platform shall alert the operator when the PM10 daily mean exceeds 50 µg/m³. | functional | AirQualityMonitoringSystem::alertService | verifyPm10Alert | linked | linked | - |
| AQ-07 | The station shall operate autonomously on solar power for at least 5 days without sunshine. | non-functional (reliability) | AirQualityMonitoringSystem::powerSystem | verifyAutonomousOperation | linked | linked | - |
| AQ-08 | The station shall keep measurement uncertainty for NO2 at the hourly limit value at or below 25 %. | non-functional (performance) | AirQualityMonitoringSystem::gasAnalyser | verifyNo2Uncertainty | linked | linked | - |
| AQ-09 | The station shall buffer at least 7 days of data locally when the mobile network is unavailable. | non-functional (reliability) | AirQualityMonitoringSystem::localDataBuffer | verifyLocalBuffering | linked | linked | - |
| AQ-10 | The system shall ensure that data exports follow the INSPIRE data specification for environmental monitoring facilities. | non-functional (interoperability) | AirQualityMonitoringSystem::openDataPublisher | inspectInspireCompliance | linked | linked | - |
