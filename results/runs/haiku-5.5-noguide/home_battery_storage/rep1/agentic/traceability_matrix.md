# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 9
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| BESS-01 | The system shall charge the battery from PV surplus that would otherwise be exported to the grid. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-02 | The system shall discharge the battery to cover household consumption when PV production is insufficient. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-03 | During a grid outage the system shall supply backup power to the essential-loads circuit. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-04 | The system shall allow the owner to view state of charge and energy flows in the app. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-05 | The system shall provide a usable battery capacity of at least 10 kWh. | non-functional (performance) | - | - | missing | missing | unsatisfied; unverified |
| BESS-06 | The system shall complete switch-over to backup mode in less than 20 ms. | non-functional (performance) | - | - | missing | missing | unsatisfied; unverified |
| BESS-07 | The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. | non-functional (safety) | - | - | missing | missing | unsatisfied; unverified |
| BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | non-functional (reliability) | - | - | missing | missing | unsatisfied; unverified |
| BESS-09 | The system shall comply with VDE-AR-N 4105 for grid connection. | non-functional (compliance) | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 188: 'satisfy requirement 'BESS-01' by homeEnergyContext.energySystem.energyManagementController;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 189: 'satisfy requirement 'BESS-01' by homeEnergyContext.energySystem.hybridInverter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 191: 'satisfy requirement 'BESS-02' by homeEnergyContext.energySystem.energyManagementController;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 192: 'satisfy requirement 'BESS-02' by homeEnergyContext.energySystem.hybridInverter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 194: 'satisfy requirement 'BESS-03' by homeEnergyContext.energySystem.backupTransferSwitch;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 195: 'satisfy requirement 'BESS-03' by homeEnergyContext.energySystem.hybridInverter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 197: 'satisfy requirement 'BESS-04' by homeEnergyContext.energySystem.ownerApp;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 198: 'satisfy requirement 'BESS-04' by homeEnergyContext.energySystem.energyManagementController;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 200: 'satisfy requirement 'BESS-05' by homeEnergyContext.energySystem.batteryPack;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 202: 'satisfy requirement 'BESS-06' by homeEnergyContext.energySystem.backupTransferSwitch;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 204: 'satisfy requirement 'BESS-07' by homeEnergyContext.energySystem.batteryManagementSystem;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 205: 'satisfy requirement 'BESS-07' by homeEnergyContext.energySystem.batteryPack;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 207: 'satisfy requirement 'BESS-08' by homeEnergyContext.energySystem.batteryPack;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 209: 'satisfy requirement 'BESS-09' by homeEnergyContext.energySystem.hybridInverter;' declares a new requirement instead of referencing an existing one
