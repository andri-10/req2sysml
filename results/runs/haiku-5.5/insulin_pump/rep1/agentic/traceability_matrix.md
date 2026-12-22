# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| IP-01 | The pump shall deliver basal insulin according to a programmable 24-hour profile. | functional | InsulinPumpSystem::basalScheduler | verifyBasalProfile | linked | linked | - |
| IP-02 | The pump shall allow the patient to request a bolus dose between 0.05 and 25 units. | functional | InsulinPumpSystem::bolusManager | verifyBolusRequestRange | linked | linked | - |
| IP-03 | The pump shall receive glucose readings from the CGM every 5 minutes. | non-functional (other) | InsulinPumpSystem::cgmInterface | verifyCgmReadingInterval | linked | linked | - |
| IP-04 | The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. | functional | InsulinPumpSystem::glucoseSafetyGuard | verifyLowGlucoseSuspend | linked | linked | - |
| IP-05 | The pump shall display the remaining insulin, the battery status and the last bolus. | functional | InsulinPumpSystem::userInterface | verifyStatusDisplay | linked | linked | - |
| IP-06 | The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. | non-functional (safety) | InsulinPumpSystem::occlusionDetector | verifyOcclusionAlarm | linked | linked | - |
| IP-07 | The pump shall not deliver more than 0.5 units of insulin above the programmed amount as a result of a single fault. | non-functional (safety) | InsulinPumpSystem::deliverySafetyMonitor | verifyOverDeliveryLimit | linked | linked | - |
| IP-08 | The pump shall deliver bolus volumes of 1 unit or more with a delivery accuracy within ±5 %. | non-functional (other) | InsulinPumpSystem::deliveryMechanism | verifyBolusAccuracy | linked | linked | - |
| IP-09 | The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. | functional | InsulinPumpSystem::statusMonitor | verifyDepletionWarning | linked | linked | - |
| IP-10 | The pump shall accept commands only from paired devices. | non-functional (security) | InsulinPumpSystem::pairingManager | verifyPairedCommandsOnly | linked | linked | - |
| IP-11 | The pump software shall be developed according to IEC 62304 class C. | non-functional (compliance) | InsulinPumpSystem::insulinPumpController | verifyIec62304Process | linked | linked | - |
