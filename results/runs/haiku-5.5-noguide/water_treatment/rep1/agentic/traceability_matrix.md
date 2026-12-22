# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| WT-1 | The chlorination control system shall dose hypochlorite proportionally to the measured water flow. | functional | ChlorinationControlSystem::dosingController | verifyProportionalDosing | linked | linked | - |
| WT-2 | The chlorination control system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. | functional | ChlorinationControlSystem::dosingController | verifyResidualSetpointControl | linked | linked | - |
| WT-3 | The chlorination control system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. | functional | ChlorinationControlSystem::alarmMonitor | verifyResidualAlarm | linked | linked | - |
| WT-4 | The chlorination control system shall warn the operator when the hypochlorite tank level falls below 15 %. | functional | ChlorinationControlSystem::alarmMonitor | verifyTankLevelWarning | linked | linked | - |
| WT-5 | The chlorination control system shall transmit measured values and alarms to the utility SCADA system. | functional | ChlorinationControlSystem::scadaGateway | verifyScadaTransmission | linked | linked | - |
| WT-6 | The chlorination control system shall allow operators to switch between automatic and manual dosing on the local HMI. | functional | ChlorinationControlSystem::localHmi | verifyModeSwitching | linked | linked | - |
| WT-7 | The chlorination control system shall stop dosing automatically when the water flow is zero. | functional | ChlorinationControlSystem::dosingController | verifyZeroFlowStop | linked | linked | - |
| WT-8 | The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. | non-functional (performance) | ChlorinationControlSystem::chlorineAnalyser | verifyAnalyserAccuracy | linked | linked | - |
| WT-9 | The chlorination control system shall protect remote access to the controller according to IEC 62443 security level 2. | non-functional (security) | ChlorinationControlSystem::remoteAccessGuard | analyseRemoteAccessSecurity | linked | linked | - |
| WT-10 | The chlorination control system shall retain records of chlorine values for at least 3 years. | non-functional (compliance) | ChlorinationControlSystem::chlorineRecordStore | inspectRecordRetention | linked | linked | - |
