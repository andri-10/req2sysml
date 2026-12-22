# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| RC-F1 | The robot shall pick components from the feeder and insert them into the circuit board. | functional | CircuitBoardAssemblyCell::robotManipulator | verifyPickAndInsert | linked | linked | - |
| RC-F2 | The vision system shall determine the position and orientation of each circuit board before insertion. | functional | CircuitBoardAssemblyCell::visionSystem | verifyBoardPoseMeasurement | linked | linked | - |
| RC-F3 | The assembly cell shall reject any circuit board on which a component is missing after insertion. | functional | CircuitBoardAssemblyCell::rejectionStation; CircuitBoardAssemblyCell::visionSystem | verifyMissingComponentRejection | linked | linked | - |
| RC-F4 | The assembly cell shall transport finished circuit boards to the outfeed conveyor. | functional | CircuitBoardAssemblyCell::boardTransport | demonstrateOutfeedTransport | linked | linked | - |
| RC-F5 | The operator shall be able to select the product variant on the operator panel. | functional | CircuitBoardAssemblyCell::operatorPanel | demonstrateVariantSelection | linked | linked | - |
| RC-F6 | The assembly cell shall report the number of good and rejected boards to the external MES after each shift. | functional | CircuitBoardAssemblyCell::cellController | inspectMesReport | linked | linked | - |
| RC-N1 | The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. | non-functional (safety) | CircuitBoardAssemblyCell::robotManipulator; CircuitBoardAssemblyCell::safetyController | testPersonSpeedReduction | linked | linked | - |
| RC-N2 | The system shall stop all robot motion within 500 ms of an emergency stop button being pressed. | non-functional (safety) | CircuitBoardAssemblyCell::safetyController | testEmergencyStopResponse | linked | linked | - |
| RC-N3 | The contact force of the robot on any human body region shall not exceed the limits defined in ISO/TS 15066. | non-functional (safety) | CircuitBoardAssemblyCell::robotManipulator | analyseContactForce | linked | linked | - |
| RC-N4 | The cycle time per board shall not exceed 45 seconds. | non-functional (performance) | CircuitBoardAssemblyCell::cellController | measureCycleTime | linked | linked | - |
| RC-N5 | Components shall be placed with a positional accuracy of ±0.1 mm. | non-functional (performance) | CircuitBoardAssemblyCell::robotManipulator | measurePlacementAccuracy | linked | linked | - |
