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
- DM-1: DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.
- DM-2: DM-2 The drone shall capture thermal images of the pipeline during flight.
- DM-3: DM-3 The system shall detect temperature anomalies that indicate possible leaks.
- DM-4: DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position.
- DM-5: DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %.
- DM-6: DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds.
- DM-7: DM-7 The operator shall be able to abort the mission from the ground control station at any time.
- DM-8: DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload.
- DM-9: DM-9 The datalink shall have a range of at least 5 km in line of sight.
- DM-10: DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.
- DM-11: DM-11 The drone shall be operable in wind speeds up to 12 m/s.
- DM-12: DM-12 The drone shall not exceed a flight altitude of 120 m above ground level.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

