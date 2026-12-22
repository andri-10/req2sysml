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
- EPS-010: EPS-010 The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.
- EPS-020: EPS-020 The EPS shall store energy in a lithium-ion battery pack for eclipse operation.
- EPS-030: EPS-030 The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.
- EPS-040: EPS-040 Each payload output shall have an individually switchable, current-limited channel.
- EPS-050: EPS-050 The EPS shall report bus voltages, currents and battery temperature to the OBC on request.
- EPS-060: EPS-060 The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.
- EPS-070: EPS-070 The EPS shall heat the battery when its temperature falls below 0 °C.
- EPS-080: EPS-080 The EPS shall provide an orbit-average power of at least 6 W at end of life.
- EPS-090: EPS-090 The EPS boards and battery shall have a total mass not exceeding 350 g.
- EPS-100: EPS-100 The EPS shall recover automatically from a single-event latch-up.
- EPS-110: EPS-110 The EPS shall withstand a total ionising dose of 10 krad.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

