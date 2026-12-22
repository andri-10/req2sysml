# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| ACC-01 | The ACC system shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h. | functional | AdaptiveCruiseControlSystem::driverInterface | targetSpeedRangeTest | linked | linked | - |
| ACC-02 | The ACC system shall maintain the set speed when no vehicle is detected ahead. | functional | AdaptiveCruiseControlSystem::accController | freeRoadSpeedHoldTest | linked | linked | - |
| ACC-03 | The ACC system shall detect a preceding vehicle in the same lane up to 150 m ahead. | functional | AdaptiveCruiseControlSystem::forwardObjectSensor; AdaptiveCruiseControlSystem::targetSelector | detectionRangeTest | linked | linked | - |
| ACC-04 | The ACC system shall adjust the vehicle speed to keep the driver-selected time gap to the preceding vehicle. | functional | AdaptiveCruiseControlSystem::accController | timeGapControlTest | linked | linked | - |
| ACC-05 | The ACC system shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. | functional | AdaptiveCruiseControlSystem::driverInterface | timeGapControlTest | linked | linked | - |
| ACC-06 | The ACC system shall deactivate immediately when the driver presses the brake pedal. | functional | AdaptiveCruiseControlSystem::accController | brakeDeactivationTest | linked | linked | - |
| ACC-07 | The ACC system shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. | functional | AdaptiveCruiseControlSystem::driverInterface; AdaptiveCruiseControlSystem::safetyMonitor | decelerationWarningTest | linked | linked | - |
| ACC-08 | The ACC system shall not command a deceleration exceeding 3.5 m/s². | non-functional (safety) | AdaptiveCruiseControlSystem::safetyMonitor | decelerationLimitAnalysis | linked | linked | - |
| ACC-09 | The ACC function shall be developed according to ISO 26262 ASIL B. | non-functional (safety) | AdaptiveCruiseControlSystem::accController; AdaptiveCruiseControlSystem::safetyMonitor | asilBProcessInspection | linked | linked | - |
| ACC-10 | The ACC system shall react to a cut-in vehicle within 300 ms of its detection. | non-functional (performance) | AdaptiveCruiseControlSystem::accController; AdaptiveCruiseControlSystem::targetSelector | cutInReactionTest | linked | linked | - |
