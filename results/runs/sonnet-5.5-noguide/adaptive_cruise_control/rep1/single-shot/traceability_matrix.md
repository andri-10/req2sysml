# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| ACC-01 | The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. | functional | AccSystem::hmi | Verification::VerifyActivationAndSetSpeed | linked | linked | - |
| ACC-02 | ACC shall maintain the set speed when no vehicle is detected ahead. | functional | AccSystem::controller | Verification::VerifyMaintainSetSpeed | linked | linked | - |
| ACC-03 | ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. | functional | AccSystem::radar | Verification::VerifyDetection | linked | linked | - |
| ACC-04 | ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. | functional | AccSystem::controller | Verification::VerifyTimeGapControl | linked | linked | - |
| ACC-05 | The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. | functional | AccSystem::hmi | Verification::VerifyTimeGapSelection | linked | linked | - |
| ACC-06 | ACC shall deactivate immediately when the driver presses the brake pedal. | functional | AccSystem::controller | Verification::VerifyBrakeDeactivation | linked | linked | - |
| ACC-07 | ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. | functional | AccSystem::controller | Verification::VerifyWarning | linked | linked | - |
| ACC-08 | The deceleration commanded by ACC shall not exceed 3.5 m/s^2. | functional | AccSystem::controller | Verification::VerifyDecelerationLimit | linked | linked | - |
| ACC-09 | The ACC function shall be developed according to ISO 26262 ASIL B. | functional | Vehicle::acc | Verification::VerifyAsil | linked | linked | - |
| ACC-10 | ACC shall react to a cut-in vehicle within 300 ms of its detection. | functional | AccSystem::controller | Verification::VerifyCutInReaction | linked | linked | - |
