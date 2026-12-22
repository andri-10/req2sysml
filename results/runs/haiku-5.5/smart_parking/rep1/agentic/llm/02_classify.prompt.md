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
- R-001: Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it.
- R-002: The system shall show the number of free spaces per level on the display at the entrance of each level.
- R-003: The system shall read the licence plate of each vehicle entering or leaving the car park.
- R-004: The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.
- R-005: Drivers shall be able to check the current number of free spaces in a mobile app before arriving.
- R-006: The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.
- R-007: Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state.
- R-008: Licence plates shall be recognised correctly in at least 98 percent of passages in daylight.
- R-009: Space sensors shall operate at ambient temperatures between -20 °C and 50 °C.
- R-010: Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

