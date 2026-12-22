# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each transport order to an available AGV. | functional | AgvPalletTransportSystem::communicationLink; AgvPalletTransportSystem::fleetManager | AgvPalletTransportSystem::transportOrderAssignmentTest | linked | linked | - |
| AGV-02 | Each AGV shall navigate to pick-up and drop-off locations without requiring physical guide lines. | functional | AgvPalletTransportSystem::navigationUnit | AgvPalletTransportSystem::guideLessNavigationDemo | linked | linked | - |
| AGV-03 | Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. | functional | AgvPalletTransportSystem::liftingUnit | AgvPalletTransportSystem::liftCapacityTest | linked | linked | - |
| AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. | non-functional (safety) | AgvPalletTransportSystem::fleetManager | AgvPalletTransportSystem::aisleDirectionExclusionAnalysis | linked | linked | - |
| AGV-05 | An AGV shall drive to a free charging station when its battery level falls below 20 %. | functional | batteryManager | AgvPalletTransportSystem::lowBatteryChargingTest | linked | linked | - |
| AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. | functional | AgvPalletTransportSystem::fleetManager | AgvPalletTransportSystem::completionReportingTest | linked | linked | - |
| AGV-07 | An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. | non-functional (safety) | AgvPalletTransportSystem::personDetectionSensor; AgvPalletTransportSystem::safetyMonitor | AgvPalletTransportSystem::personStopDemonstration | linked | linked | - |
| AGV-08 | Each AGV shall travel at a maximum speed of 2 m/s when unloaded and at a maximum speed of 1.2 m/s when loaded. | non-functional (performance) | AgvPalletTransportSystem::driveUnit | AgvPalletTransportSystem::speedLimitTest | linked | linked | - |
| AGV-09 | The fleet shall handle at least 120 pallet movements per hour. | non-functional (performance) | AgvPalletTransportSystem::fleetManager | AgvPalletTransportSystem::fleetThroughputTest | linked | linked | - |
| AGV-10 | Each AGV shall position pallets at drop-off locations with an accuracy of ±10 mm. | non-functional (performance) | AgvPalletTransportSystem::liftingUnit; AgvPalletTransportSystem::navigationUnit | AgvPalletTransportSystem::palletPositioningAccuracyTest | linked | linked | - |
| AGV-11 | If communication between an AGV and the fleet manager is lost, the AGV shall stop safely and wait for reconnection. | non-functional (safety) | AgvPalletTransportSystem::communicationLink; AgvPalletTransportSystem::safetyMonitor | AgvPalletTransportSystem::commLossSafeStopTest | linked | linked | - |
