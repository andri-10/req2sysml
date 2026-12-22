# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall measure the soil moisture in each zone. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-002 | The system shall open the valve of a zone when its soil moisture falls below the configured threshold. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-003 | The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-004 | The pump shall only run while at least one zone valve is open. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-005 | The system shall record the water volume used per zone and per day. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-006 | The farmer shall be able to view moisture levels and water consumption on a web dashboard. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-007 | The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-008 | Sensor nodes shall operate for at least two years on one battery set. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-009 | The dashboard should be simple enough for farmers with little computer experience. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 202: 'satisfy requirement MeasureSoilMoisture by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 203: 'satisfy requirement OpenValveBelowThreshold by zone1;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 204: 'satisfy requirement OpenValveBelowThreshold by zone2;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 205: 'satisfy requirement OpenValveBelowThreshold by zone3;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 206: 'satisfy requirement OpenValveBelowThreshold by zone4;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 207: 'satisfy requirement OpenValveBelowThreshold by zone5;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 208: 'satisfy requirement OpenValveBelowThreshold by zone6;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 209: 'satisfy requirement SkipIrrigationOnRainForecast by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 210: 'satisfy requirement PumpOnlyWithOpenValve by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 211: 'satisfy requirement RecordWaterVolumePerZonePerDay by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 212: 'satisfy requirement ViewDataOnWebDashboard by dashboard;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 213: 'satisfy requirement StopPumpAndAlarmOnBurstPipe by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 214: 'satisfy requirement SensorNodeBatteryLife by zone1.sensorNode;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 215: 'satisfy requirement SensorNodeBatteryLife by zone2.sensorNode;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 216: 'satisfy requirement SensorNodeBatteryLife by zone3.sensorNode;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 217: 'satisfy requirement SensorNodeBatteryLife by zone4.sensorNode;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 218: 'satisfy requirement SensorNodeBatteryLife by zone5.sensorNode;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 219: 'satisfy requirement Sera by dashboard;' declares a new requirement instead of referencing an existing one
