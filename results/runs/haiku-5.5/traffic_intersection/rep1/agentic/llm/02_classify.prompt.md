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
- TS-01: The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.
- TS-02: The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.
- TS-03: Approaching trams shall receive priority by extending or advancing their green phase.
- TS-04: The controller shall send its signal plan status and detector counts to the TMC every minute.
- TS-05: The TMC shall be able to switch the controller to a predefined fixed-time plan remotely.
- TS-06: The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.
- TS-07: Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s.
- TS-08: If all detectors fail, the controller shall fall back to the fixed-time plan.
- TS-09: The equipment shall operate between -25 °C and 60 °C.
- TS-10: The controller shall comply with EN 12675 for functional safety of traffic signal controllers.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

