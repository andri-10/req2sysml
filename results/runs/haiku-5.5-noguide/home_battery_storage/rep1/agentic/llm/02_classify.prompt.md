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
- BESS-01: The system shall charge the battery from PV surplus that would otherwise be exported to the grid.
- BESS-02: The system shall discharge the battery to cover household consumption when PV production is insufficient.
- BESS-03: During a grid outage the system shall supply backup power to the essential-loads circuit.
- BESS-04: The owner shall be able to view state of charge and energy flows in the app.
- BESS-05: The usable battery capacity shall be at least 10 kWh.
- BESS-06: Switch-over to backup mode shall take less than 20 ms.
- BESS-07: The BMS shall disconnect the battery if any cell temperature exceeds 60 °C.
- BESS-08: The battery shall retain at least 70 % of its capacity after 6,000 full cycles.
- BESS-09: Grid connection shall comply with VDE-AR-N 4105.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

