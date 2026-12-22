# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| BESS-01 | The residential battery energy storage system shall charge the battery from PV surplus that would otherwise be exported to the grid. | functional | ResidentialBatteryEnergyStorageSystem::energyManagementController | pvSurplusChargingTest | linked | linked | - |
| BESS-02 | The residential battery energy storage system shall discharge the battery to cover household consumption when PV production is insufficient. | functional | ResidentialBatteryEnergyStorageSystem::energyManagementController | pvDeficitDischargeTest | linked | linked | - |
| BESS-03 | During a grid outage the residential battery energy storage system shall supply backup power to the essential-loads circuit. | functional | ResidentialBatteryEnergyStorageSystem::hybridInverter | backupOperationTest | linked | linked | - |
| BESS-04 | The residential battery energy storage system shall allow the owner to view state of charge and energy flows in the app. | functional | ResidentialBatteryEnergyStorageSystem::ownerMonitoringApp | appDataInspection | linked | linked | - |
| BESS-05 | The residential battery energy storage system shall provide a usable battery capacity of at least 10 kWh. | non-functional (other) | ResidentialBatteryEnergyStorageSystem::batteryPack | usableCapacityTest | linked | linked | - |
| BESS-06 | The residential battery energy storage system shall complete switch-over to backup mode in less than 20 ms. | non-functional (performance) | ResidentialBatteryEnergyStorageSystem::backupPowerSwitch | switchOverTimingTest | linked | linked | - |
| BESS-07 | The battery management system (BMS) shall disconnect the battery if any cell temperature exceeds 60 °C. | non-functional (safety) | ResidentialBatteryEnergyStorageSystem::batteryManagementSystem | overTemperatureDisconnectTest | linked | linked | - |
| BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | non-functional (reliability) | ResidentialBatteryEnergyStorageSystem::batteryPack | cycleLifeAnalysis | linked | linked | - |
| BESS-09 | The residential battery energy storage system grid connection shall comply with VDE-AR-N 4105. | non-functional (compliance) | ResidentialBatteryEnergyStorageSystem::gridInterfaceUnit | vdeComplianceInspection | linked | linked | - |
