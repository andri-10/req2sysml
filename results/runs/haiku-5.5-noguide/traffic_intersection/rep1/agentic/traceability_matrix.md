# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| TS-01 | The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | functional | TrafficSignalController::phaseSequencer | verifyAdaptiveGreenTimes | linked | linked | - |
| TS-02 | The controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed. | functional | TrafficSignalController::pedestrianCallHandler; TrafficSignalController::phaseSequencer | verifyPedestrianNextCycle | linked | linked | - |
| TS-03 | The controller shall give approaching trams priority by extending or advancing their green phase. | functional | TrafficSignalController::phaseSequencer; TrafficSignalController::tramPriorityHandler | verifyTramPriority | linked | linked | - |
| TS-04 | The controller shall send its signal plan status and detector counts to the TMC every 1 minute. | functional | TrafficSignalController::tmcCommunicationGateway | verifyTmcReportingInterval | linked | linked | - |
| TS-05 | The external TMC shall be able to remotely switch the controller to a predefined fixed-time plan. | functional | TrafficSignalController::controlModeManager; TrafficSignalController::tmcCommunicationGateway | verifyRemoteFixedTimeSwitch | linked | linked | - |
| TS-06 | The controller shall switch all signals to flashing amber within 300 ms of detecting conflicting green signals. | non-functional (safety) | TrafficSignalController::conflictMonitor | verifyFlashingAmberResponse | linked | linked | - |
| TS-07 | The controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s. | functional | TrafficSignalController::phaseSequencer | verifyPedestrianGreenDuration | linked | linked | - |
| TS-08 | If all vehicle detectors fail, the controller shall fall back to the fixed-time plan. | functional | TrafficSignalController::controlModeManager; TrafficSignalController::vehicleDetectorInterface | verifyDetectorFailureFallback | linked | linked | - |
| TS-09 | The equipment shall operate within an ambient temperature range of -25 °C to 60 °C. | non-functional (environmental) | AdaptiveTrafficSignalController::trafficSignalController | verifyEnvironmentalRange | linked | linked | - |
| TS-10 | The controller shall comply with EN 12675 for functional safety of traffic signal controllers. | non-functional (safety) | TrafficSignalController::conflictMonitor | verifyEn12675Compliance | linked | linked | - |
