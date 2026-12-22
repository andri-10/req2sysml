# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall measure the soil moisture in each zone. | functional | IrrigationZone::moistureSensor | moistureAndValveTest | linked | linked | - |
| R-002 | The system shall open the valve of a zone when its soil moisture falls below the configured threshold. | functional | IrrigationSystem::control; IrrigationZone::valve | moistureAndValveTest | linked | linked | - |
| R-003 | The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. | functional | IrrigationSystem::control; IrrigationSystem::weather | irrigationScheduleTest | linked | linked | - |
| R-004 | The pump shall only run while at least one zone valve is open. | functional | IrrigationSystem::control; IrrigationSystem::pump | irrigationScheduleTest | linked | linked | - |
| R-005 | The system shall record the water volume used per zone and per day. | functional | IrrigationSystem::logger | consumptionRecordTest | linked | linked | - |
| R-006 | The farmer shall be able to view moisture levels and water consumption on a web dashboard. | functional | IrrigationSystem::dashboard; IrrigationSystem::logger | dashboardTest | linked | linked | - |
| R-007 | The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. | functional | IrrigationSystem::control; IrrigationSystem::flowSensor; IrrigationSystem::pump | burstAlarmTest | linked | linked | - |
| R-008 | Sensor nodes shall operate for at least two years on one battery set. | functional | IrrigationZone::moistureSensor | batteryEnduranceTest | linked | linked | - |
| R-009 | The dashboard should be simple enough for farmers with little computer experience. | functional | IrrigationSystem::dashboard | dashboardTest | linked | linked | - |
