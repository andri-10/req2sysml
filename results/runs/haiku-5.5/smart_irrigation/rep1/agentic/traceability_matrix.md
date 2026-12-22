# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall measure the soil moisture in each zone. | functional | IrrigationSystem::soilMoistureSensorNode | moistureMeasurementTest | linked | linked | - |
| R-002 | The system shall open the valve of a zone when the soil moisture of that zone falls below the configured threshold. | functional | IrrigationSystem::irrigationController; IrrigationSystem::zoneValve | valveOpenThresholdTest | linked | linked | - |
| R-003 | The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. | functional | IrrigationSystem::irrigationController | forecastSkipTest | linked | linked | - |
| R-004 | The system shall run the pump only while at least one zone valve is open. | functional | IrrigationSystem::irrigationController; IrrigationSystem::pumpUnit | pumpInterlockTest | linked | linked | - |
| R-005 | The system shall record the water volume used per zone and per day. | functional | IrrigationSystem::flowMeter; IrrigationSystem::waterUsageLogger | waterVolumeLoggingTest | linked | linked | - |
| R-006 | The system shall allow the farmer to view soil moisture levels and water consumption on a web dashboard. | functional | IrrigationSystem::farmerDashboard | dashboardViewDemo | linked | linked | - |
| R-007 | The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. | functional | IrrigationSystem::alarmIndicator; IrrigationSystem::flowMeter; IrrigationSystem::irrigationController; IrrigationSystem::pumpUnit | burstPipeResponseTest | linked | linked | - |
| R-008 | Sensor nodes shall operate for at least two years on one battery set. | non-functional (performance) | IrrigationSystem::soilMoistureSensorNode | batteryLifeAnalysis | linked | linked | - |
| R-009 | The system should provide a dashboard that is simple enough for farmers with little computer experience. | non-functional (usability) | IrrigationSystem::farmerDashboard | dashboardUsabilityDemo | linked | linked | - |
