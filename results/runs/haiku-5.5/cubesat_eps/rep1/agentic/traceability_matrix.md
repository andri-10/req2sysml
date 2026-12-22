# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EPS-010 | The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. | functional | ElectricalPowerSystem::mpptConverter | mpptTrackingTest | linked | linked | - |
| EPS-020 | The EPS shall store energy in a lithium-ion battery pack for eclipse operation. | functional | ElectricalPowerSystem::batteryPack | batteryEclipseTest | linked | linked | - |
| EPS-030 | The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. | functional | ElectricalPowerSystem::powerConditioner | regulatedBusTest | linked | linked | - |
| EPS-040 | The EPS shall provide each payload output with an individually switchable, current-limited channel. | functional | ElectricalPowerSystem::payloadPowerSwitch | payloadChannelTest | linked | linked | - |
| EPS-050 | The EPS shall report bus voltages, currents and battery temperature to the OBC on request. | functional | ElectricalPowerSystem::epsController | telemetryReportTest | linked | linked | - |
| EPS-060 | The EPS shall switch off non-essential loads when the battery voltage is below 6.4 V. | functional | ElectricalPowerSystem::epsController | undervoltageSheddingTest | linked | linked | - |
| EPS-070 | The EPS shall heat the battery when the battery temperature is below 0 °C. | functional | ElectricalPowerSystem::batteryHeater | batteryHeaterThermalTest | linked | linked | - |
| EPS-080 | The EPS shall provide an orbit-average power of at least 6 W at end of life. | non-functional (performance) | ElectricalPowerSystem::mpptConverter | orbitAveragePowerAnalysis | linked | linked | - |
| EPS-090 | The EPS boards and battery shall have a total mass not exceeding 350 g. | non-functional (physical) | ElectricalPowerSystem::batteryHeater; ElectricalPowerSystem::batteryPack; ElectricalPowerSystem::epsController; ElectricalPowerSystem::mpptConverter; ElectricalPowerSystem::payloadPowerSwitch; ElectricalPowerSystem::powerConditioner | epsMassInspection | linked | linked | - |
| EPS-100 | The EPS shall recover automatically from a single-event latch-up. | non-functional (reliability) | ElectricalPowerSystem::powerConditioner | latchUpInjectionTest | linked | linked | - |
| EPS-110 | The EPS shall withstand a total ionising dose of at least 10 krad. | non-functional (environmental) | ElectricalPowerSystem::epsController; ElectricalPowerSystem::mpptConverter; ElectricalPowerSystem::payloadPowerSwitch; ElectricalPowerSystem::powerConditioner | totalIonisingDoseTest | linked | linked | - |
