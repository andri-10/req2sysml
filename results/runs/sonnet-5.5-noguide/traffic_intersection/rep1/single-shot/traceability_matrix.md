# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| TS-01 | The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | functional | controller | AdaptiveGreenTest | linked | linked | - |
| TS-02 | The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. | functional | controller | PedestrianServiceTest | linked | linked | - |
| TS-03 | Approaching trams shall receive priority by extending or advancing their green phase. | functional | controller | TramPriorityTest | linked | linked | - |
| TS-04 | The controller shall send its signal plan status and detector counts to the TMC every minute. | functional | controller | StatusReportTest | linked | linked | - |
| TS-05 | The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. | functional | controller | RemoteSwitchTest | linked | linked | - |
| TS-06 | The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. | functional | controller | ConflictReactionTest | linked | linked | - |
| TS-07 | Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. | functional | pedestrianSignals | PedestrianGreenTest | linked | linked | - |
| TS-08 | If all detectors fail, the controller shall fall back to the fixed-time plan. | functional | controller | DetectorFailureTest | linked | linked | - |
| TS-09 | The equipment shall operate between -25 °C and 60 °C. | functional | controller | TemperatureTest | linked | linked | - |
| TS-10 | The controller shall comply with EN 12675 for functional safety of traffic signal controllers. | functional | controller | StandardComplianceReview | linked | linked | - |

## Model-level findings

- **satisfy_declares_new_requirement**: line 190: 'satisfy requirement <'TS-01'> adaptiveGreenTimesSat : SystemRequirement by system.intersection.controller;' declares a new requirement instead of referencing an existing one
