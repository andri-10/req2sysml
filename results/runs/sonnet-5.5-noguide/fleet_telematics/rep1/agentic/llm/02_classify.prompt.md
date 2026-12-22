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
- FT-01: Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01).
- FT-02: The system shall log the cargo temperature every 2 minutes (FT-02).
- FT-03: The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).
- FT-04: Dispatchers shall see all trucks on a live map (FT-04).
- FT-05: Drivers shall receive new transport orders on the in-cab tablet (FT-05).
- FT-06: The system shall download driving and rest times from the digital tachograph (FT-06).
- FT-07: Delivery confirmations shall be forwarded to the customer TMS (FT-07).
- FT-08: The telematics unit shall store up to 30 days of data while out of network coverage (FT-08).
- FT-09: Driver location data outside working hours shall not be visible to dispatchers (FT-09).
- FT-10: The backend shall provide a REST API for integration with third-party TMS products (FT-10).
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

