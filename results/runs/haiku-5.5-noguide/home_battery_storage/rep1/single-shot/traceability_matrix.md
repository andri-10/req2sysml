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
| BESS-04 | The owner shall be able to view state of charge and energy flows in the app. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-05 | The usable battery capacity shall be at least 10 kWh. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-06 | Switch-over to backup mode shall take less than 20 ms. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-07 | The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | functional | - | - | missing | missing | unsatisfied; unverified |
| BESS-09 | Grid connection shall comply with VDE-AR-N 4105. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 161: 'satisfy requirement chargeFromPVSurplus by residentialBESS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 162: 'satisfy requirement dischargeToCoverConsumption by residentialBESS.battery;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 163: 'satisfy requirement backupPowerDuringOutage by residentialBESS.transferSwitch;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 164: 'satisfy requirement appMonitoring by ownerApp;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 165: 'satisfy requirement usableCapacity by residentialBESS.battery;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 166: 'satisfy requirement backupSwitchOverTime by residentialBESS.transferSwitch;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 167: 'satisfy requirement cellTemperatureProtection by residentialBESS.bms;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 168: 'satisfy requirement cycleLife by residentialBESS.battery;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 169: 'satisfy requirement gridCompliance by residentialBESS.controller;' declares a new requirement instead of referencing an existing one
