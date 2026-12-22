# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| TS-01 | The adaptive signal controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | functional | AdaptiveSignalControllerSystem::adaptivePlanner | verifyAdaptiveGreenAdaptation | linked | linked | - |
| TS-02 | The adaptive signal controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed. | functional | AdaptiveSignalControllerSystem::pedestrianPhaseManager | verifyPedestrianNextCycleService | linked | linked | - |
| TS-03 | The adaptive signal controller shall give priority to approaching trams by extending or advancing their green phase. | functional | AdaptiveSignalControllerSystem::tramPriorityManager | verifyTramPriorityResponse | linked | linked | - |
| TS-04 | The adaptive signal controller shall send its signal plan status and detector counts to the traffic management centre (TMC) every minute. | functional | AdaptiveSignalControllerSystem::tmcGateway | verifyTmcOneMinuteReporting | linked | linked | - |
| TS-05 | The adaptive signal controller shall allow the external TMC to switch the controller to a predefined fixed-time plan remotely. | functional | AdaptiveSignalControllerSystem::operatingModeSupervisor; AdaptiveSignalControllerSystem::tmcGateway | verifyRemoteFixedTimeSwitch | linked | linked | - |
| TS-06 | The system shall switch all signals to flashing amber within 300 ms when conflicting green signals are detected. | non-functional (safety) | AdaptiveSignalControllerSystem::conflictMonitor; AdaptiveSignalControllerSystem::signalOutputDriver | verifyFlashingAmberSwitchTime | linked | linked | - |
| TS-07 | The adaptive signal controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s. | non-functional (performance) | AdaptiveSignalControllerSystem::pedestrianPhaseManager | verifyPedestrianGreenTimeBasis | linked | linked | - |
| TS-08 | If all vehicle detectors fail, the adaptive signal controller shall fall back to the fixed-time plan. | functional | AdaptiveSignalControllerSystem::operatingModeSupervisor | verifyDetectorFailureFallback | linked | linked | - |
| TS-09 | The equipment shall operate at ambient temperatures between -25 °C and 60 °C. | non-functional (environmental) | AdaptiveSignalControllerSystem::controllerCabinet | verifyEnvironmentalOperatingRange | linked | linked | - |
| TS-10 | The adaptive signal controller shall comply with EN 12675 for functional safety of traffic signal controllers. | non-functional (compliance) | AdaptiveSignalControllerSystem::adaptiveSignalController | verifyEn12675Compliance | linked | linked | - |
