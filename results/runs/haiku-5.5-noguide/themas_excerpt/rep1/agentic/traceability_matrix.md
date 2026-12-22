# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. | non-functional (portability) | ThemasContext::themas | ThemasContext::verifyPlatformCompatibility | linked | linked | - |
| R-002 | The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. | functional | ThemasSystem::hvacUnitController | ThemasContext::verifyHeatingCoolingControl | linked | linked | - |
| R-003 | Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. | functional | ThemasSystem::thermostatManager | ThemasContext::verifyUniqueThermostatIds | linked | linked | - |
| R-004 | The THEMAS system shall limit the number of heating or cooling units that are on at any given time to a maximum number. | non-functional (other) | ThemasSystem::hvacUnitController | ThemasContext::verifyConcurrentUnitLimit | linked | linked | - |
| R-005 | The THEMAS system shall ensure that the deviation of the temperature reported by a given thermostat does not exceed 3 degrees Fahrenheit. | non-functional (reliability) | ThemasSystem::thermostatManager | ThemasContext::verifyDeviationLimit | linked | linked | - |
| R-006 | When the THEMAS system is initialized, the THEMAS system shall first turn off all heating and cooling units, then check all thermostats and determine whether any thermostat setting requires a heating or cooling unit to be turned on. | functional | ThemasSystem::hvacUnitController | ThemasContext::verifyInitializationSequence | linked | linked | - |
| R-007 | The THEMAS system shall respond only to temperatures reported by thermostats that are within the specified valid range. | functional | ThemasSystem::thermostatManager | ThemasContext::verifyValidRangeFiltering | linked | linked | - |
| R-008 | The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. | functional | ThemasSystem::temperatureMonitor | ThemasContext::verifyOvertemperatureDetection | linked | linked | - |
| R-009 | When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. | functional | ThemasSystem::hvacUnitController | ThemasContext::verifyActivationOnDeviation | linked | linked | - |
| R-010 | When a request to turn on a heating or cooling unit is denied, the THEMAS system shall generate an event and record that event. | functional | ThemasSystem::eventRecorder | ThemasContext::verifyDeniedRequestEvent | linked | linked | - |
| R-011 | The THEMAS system shall generate an alarm condition when either an invalid temperature value is reported from a thermostat, or the reported temperature has exceeded the defined limits. | functional | ThemasSystem::temperatureMonitor | ThemasContext::verifyAlarmGeneration | linked | linked | - |
| R-012 | The THEMAS system shall provide the supervisor with a mechanism to change the temperature setting of any thermostat in the system. | functional | ThemasSystem::supervisorConsole | ThemasContext::verifySetpointChange | linked | linked | - |
| R-013 | The THEMAS system shall provide the ability for the supervisor to select between two report types: 1) the operational history of the THEMAS system for the past twelve months, and 2) a statistical summary for any selected month. | functional | ThemasSystem::reportGenerator | ThemasContext::verifyReportSelection | linked | linked | - |
