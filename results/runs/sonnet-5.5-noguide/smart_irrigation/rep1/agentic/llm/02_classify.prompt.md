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
- R-001: The system shall measure the soil moisture in each zone.
- R-002: The system shall open the valve of a zone when its soil moisture falls below the configured threshold.
- R-003: The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.
- R-004: The pump shall only run while at least one zone valve is open.
- R-005: The system shall record the water volume used per zone and per day.
- R-006: The farmer shall be able to view moisture levels and water consumption on a web dashboard.
- R-007: The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.
- R-008: Sensor nodes shall operate for at least two years on one battery set.
- R-009: The dashboard should be simple enough for farmers with little computer experience.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

