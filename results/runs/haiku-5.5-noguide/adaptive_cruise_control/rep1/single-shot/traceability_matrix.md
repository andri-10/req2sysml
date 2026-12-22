# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| ACC-01 | The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. | functional | acc | - | linked | missing | unverified |
| ACC-02 | ACC shall maintain the set speed when no vehicle is detected ahead. | functional | acc | - | linked | missing | unverified |
| ACC-03 | ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. | functional | acc | - | linked | missing | unverified |
| ACC-04 | ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. | functional | acc | - | linked | missing | unverified |
| ACC-05 | The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. | functional | acc | - | linked | missing | unverified |
| ACC-06 | ACC shall deactivate immediately when the driver presses the brake pedal. | functional | acc | - | linked | missing | unverified |
| ACC-07 | ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. | functional | acc | - | linked | missing | unverified |
| ACC-08 | The deceleration commanded by ACC shall not exceed 3.5 m/s². | functional | acc | - | linked | missing | unverified |
| ACC-09 | The ACC function shall be developed according to ISO 26262 ASIL B. | functional | acc | - | linked | missing | unverified |
| ACC-10 | ACC shall react to a cut-in vehicle within 300 ms of its detection. | functional | acc | - | linked | missing | unverified |
