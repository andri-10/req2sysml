# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| RC-F1 | The robot shall pick components from the feeder and insert them into the circuit board. | functional | AssemblyCell::feeder; AssemblyCell::robot | pickAndInsertTest | linked | linked | - |
| RC-F2 | The vision system shall determine the position and orientation of each circuit board before insertion. | functional | AssemblyCell::vision | boardPoseTest | linked | linked | - |
| RC-F3 | The cell shall reject boards on which a component is missing after insertion. | functional | AssemblyCell::controller; AssemblyCell::inspection | rejectIncompleteBoardsTest | linked | linked | - |
| RC-F4 | The cell shall transport finished boards to the outfeed conveyor. | functional | AssemblyCell::outfeed | outfeedTransportTest | linked | linked | - |
| RC-F5 | The operator shall be able to select the product variant on the operator panel. | functional | AssemblyCell::controller; AssemblyCell::panel | variantSelectionTest | linked | linked | - |
| RC-F6 | The cell shall report the number of good and rejected boards to the MES after each shift. | functional | AssemblyCell::controller; AssemblyCell::mesGateway | mesReportTest | linked | linked | - |
| RC-N1 | The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. | functional | AssemblyCell::robot; AssemblyCell::safety | collaborativeSpeedTest | linked | linked | - |
| RC-N2 | Pressing an emergency stop button shall stop all robot motion within 500 ms. | functional | AssemblyCell::eStop; AssemblyCell::robot | emergencyStopTest | linked | linked | - |
| RC-N3 | The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. | functional | AssemblyCell::robot | contactForceTest | linked | linked | - |
| RC-N4 | The cycle time per board shall not exceed 45 seconds. | functional | AssemblyCell::controller | cycleTimeTest | linked | linked | - |
| RC-N5 | Components shall be placed with a positional accuracy of ±0.1 mm. | functional | AssemblyCell::robot | placementAccuracyTest | linked | linked | - |
