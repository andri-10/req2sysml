# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 12
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| DM-1 | The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-2 | The drone shall capture thermal images of the pipeline during flight. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-3 | The system shall detect temperature anomalies that indicate possible leaks. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-4 | Detected anomalies shall be transmitted to the ground control station together with their GNSS position. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-5 | The drone shall return to the launch point automatically when the battery charge drops below 25 %. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-6 | The drone shall return to the launch point if the datalink is lost for more than 10 seconds. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-7 | The operator shall be able to abort the mission from the ground control station at any time. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-8 | The drone shall have a flight endurance of at least 40 minutes with the thermal payload. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-9 | The datalink shall have a range of at least 5 km in line of sight. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-10 | The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-11 | The drone shall be operable in wind speeds up to 12 m/s. | functional | - | - | missing | missing | unsatisfied; unverified |
| DM-12 | The drone shall not exceed a flight altitude of 120 m above ground level. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 121: 'satisfy requirement flyRoute by navigation;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 122: 'satisfy requirement flyRoute by flightController;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 123: 'satisfy requirement captureThermal by thermalCamera;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 124: 'satisfy requirement detectAnomaly by anomalyDetector;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 125: 'satisfy requirement transmitAnomaly by datalink;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 126: 'satisfy requirement returnOnLowBattery by flightController;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 127: 'satisfy requirement returnOnLowBattery by drone;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 128: 'satisfy requirement returnOnDatalinkLoss by flightController;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 129: 'satisfy requirement returnOnDatalinkLoss by datalink;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 130: 'satisfy requirement operatorAbort by groundControlStation;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 131: 'satisfy requirement endurance by drone;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 132: 'satisfy requirement datalinkRangeReq by datalink;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 133: 'satisfy requirement avoidObstacles by obstacleAvoidance;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 134: 'satisfy requirement windOperability by drone;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 135: 'satisfy requirement altitudeLimit by flightController;' declares a new requirement instead of referencing an existing one
