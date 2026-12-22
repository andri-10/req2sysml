# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| IP-01 | The pump shall deliver basal insulin according to a programmable 24-hour profile. | functional | InsulinPump::basalDeliveryController | verifyBasalProfile | linked | linked | - |
| IP-02 | The pump shall allow the patient to request a bolus dose between 0.05 and 25 units. | functional | InsulinPump::bolusController | verifyBolusRange | linked | linked | - |
| IP-03 | The pump shall receive glucose readings from the CGM every 5 minutes. | non-functional (performance) | InsulinPump::cgmInterface | verifyCgmInterval | linked | linked | - |
| IP-04 | The pump shall suspend basal delivery when the CGM glucose value is below 70 mg/dL. | functional | InsulinPump::basalDeliveryController | verifyLowGlucoseSuspend | linked | linked | - |
| IP-05 | The pump shall display the remaining insulin, the battery status and the last bolus. | functional | InsulinPump::pumpUserInterface | verifyDisplay | linked | linked | - |
| IP-06 | The pump shall detect an occlusion and raise an alarm before more than 1 unit of insulin is missed. | non-functional (safety) | InsulinPump::occlusionMonitor | verifyOcclusionDetection | linked | linked | - |
| IP-07 | The pump shall ensure that a single fault does not result in delivery of more than 0.5 units of insulin above the programmed amount. | non-functional (safety) | InsulinPump::safetyMonitor | verifySingleFaultOverDelivery | linked | linked | - |
| IP-08 | The pump shall deliver bolus volumes of 1 unit or more with delivery accuracy within ±5 %. | non-functional (performance) | InsulinPump::insulinDeliveryDriver | verifyDeliveryAccuracy | linked | linked | - |
| IP-09 | The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. | functional | InsulinPump::resourceMonitor | verifyDepletionWarning | linked | linked | - |
| IP-10 | The pump shall accept commands only from paired devices. | non-functional (security) | InsulinPump::commandGateway | verifyPairingAccess | linked | linked | - |
| IP-11 | The pump software shall be developed in accordance with IEC 62304 class C. | non-functional (compliance) | InsulinPumpSystem::insulinPump | verifyIec62304Process | linked | linked | - |
