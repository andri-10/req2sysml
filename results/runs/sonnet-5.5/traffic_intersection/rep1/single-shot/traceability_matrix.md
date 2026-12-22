# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| TS-01 | The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | functional | TrafficSignalSystem::controller; TrafficSignalSystem::vehicleDetector | adaptiveControlTest | linked | linked | - |
| TS-02 | The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. | functional | TrafficSignalSystem::controller; TrafficSignalSystem::pushButton | pedestrianServiceTest | linked | linked | - |
| TS-03 | Approaching trams shall receive priority by extending or advancing their green phase. | functional | TrafficSignalSystem::controller; TrafficSignalSystem::tramDetector | adaptiveControlTest | linked | linked | - |
| TS-04 | The controller shall send its signal plan status and detector counts to the TMC every minute. | functional | TrafficSignalSystem::controller; TrafficSignalSystem::tmcInterface | tmcCommunicationTest | linked | linked | - |
| TS-05 | The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. | functional | TrafficSignalSystem::controller; TrafficSignalSystem::tmcInterface | tmcCommunicationTest | linked | linked | - |
| TS-06 | The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. | functional | TrafficSignalSystem::conflictMonitor; TrafficSignalSystem::signalHead | conflictMonitorTest | linked | linked | - |
| TS-07 | Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. | functional | TrafficSignalSystem::controller | pedestrianServiceTest | linked | linked | - |
| TS-08 | If all detectors fail, the controller shall fall back to the fixed-time plan. | functional | TrafficSignalSystem::controller; TrafficSignalSystem::vehicleDetector | detectorFailureTest | linked | linked | - |
| TS-09 | The equipment shall operate between -25 °C and 60 °C. | functional | TrafficSignalSystem::controller | environmentalTest | linked | linked | - |
| TS-10 | The controller shall comply with EN 12675 for functional safety of traffic signal controllers. | functional | TrafficSignalSystem::conflictMonitor; TrafficSignalSystem::controller | complianceTest | linked | linked | - |
