# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. | functional | AgvFleetSystem::fleetManager | transportOrderAssignmentTest | linked | linked | - |
| AGV-02 | The AGV shall navigate to pick-up and drop-off locations without physical guide lines. | functional | AgvVehicle::navigationUnit | guidelineFreeNavigationDemo | linked | linked | - |
| AGV-03 | The AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. | functional | AgvVehicle::liftUnit | liftLoadRatingTest | linked | linked | - |
| AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. | functional | AgvFleetSystem::fleetManager | aisleOpposingDirectionAnalysis | linked | linked | - |
| AGV-05 | The AGV shall drive to a free charging station when its battery level falls below 20 %. | functional | AgvVehicle::batteryManager | lowBatteryChargingTest | linked | linked | - |
| AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. | functional | AgvFleetSystem::fleetManager | orderCompletionReportTest | linked | linked | - |
| AGV-07 | The AGV shall stop before contact when a person is detected within 1 m in its direction of travel. | non-functional (safety) | AgvVehicle::personDetectionSafety | personDetectionStopTest | linked | linked | - |
| AGV-08 | The AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. | non-functional (performance) | AgvVehicle::navigationUnit | speedLimitMeasurement | linked | linked | - |
| AGV-09 | The fleet shall handle at least 120 pallet movements per hour. | non-functional (performance) | AgvFleetSystem::fleetManager | throughputSimulation | linked | linked | - |
| AGV-10 | The AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. | non-functional (performance) | AgvVehicle::navigationUnit | dropOffAccuracyMeasurement | linked | linked | - |
| AGV-11 | If communication with the fleet manager is lost, the AGV shall stop safely and wait for reconnection. | non-functional (safety) | AgvVehicle::vehicleController | commsLossSafeStopTest | linked | linked | - |
