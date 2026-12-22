# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall measure the soil moisture in each zone. | functional | SmartIrrigationSystem::soilMoistureSensor | verifyMoistureMeasurement | linked | linked | - |
| R-002 | The system shall open the valve of a zone when the soil moisture of that zone falls below the configured threshold. | functional | SmartIrrigationSystem::irrigationController; SmartIrrigationSystem::zoneValve | verifyThresholdValveOpening | linked | linked | - |
| R-003 | The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. | functional | SmartIrrigationSystem::irrigationController | verifyRainForecastSkip | linked | linked | - |
| R-004 | The system shall run the pump only while at least one zone valve is open. | functional | SmartIrrigationSystem::irrigationController | verifyPumpOnlyWithOpenValve | linked | linked | - |
| R-005 | The system shall record the water volume used per zone and per day. | functional | SmartIrrigationSystem::waterUsageLog | verifyUsageRecording | linked | linked | - |
| R-006 | The system shall provide a web dashboard on which the farmer can view moisture levels and water consumption. | functional | SmartIrrigationSystem::webDashboard | verifyDashboardContent | linked | linked | - |
| R-007 | The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. | functional | SmartIrrigationSystem::flowMeter; SmartIrrigationSystem::irrigationController | verifyBurstPipeResponse | linked | linked | - |
| R-008 | The sensor nodes shall operate for at least two years on one battery set. | non-functional (environmental) | SmartIrrigationSystem::soilMoistureSensor | verifyBatteryLife | linked | linked | - |
| R-009 | The dashboard should be simple enough for farmers with little computer experience to use. | non-functional (usability) | SmartIrrigationSystem::webDashboard | verifyDashboardUsability | linked | linked | - |
