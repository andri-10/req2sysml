# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| ACC-01 | The ACC shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h. | functional | AdaptiveCruiseControlSystem::driverInterface | Verification::verifyTargetSpeedAndActivation | linked | linked | - |
| ACC-02 | The ACC shall maintain the set speed when no vehicle is detected ahead. | functional | AdaptiveCruiseControlSystem::speedGapController | Verification::verifySetSpeedHolding | linked | linked | - |
| ACC-03 | The ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. | functional | AdaptiveCruiseControlSystem::forwardSensor | Verification::verifyDetectionRange | linked | linked | - |
| ACC-04 | The ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. | functional | AdaptiveCruiseControlSystem::speedGapController | Verification::verifyTimeGapKeeping | linked | linked | - |
| ACC-05 | The ACC shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. | functional | AdaptiveCruiseControlSystem::driverInterface | Verification::verifyTimeGapKeeping | linked | linked | - |
| ACC-06 | The ACC shall deactivate immediately when the driver presses the brake pedal. | functional | AdaptiveCruiseControlSystem::accModeManager | Verification::verifyBrakeDeactivation | linked | linked | - |
| ACC-07 | The ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. | functional | AdaptiveCruiseControlSystem::decelerationLimiter; AdaptiveCruiseControlSystem::driverInterface | Verification::verifyWarning | linked | linked | - |
| ACC-08 | The ACC shall not command a deceleration exceeding 3.5 m/s². | non-functional (safety) | AdaptiveCruiseControlSystem::decelerationLimiter | Verification::verifyDecelerationLimit | linked | linked | - |
| ACC-09 | The ACC function shall be developed according to ISO 26262 ASIL B. | non-functional (safety) | AdaptiveCruiseControlSystem::accModeManager; AdaptiveCruiseControlSystem::decelerationLimiter; AdaptiveCruiseControlSystem::speedGapController | Verification::verifySafetyProcess | linked | linked | - |
| ACC-10 | The ACC shall react to a cut-in vehicle within 300 ms of its detection. | non-functional (performance) | AdaptiveCruiseControlSystem::speedGapController; AdaptiveCruiseControlSystem::targetSelector | Verification::verifyCutInReaction | linked | linked | - |
