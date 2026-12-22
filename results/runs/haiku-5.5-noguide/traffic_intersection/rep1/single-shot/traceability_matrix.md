# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| TS-01 | The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-02 | The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-03 | Approaching trams shall receive priority by extending or advancing their green phase. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-04 | The controller shall send its signal plan status and detector counts to the TMC every minute. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-05 | The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-06 | The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-07 | Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-08 | If all detectors fail, the controller shall fall back to the fixed-time plan. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-09 | The equipment shall operate between -25 °C and 60 °C. | functional | - | - | missing | missing | unsatisfied; unverified |
| TS-10 | The controller shall comply with EN 12675 for functional safety of traffic signal controllers. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 251: 'satisfy requirement adaptGreenTimes by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 252: 'satisfy requirement servePedestrianRequestNextCycle by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 253: 'satisfy requirement tramPriority by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 254: 'satisfy requirement tmcStatusReporting by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 255: 'satisfy requirement tmcRemoteFixedTimeSwitch by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 256: 'satisfy requirement flashingAmberOnConflict by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 257: 'satisfy requirement pedestrianGreenTime by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 258: 'satisfy requirement detectorFailureFallback by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 259: 'satisfy requirement environmentalOperatingRange by controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 260: 'satisfy requirement functionalSafetyCompliance by controller;' declares a new requirement instead of referencing an existing one
