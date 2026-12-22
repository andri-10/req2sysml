# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EPS-010 | The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-020 | The EPS shall store energy in a lithium-ion battery pack for eclipse operation. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-030 | The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-040 | Each payload output shall have an individually switchable, current-limited channel. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-050 | The EPS shall report bus voltages, currents and battery temperature to the OBC on request. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-060 | The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-070 | The EPS shall heat the battery when its temperature falls below 0 °C. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-080 | The EPS shall provide an orbit-average power of at least 6 W at end of life. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-090 | The EPS boards and battery shall have a total mass not exceeding 350 g. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-100 | The EPS shall recover automatically from a single-event latch-up. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-110 | The EPS shall withstand a total ionising dose of 10 krad. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 217: 'satisfy requirement harvestPowerMPPT by epsSystem.mppt;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 218: 'satisfy requirement harvestPowerMPPT by epsSystem.solarArray;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 220: 'satisfy requirement storeEnergyBattery by epsSystem.battery;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 222: 'satisfy requirement provideRegulatedAndUnregulatedBuses by epsSystem.reg3v3;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 223: 'satisfy requirement provideRegulatedAndUnregulatedBuses by epsSystem.reg5v;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 224: 'satisfy requirement provideRegulatedAndUnregulatedBuses by epsSystem.batteryBus;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 226: 'satisfy requirement payloadChannelSwitching by epsSystem.payloadChannel1;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 227: 'satisfy requirement payloadChannelSwitching by epsSystem.payloadChannel2;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 229: 'satisfy requirement reportTelemetryOnRequest by epsSystem.telemetry;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 231: 'satisfy requirement undervoltageLoadShedding by epsSystem.loadShed;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 233: 'satisfy requirement batteryHeating by epsSystem.batteryHeater;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 235: 'satisfy requirement orbitAveragePowerEndOfLife by epsSystem;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 237: 'satisfy requirement totalMassLimit by epsSystem;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 239: 'satisfy requirement latchupAutoRecovery by epsSystem.latchupProtection;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 241: 'satisfy requirement totalIonisingDoseTolerance by epsSystem;' declares a new requirement instead of referencing an existing one
