# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. | functional | FleetManager::orderManager | orderAssignmentTest | linked | linked | - |
| AGV-02 | Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. | functional | Agv::navigationUnit | guidelessNavigationDemo | linked | linked | - |
| AGV-03 | Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. | functional | Agv::loadHandler | palletLoadTest | linked | linked | - |
| AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. | functional | FleetManager::trafficManager | opposingTrafficSimulation | linked | linked | - |
| AGV-05 | An AGV shall drive to a free charging station when its battery level falls below 20 %. | functional | Agv::navigationUnit; Agv::powerManager; agvFleetSystem::chargingStation | lowBatteryChargingTest | linked | linked | - |
| AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. | functional | FleetManager::orderManager | orderAssignmentTest | linked | linked | - |
| AGV-07 | An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. | non-functional (safety) | Agv::driveUnit; Agv::safetyController | personStopTest | linked | linked | - |
| AGV-08 | AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. | non-functional (performance) | Agv::driveUnit | speedLimitTest | linked | linked | - |
| AGV-09 | The fleet shall handle at least 120 pallet movements per hour. | non-functional (performance) | agvFleetSystem::agv; agvFleetSystem::fleetManager | throughputSimulation | linked | linked | - |
| AGV-10 | AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. | non-functional (performance) | Agv::loadHandler; Agv::navigationUnit | positioningAccuracyTest | linked | linked | - |
| AGV-11 | If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. | non-functional (safety) | Agv::commUnit; Agv::safetyController | commLossTest | linked | linked | - |
