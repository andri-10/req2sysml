# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| IP-01 | The pump shall deliver basal insulin according to a programmable 24-hour profile. | functional | basalController | verifyIP01 | linked | linked | - |
| IP-02 | The patient shall be able to request a bolus dose between 0.05 and 25 units. | functional | bolusController | verifyIP02 | linked | linked | - |
| IP-03 | The pump shall receive glucose readings from the CGM every 5 minutes. | functional | pump | verifyIP03 | linked | linked | - |
| IP-04 | The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. | functional | safetyMonitor | verifyIP04 | linked | linked | - |
| IP-05 | The pump shall display the remaining insulin, the battery status and the last bolus. | functional | display | verifyIP05 | linked | linked | - |
| IP-06 | The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. | functional | occlusionDetector | verifyIP06 | linked | linked | - |
| IP-07 | A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. | functional | safetyMonitor | verifyIP07 | linked | linked | - |
| IP-08 | Delivery accuracy shall be within +/-5 % for bolus volumes of 1 unit or more. | functional | deliveryMechanism | verifyIP08 | linked | linked | - |
| IP-09 | The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. | functional | battery | verifyIP09 | linked | linked | - |
| IP-10 | Only paired devices shall be able to send commands to the pump. | functional | pairingManager | verifyIP10 | linked | linked | - |
| IP-11 | The pump software shall be developed according to IEC 62304 class C. | functional | pump | verifyIP11 | linked | linked | - |
