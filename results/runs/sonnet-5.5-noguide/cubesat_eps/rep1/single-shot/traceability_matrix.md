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
| EPS-070 | The EPS shall heat the battery when its temperature falls below 0 degC. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-080 | The EPS shall provide an orbit-average power of at least 6 W at end of life. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-090 | The EPS boards and battery shall have a total mass not exceeding 350 g. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-100 | The EPS shall recover automatically from a single-event latch-up. | functional | - | - | missing | missing | unsatisfied; unverified |
| EPS-110 | The EPS shall withstand a total ionising dose of 10 krad. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 180: 'satisfy Requirements::harvestPower by epsSystem.eps.mppt;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 181: 'satisfy Requirements::storeEnergy by epsSystem.eps.battery;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 182: 'satisfy Requirements::provideBuses by epsSystem.eps.pdu;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 183: 'satisfy Requirements::payloadChannels by epsSystem.eps.pdu.channels;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 184: 'satisfy Requirements::reportTelemetry by epsSystem.eps.pdu;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 185: 'satisfy Requirements::loadShedding by epsSystem.eps.pdu;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 186: 'satisfy Requirements::batteryHeating by epsSystem.eps.heater;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 187: 'satisfy Requirements::orbitAveragePower by epsSystem.eps;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 188: 'satisfy Requirements::massLimit by epsSystem.eps;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 189: 'satisfy Requirements::latchupRecovery by epsSystem.eps.pdu.latchupProtection;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 190: 'satisfy Requirements::radiationTolerance by epsSystem.eps;' declares a new requirement instead of referencing an existing one
- **dangling_verify**: line 201: verify 'harvestPower;' does not resolve to a requirement
- **dangling_verify**: line 204: verify 'storeEnergy;' does not resolve to a requirement
- **dangling_verify**: line 207: verify 'provideBuses;' does not resolve to a requirement
- **dangling_verify**: line 210: verify 'payloadChannels;' does not resolve to a requirement
- **dangling_verify**: line 213: verify 'reportTelemetry;' does not resolve to a requirement
- **dangling_verify**: line 216: verify 'loadShedding;' does not resolve to a requirement
- **dangling_verify**: line 219: verify 'batteryHeating;' does not resolve to a requirement
- **dangling_verify**: line 222: verify 'orbitAveragePower;' does not resolve to a requirement
- **dangling_verify**: line 225: verify 'massLimit;' does not resolve to a requirement
- **dangling_verify**: line 228: verify 'latchupRecovery;' does not resolve to a requirement
- **dangling_verify**: line 231: verify 'radiationTolerance;' does not resolve to a requirement
