# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| RC-F1 | The robot shall pick components from the feeder and insert them into the circuit board. | functional | robot | - | linked | missing | unverified |
| RC-F2 | The vision system shall determine the position and orientation of each circuit board before insertion. | functional | vision | - | linked | missing | unverified |
| RC-F3 | The cell shall reject boards on which a component is missing after insertion. | functional | robot | - | linked | missing | unverified |
| RC-F4 | The cell shall transport finished boards to the outfeed conveyor. | functional | outfeed | - | linked | missing | unverified |
| RC-F5 | The operator shall be able to select the product variant on the operator panel. | functional | panel | - | linked | missing | unverified |
| RC-F6 | The cell shall report the number of good and rejected boards to the MES after each shift. | functional | mes | - | linked | missing | unverified |
| RC-N1 | The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. | functional | robot | - | linked | missing | unverified |
| RC-N2 | Pressing an emergency stop button shall stop all robot motion within 500 ms. | functional | estop | - | linked | missing | unverified |
| RC-N3 | The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. | functional | robot | - | linked | missing | unverified |
| RC-N4 | The cycle time per board shall not exceed 45 seconds. | functional | robot | - | linked | missing | unverified |
| RC-N5 | Components shall be placed with a positional accuracy of ±0.1 mm. | functional | robot | - | linked | missing | unverified |
