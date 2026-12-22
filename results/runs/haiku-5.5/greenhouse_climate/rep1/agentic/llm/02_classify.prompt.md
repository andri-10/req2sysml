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
- R-001: The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.
- R-002: The roof vents shall open when the humidity is too high.
- R-003: The energy screen shall close at night to reduce heat loss.
- CO2: CO2 shall be dosed during daylight when the vents are closed.
- CO2-2: The grower shall be able to change setpoints from the office PC.
- CO2-3: The system should use as little energy as possible.
- R-007: If the climate computer fails, the vents shall move to a safe position.
- R-008: The screens of the software should be clear and not overloaded.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

