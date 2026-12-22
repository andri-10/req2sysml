# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. | non-functional (portability) | ThemasSystem::alarmManager; ThemasSystem::controlLogic; ThemasSystem::historyStore; ThemasSystem::reportGenerator; ThemasSystem::supervisorInterface; ThemasSystem::thermostatMonitor; ThemasSystem::unitController | verifyPlatform | linked | linked | - |
| R-002 | The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. | functional | ThemasSystem::unitController | verifyUnitControl | linked | linked | - |
| R-003 | The THEMAS system shall identify each thermostat by a unique identifier. | functional | ThemasSystem::thermostatMonitor | verifyThermostatIdentity | linked | linked | - |
| R-004 | The THEMAS system shall limit the number of heating or cooling units that can be on at any given time to a maximum number. | functional | ThemasSystem::unitController | verifyUnitControl | linked | linked | - |
| R-005 | The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit. | non-functional (other) | ThemasSystem::thermostatMonitor | verifyReportedDeviation | linked | linked | - |
| R-006 | When the THEMAS system is initialized, it shall first turn off all the heating and cooling units, then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on. | functional | ThemasSystem::controlLogic; ThemasSystem::unitController | verifyInitialization | linked | linked | - |
| R-007 | The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. | functional | ThemasSystem::thermostatMonitor | verifyRangeFiltering | linked | linked | - |
| R-008 | The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. | functional | ThemasSystem::controlLogic | verifyOvertemperatureDetection | linked | linked | - |
| R-009 | When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. | functional | ThemasSystem::controlLogic | verifyOvertemperatureDetection | linked | linked | - |
| R-010 | When a request for a heating or cooling unit to be turned on is denied, the THEMAS system shall generate an event and record that event. | functional | ThemasSystem::historyStore; ThemasSystem::unitController | verifyDenialEvent | linked | linked | - |
| R-011 | The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits. | functional | ThemasSystem::alarmManager | verifyRangeFiltering | linked | linked | - |
| R-012 | The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. | functional | ThemasSystem::controlLogic; ThemasSystem::supervisorInterface | verifySetpointChange | linked | linked | - |
| R-013 | The THEMAS system shall provide the supervisor the ability to select between two report types: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month. | functional | ThemasSystem::reportGenerator; ThemasSystem::supervisorInterface | verifyReports | linked | linked | - |
