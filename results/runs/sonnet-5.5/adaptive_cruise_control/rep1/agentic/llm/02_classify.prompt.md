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
- ACC-01: The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.
- ACC-02: ACC shall maintain the set speed when no vehicle is detected ahead.
- ACC-03: ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.
- ACC-04: ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.
- ACC-05: The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.
- ACC-06: ACC shall deactivate immediately when the driver presses the brake pedal.
- ACC-07: ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.
- ACC-08: The deceleration commanded by ACC shall not exceed 3.5 m/s².
- ACC-09: The ACC function shall be developed according to ISO 26262 ASIL B.
- ACC-10: ACC shall react to a cut-in vehicle within 300 ms of its detection.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

