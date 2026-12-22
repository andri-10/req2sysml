# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. | functional | - | VerifyAssignment | missing | linked | unsatisfied |
| AGV-02 | Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. | functional | - | VerifyNavigation | missing | linked | unsatisfied |
| AGV-03 | Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. | functional | - | VerifyLifting | missing | linked | unsatisfied |
| AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. | functional | - | VerifyAisleDeconfliction | missing | linked | unsatisfied |
| AGV-05 | An AGV shall drive to a free charging station when its battery level falls below 20 %. | functional | - | VerifyCharging | missing | linked | unsatisfied |
| AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. | functional | - | VerifyReporting | missing | linked | unsatisfied |
| AGV-07 | An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. | functional | - | VerifyPersonStop | missing | linked | unsatisfied |
| AGV-08 | AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. | functional | - | VerifyMaxSpeed | missing | linked | unsatisfied |
| AGV-09 | The fleet shall handle at least 120 pallet movements per hour. | functional | - | VerifyThroughput | missing | linked | unsatisfied |
| AGV-10 | AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. | functional | - | VerifyAccuracy | missing | linked | unsatisfied |
| AGV-11 | If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. | functional | - | VerifyCommLoss | missing | linked | unsatisfied |

## Model-level findings

- **satisfy_declares_new_requirement**: line 193: 'satisfy requirement 'AGV-01' by agvFleet.fleetManager;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 194: 'satisfy requirement 'AGV-02' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 195: 'satisfy requirement 'AGV-03' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 196: 'satisfy requirement 'AGV-04' by agvFleet.fleetManager;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 197: 'satisfy requirement 'AGV-05' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 198: 'satisfy requirement 'AGV-06' by agvFleet.fleetManager;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 199: 'satisfy requirement 'AGV-07' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 200: 'satisfy requirement 'AGV-08' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 201: 'satisfy requirement 'AGV-09' by agvFleet;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 202: 'satisfy requirement 'AGV-10' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 203: 'satisfy requirement 'AGV-11' by agvFleet.agvs;' declares a new requirement instead of referencing an existing one
