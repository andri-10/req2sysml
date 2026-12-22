# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 14
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. | non-functional (portability) | themas | verifyWindowsNtDeployment | linked | linked | - |
| R-002 | The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. | functional | ThemasSystem::hvacController | verifyUnitControl | linked | linked | - |
| R-003 | The THEMAS system shall ensure that each thermostat has a unique identifier by which that thermostat is identified in the THEMAS system. | functional | ThemasSystem::thermostatRegistry | verifyUniqueThermostatIds | linked | linked | - |
| R-004 | The THEMAS system shall enforce a maximum number of heating or cooling units that can be on at any given time. | non-functional (other) | ThemasSystem::hvacController | verifyMaxActiveUnits | linked | linked | - |
| R-005 | The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit. | non-functional (other) | ThemasSystem::temperatureMonitor | verifyTemperatureDeviation | linked | linked | - |
| R-006 | When the THEMAS system is initialized, it shall first turn off all heating and cooling units, and then check all thermostats and determine whether any thermostat setting requires a heating or cooling unit to be turned on. | functional | ThemasSystem::hvacController | verifyInitializationSequence | linked | linked | - |
| R-007 | The THEMAS system shall respond only to temperatures reported by thermostats that are within the specified valid range. | functional | ThemasSystem::temperatureMonitor | verifyValidRangeFilter | linked | linked | - |
| R-008 | The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. | functional | ThemasSystem::temperatureMonitor | verifyOvertemperatureDetection | linked | linked | - |
| R-009 | When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. | functional | ThemasSystem::hvacController | verifyActivationThreshold | linked | linked | - |
| R-010 | When a request to turn on a heating unit or cooling unit is denied, the THEMAS system shall generate an event and record that event. | functional | ThemasSystem::eventLogger; ThemasSystem::hvacController | verifyDeniedRequestEvent | linked | linked | - |
| R-011 | The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat. | functional | ThemasSystem::temperatureMonitor | verifyInvalidReadingAlarm | linked | linked | - |
| R-012 | The THEMAS system shall generate an alarm condition when the reported temperature has exceeded the defined limits. | functional | ThemasSystem::temperatureMonitor | verifyOutOfLimitAlarm | linked | linked | - |
| R-013 | The THEMAS system shall provide the supervisor with a mechanism to change the temperature setting of any thermostat in the system. | functional | ThemasSystem::supervisorConsole; ThemasSystem::thermostatRegistry | verifySetpointChange | linked | linked | - |
| R-014 | The THEMAS system shall provide the supervisor with the ability to select between two types of reports: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month. | functional | ThemasSystem::eventLogger; ThemasSystem::supervisorConsole | verifyReportSelection | linked | linked | - |
