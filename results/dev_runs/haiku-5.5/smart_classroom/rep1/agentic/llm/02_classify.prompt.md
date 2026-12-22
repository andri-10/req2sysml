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
- SC-F01: The system shall detect whether the classroom is occupied using presence sensors.
- SC-F02: The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.
- SC-F03: The system shall adjust the light intensity according to the measured daylight level.
- SC-F04: The system shall regulate the room temperature to the set point configured by the facility manager.
- SC-F05: The system shall record student attendance by reading student ID cards at the classroom entrance.
- SC-F06: The system shall send attendance records to the campus identity management service at the end of each lecture.
- SC-F07: The lecturer shall be able to start the projector and select the video input from the lectern control panel.
- SC-F08: The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm.
- SC-F09: The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.
- SC-F10: The system shall allow the facility manager to configure schedules and set points remotely.
- SC-N01: The lights shall respond to an occupancy change within 2 seconds.
- SC-N02: The room temperature shall be kept within ±1 °C of the set point during lectures.
- SC-N03: Attendance data shall be encrypted in transit and at rest.
- SC-N04: Only authenticated facility managers shall be able to change configuration settings.
- SC-N05: The lectern control panel shall be usable by a first-time lecturer without training.
- SC-N06: The system shall be available 99.5 % of the time during teaching hours.
- SC-N07: The system shall continue basic lighting control if the network connection to the campus services is lost.
- SC-N08: The system should be easy to maintain.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

