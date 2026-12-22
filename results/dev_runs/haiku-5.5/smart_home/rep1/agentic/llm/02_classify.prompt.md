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
- SH-01: The resident shall be able to switch any light on or off from the mobile app.
- SH-02: The system shall maintain each room at the temperature set point defined in the heating schedule.
- SH-03: The system shall lock all external doors when the resident activates away mode.
- SH-04: The system shall send a push notification to the resident when motion is detected while away mode is active.
- SH-05: The system shall record a video clip of at least 30 seconds when a security camera detects motion.
- SH-06: The system shall turn on the hallway lights at sunset and turn them off at 23:00.
- SH-07: Commands issued from the mobile app shall take effect within 1 second on the local network.
- SH-08: All communication between the mobile app and the hub shall be encrypted using TLS 1.3.
- SH-09: The hub shall continue executing local automations when the internet connection is unavailable.
- SH-10: The mobile app shall be intuitive for elderly residents.
- SH-11: The hub shall consume less than 5 W in normal operation.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

