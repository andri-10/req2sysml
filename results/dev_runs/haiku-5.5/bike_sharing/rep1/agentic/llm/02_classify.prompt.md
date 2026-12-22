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
- BS-01: Users shall be able to unlock a bike with the app or with a contactless card at the station terminal.
- BS-02: The system shall end a rental when the bike is locked into any docking point.
- BS-03: Docking stations shall charge the battery of each docked e-bike.
- BS-04: The app shall show the number of available bikes and free docks at each station in real time.
- BS-05: The system shall charge the user through the PSP at the end of each rental.
- BS-06: A bike shall be released within 3 seconds after a valid unlock request.
- BS-07: A fully charged e-bike shall provide at least 50 km of assisted range.
- BS-08: Payment card data shall never be stored by the operator's systems.
- BS-09: Stations and bikes shall be weatherproof to IP65.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

