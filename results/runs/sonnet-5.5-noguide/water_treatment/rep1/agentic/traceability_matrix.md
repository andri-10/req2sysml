# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| WT-1 | The system shall dose hypochlorite proportionally to the measured water flow. | functional | ChlorineDosingSystem::dosingController; ChlorineDosingSystem::dosingPump; ChlorineDosingSystem::flowMeter | VerifyFlowProportionalDosing | linked | linked | - |
| WT-2 | The system shall correct the hypochlorite dose to keep the residual free chlorine at the outlet at 0.3 mg/L. | functional | ChlorineDosingSystem::dosingController | VerifyResidualTrim | linked | linked | - |
| WT-3 | The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. | functional | ChlorineDosingSystem::alarmManager | VerifyChlorineAlarms | linked | linked | - |
| WT-4 | The system shall warn the operator when the hypochlorite tank level falls below 15 %. | functional | ChlorineDosingSystem::alarmManager; ChlorineDosingSystem::tankLevelSensor | VerifyTankLowWarning | linked | linked | - |
| WT-5 | The system shall transmit measured values and alarms to the utility SCADA system. | functional | ChlorineDosingSystem::scadaGateway | VerifyScadaTransmission | linked | linked | - |
| WT-6 | The system shall allow operators to switch between automatic and manual dosing on the local HMI. | functional | ChlorineDosingSystem::dosingController; ChlorineDosingSystem::localHmi | VerifyModeSwitch | linked | linked | - |
| WT-7 | The system shall stop dosing automatically when the water flow is zero. | functional | ChlorineDosingSystem::dosingController | VerifyZeroFlowStop | linked | linked | - |
| WT-8 | The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. | non-functional (performance) | ChlorineDosingSystem::chlorineAnalyser | VerifyAnalyserAccuracy | linked | linked | - |
| WT-9 | The system shall protect remote access to the controller according to IEC 62443 security level 2. | non-functional (security) | ChlorineDosingSystem::remoteAccessGateway | VerifyRemoteAccessSecurity | linked | linked | - |
| WT-10 | The system shall retain records of chlorine values for at least 3 years to meet drinking water regulations. | non-functional (compliance) | ChlorineDosingSystem::dataHistorian | VerifyRecordRetention | linked | linked | - |
