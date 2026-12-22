# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- RC-F1: The robot shall pick components from the feeder and insert them into the circuit board.
- RC-F2: The vision system shall determine the position and orientation of each circuit board before insertion.
- RC-F3: The cell shall reject boards on which a component is missing after insertion.
- RC-F4: The cell shall transport finished boards to the outfeed conveyor.
- RC-F5: The operator shall be able to select the product variant on the operator panel.
- RC-F6: The cell shall report the number of good and rejected boards to the MES after each shift.
- RC-N1: The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.
- RC-N2: Pressing an emergency stop button shall stop all robot motion within 500 ms.
- RC-N3: The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.
- RC-N4: The cycle time per board shall not exceed 45 seconds.
- RC-N5: Components shall be placed with a positional accuracy of ±0.1 mm.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

