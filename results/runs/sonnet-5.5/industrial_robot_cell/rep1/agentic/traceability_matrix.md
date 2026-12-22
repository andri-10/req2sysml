# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| RC-F1 | The robot shall pick components from the feeder and insert them into the circuit board. | functional | CircuitBoardAssemblyCell::componentFeeder; CircuitBoardAssemblyCell::robotArm | pickAndInsertTest | linked | linked | - |
| RC-F2 | The vision system shall determine the position and orientation of each circuit board before insertion. | functional | CircuitBoardAssemblyCell::visionSystem | boardPoseTest | linked | linked | - |
| RC-F3 | The cell shall reject boards on which a component is missing after insertion. | functional | CircuitBoardAssemblyCell::boardHandler; CircuitBoardAssemblyCell::insertionInspector | missingComponentRejectTest | linked | linked | - |
| RC-F4 | The cell shall transport finished boards to the outfeed conveyor. | functional | CircuitBoardAssemblyCell::boardHandler | outfeedTransportDemo | linked | linked | - |
| RC-F5 | The cell shall allow the operator to select the product variant on the operator panel. | functional | CircuitBoardAssemblyCell::operatorPanel | variantSelectionDemo | linked | linked | - |
| RC-F6 | The cell shall report the number of good and rejected boards to the MES after each shift. | functional | CircuitBoardAssemblyCell::cellController | shiftReportTest | linked | linked | - |
| RC-N1 | The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. | non-functional (safety) | CircuitBoardAssemblyCell::robotArm; CircuitBoardAssemblyCell::safetyController; CircuitBoardAssemblyCell::zoneSensor | collaborativeSpeedTest | linked | linked | - |
| RC-N2 | The robot shall stop all motion within 500 ms of an emergency stop button being pressed. | non-functional (safety) | CircuitBoardAssemblyCell::emergencyStopButton; CircuitBoardAssemblyCell::robotArm; CircuitBoardAssemblyCell::safetyController | emergencyStopTimingTest | linked | linked | - |
| RC-N3 | The contact force of the robot on a human body region shall not exceed the limits defined in ISO/TS 15066. | non-functional (safety) | CircuitBoardAssemblyCell::robotArm | contactForceAnalysisAndTest | linked | linked | - |
| RC-N4 | The cell shall complete the cycle time per board in no more than 45 seconds. | non-functional (performance) | CircuitBoardAssemblyCell::cellController | cycleTimeTest | linked | linked | - |
| RC-N5 | The robot shall place components with a positional accuracy of ±0.1 mm. | non-functional (performance) | CircuitBoardAssemblyCell::robotArm | placementAccuracyTest | linked | linked | - |
