# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall measure the soil moisture in each of the six orchard zones. | functional | SmartOrchardIrrigation::soilMoistureSensorNodes | moistureMeasurementTest | linked | linked | - |
| R-002 | The system shall open the valve of a zone when the measured soil moisture of that zone falls below the configured threshold. | functional | SmartOrchardIrrigation::irrigationController; SmartOrchardIrrigation::zoneValveActuators | valveOpenThresholdTest | linked | linked | - |
| R-003 | The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. | functional | SmartOrchardIrrigation::irrigationController | rainSkipForecastTest | linked | linked | - |
| R-004 | The system shall run the pump only while at least one zone valve is open. | functional | SmartOrchardIrrigation::pumpController | pumpInterlockTest | linked | linked | - |
| R-005 | The system shall record the water volume used per zone and per day. | functional | SmartOrchardIrrigation::waterUsageLedger | dailyUsageRecordTest | linked | linked | - |
| R-006 | The system shall allow the farmer to view soil moisture levels and water consumption on a web dashboard. | functional | SmartOrchardIrrigation::farmerDashboard | dashboardViewDemonstration | linked | linked | - |
| R-007 | The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. | functional | SmartOrchardIrrigation::flowMonitor; SmartOrchardIrrigation::pumpController | burstPipeResponseTest | linked | linked | - |
| R-008 | The sensor nodes shall operate for at least two years on one battery set. | non-functional (reliability) | SmartOrchardIrrigation::soilMoistureSensorNodes | sensorBatteryLifeAnalysis | linked | linked | - |
| R-009 | The dashboard should be simple enough for farmers with little computer experience to use. | non-functional (usability) | SmartOrchardIrrigation::farmerDashboard | dashboardUsabilityDemonstration | linked | linked | - |
