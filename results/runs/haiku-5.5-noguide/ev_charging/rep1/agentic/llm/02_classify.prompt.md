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
- EVC-001: The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end.
- EVC-002: The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts.
- EVC-003: The station shall deliver DC charging power of up to 150 kW.
- EVC-004: The station shall measure the energy delivered in each session.
- EVC-005: The display shall show the state of charge, the delivered energy and the elapsed time during charging.
- EVC-006: The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1.
- EVC-007: The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button.
- EVC-008: The station shall interrupt charging within 100 ms when an insulation fault is detected.
- EVC-009: The energy meter shall be calibration-law compliant (MID class B).
- EVC-010: The station shall achieve an availability of at least 97 % per calendar year.
- EVC-011: The station shall operate at ambient temperatures from -25 °C to 45 °C.
- EVC-012: Communication with the CPO back-end shall use TLS with client certificates.
- EVC-013: User instructions on the display shall be available in at least English and German.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

