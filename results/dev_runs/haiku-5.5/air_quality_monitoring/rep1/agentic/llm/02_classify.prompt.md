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
- AQ-01: Each station shall measure NO2 and O3 concentrations.
- AQ-02: Each station shall measure PM2.5 and PM10 concentrations.
- AQ-03: Stations shall transmit 10-minute averages to the data platform.
- AQ-04: The data platform shall flag measurements that fail plausibility checks.
- AQ-05: Validated hourly values shall be published on the open-data portal.
- AQ-06: The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³.
- AQ-07: Stations shall operate autonomously on solar power for at least 5 days without sunshine.
- AQ-08: Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.
- AQ-09: Stations shall buffer at least 7 days of data locally when the mobile network is unavailable.
- AQ-10: Data exports shall follow the INSPIRE data specification for environmental monitoring facilities.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

