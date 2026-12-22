# Req2SysML run `20261222-181522-892ec6`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 4 (repair calls: 0); tokens in/out: 24999/28268; cost: $0.3706

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | True | True |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 9 | 9 |

Repair attempts: 0; stop reason: `valid`

## 2. Requirements

- Extracted: 18 (10 functional, 8 non-functional)
- With ambiguity indicators: 10
- With inferred (not extracted) content: 3

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- One classroom is the scope; a fleet of rooms is out of scope.
- Lighting and climate control are separate local controllers so lighting can stay available independent of other functions and of the network (SC-N07).
- Lecture start/end times come from a schedule configured via the configuration gateway (SC-F10); the attendance recorder uses it to detect the end of each lecture.
- Attendance records are buffered locally in encrypted form and sent when the network is available again.
- Temperature and CO2 are measured by one sensor unit; the HVAC actuator interface only exposes commands (heating/cooling setpoint, ventilation level) to existing building equipment.
- The projector is existing equipment outside the boundary, controlled via a command interface; the lectern panel contains the logic for projector power and input selection.
- The 10 minute vacancy delay is a fixed default of the lighting controller.
- 'Teaching hours' for availability are taken from the configured schedule.
- Authentication of facility managers is handled inside the configuration gateway; a campus identity provider may be used but is not required by these requirements.
- Card-to-student identity resolution is done by the campus identity management service; the system only stores the credential identifier and timestamp.
- Port conjugation is implied where an out port connects to an in port of the same port type; inout ports connect to inout ports.
- Maintainability (SC-N08) is addressed architecturally by modularity and standard interfaces, with no quantitative target given.
- Daylight dimming is applied only while the room is occupied.
