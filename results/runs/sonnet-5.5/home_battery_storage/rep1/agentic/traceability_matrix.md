# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| BESS-01 | The system shall charge the battery from PV surplus that would otherwise be exported to the grid. | functional | HomeBatteryEnergyStorageSystem::energyManager; HomeBatteryEnergyStorageSystem::hybridInverter | feedInSurplusChargeTest | linked | linked | - |
| BESS-02 | The system shall discharge the battery to cover household consumption when PV production is insufficient. | functional | HomeBatteryEnergyStorageSystem::energyManager; HomeBatteryEnergyStorageSystem::hybridInverter | dischargeCoverageTest | linked | linked | - |
| BESS-03 | During a grid outage, the system shall supply backup power to the essential-loads circuit. | functional | HomeBatteryEnergyStorageSystem::hybridInverter; HomeBatteryEnergyStorageSystem::transferSwitch | gridOutageBackupTest | linked | linked | - |
| BESS-04 | The system shall allow the owner to view the state of charge and energy flows in the app. | functional | HomeBatteryEnergyStorageSystem::energyManager; HomeBatteryEnergyStorageSystem::ownerApp | appDisplayDemonstration | linked | linked | - |
| BESS-05 | The battery shall have a usable capacity of at least 10 kWh. | non-functional (physical) | HomeBatteryEnergyStorageSystem::batteryPack | usableCapacityTest | linked | linked | - |
| BESS-06 | The system shall switch over to backup mode in less than 20 ms. | non-functional (performance) | HomeBatteryEnergyStorageSystem::hybridInverter; HomeBatteryEnergyStorageSystem::transferSwitch | switchOverTimeTest | linked | linked | - |
| BESS-07 | The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. | non-functional (safety) | HomeBatteryEnergyStorageSystem::bms | overTemperatureDisconnectTest | linked | linked | - |
| BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | non-functional (reliability) | HomeBatteryEnergyStorageSystem::batteryPack | cycleLifeAnalysis | linked | linked | - |
| BESS-09 | The system's grid connection shall comply with VDE-AR-N 4105. | non-functional (compliance) | HomeBatteryEnergyStorageSystem::hybridInverter | gridCodeComplianceTest | linked | linked | - |
