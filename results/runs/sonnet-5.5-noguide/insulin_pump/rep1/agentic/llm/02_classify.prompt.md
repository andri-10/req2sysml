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
- IP-01: The pump shall deliver basal insulin according to a programmable 24-hour profile.
- IP-02: The patient shall be able to request a bolus dose between 0.05 and 25 units.
- IP-03: The pump shall receive glucose readings from the CGM every 5 minutes.
- IP-04: The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.
- IP-05: The pump shall display the remaining insulin, the battery status and the last bolus.
- IP-06: The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.
- IP-07: A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount.
- IP-08: Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more.
- IP-09: The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.
- IP-10: Only paired devices shall be able to send commands to the pump.
- IP-11: The pump software shall be developed according to IEC 62304 class C.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

