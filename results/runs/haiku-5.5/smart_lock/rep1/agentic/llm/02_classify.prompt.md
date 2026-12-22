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
- LK-1: LK-1: The lock shall open when an authorised NFC badge is presented.
- LK-2: LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.
- LK-3: LK-3: The lock shall relock automatically 5 seconds after opening.
- LK-4: LK-4: The lock shall record every access attempt and upload it via the gateway.
- LK-5: LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.
- LK-6: LK-6: The battery shall last for at least 40,000 openings.
- LK-7: LK-7: The door shall always be openable from the inside without a credential.
- LK-8: LK-8: Credentials shall be protected against cloning and replay attacks.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

