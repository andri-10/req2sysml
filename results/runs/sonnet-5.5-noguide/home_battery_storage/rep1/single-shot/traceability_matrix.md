# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| BESS-01 | The system shall charge the battery from PV surplus that would otherwise be exported to the grid. | functional | BatteryEnergyStorageSystem::controller | verifyCharge | linked | linked | - |
| BESS-02 | The system shall discharge the battery to cover household consumption when PV production is insufficient. | functional | BatteryEnergyStorageSystem::controller | verifyDischarge | linked | linked | - |
| BESS-03 | During a grid outage the system shall supply backup power to the essential-loads circuit. | functional | BatteryEnergyStorageSystem::transferSwitch | verifyBackup | linked | linked | - |
| BESS-04 | The owner shall be able to view state of charge and energy flows in the app. | functional | BatteryEnergyStorageSystem::controller | verifyApp | linked | linked | - |
| BESS-05 | The usable battery capacity shall be at least 10 kWh. | functional | BatteryEnergyStorageSystem::battery | verifyCapacity | linked | linked | - |
| BESS-06 | Switch-over to backup mode shall take less than 20 ms. | functional | BatteryEnergyStorageSystem::transferSwitch | verifySwitchOver | linked | linked | - |
| BESS-07 | The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. | functional | BatteryEnergyStorageSystem::bms | verifyOverTemp | linked | linked | - |
| BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | functional | BatteryEnergyStorageSystem::battery | verifyCycleLife | linked | linked | - |
| BESS-09 | Grid connection shall comply with VDE-AR-N 4105. | functional | BatteryEnergyStorageSystem::gridUnit | verifyGridCode | linked | linked | - |
