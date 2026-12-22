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
- R-001: The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.
- R-002: The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system.
- R-003: Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.
- R-004: There shall be a maximum number of heating or cooling units that can be on at any given time.
- R-005: The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.
- R-006: When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.
- R-007: The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.
- R-008: The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.
- R-009: When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.
- R-010: When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event.
- R-011: There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.
- R-012: There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.
- R-013: The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.
- R-014: The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

