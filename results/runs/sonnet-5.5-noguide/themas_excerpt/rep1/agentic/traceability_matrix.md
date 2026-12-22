# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. | non-functional (portability) | ThemasSystem::alarmEventManager; ThemasSystem::historyLog; ThemasSystem::reportGenerator; ThemasSystem::supervisorConsole; ThemasSystem::temperatureController; ThemasSystem::thermostatMonitor; ThemasSystem::unitPowerLimiter | VerifyPlatformPortability | linked | linked | - |
| R-002 | The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. | functional | ThemasSystem::temperatureController; ThemasSystem::unitPowerLimiter | VerifyUnitControlAndInit | linked | linked | - |
| R-003 | The THEMAS system shall identify each thermostat by a unique identifier. | functional | ThemasSystem::thermostatMonitor | VerifyThermostatIdentity | linked | linked | - |
| R-004 | The THEMAS system shall limit the number of heating or cooling units that can be on at any given time to a maximum number. | functional | ThemasSystem::unitPowerLimiter | VerifyMaxUnitsOn | linked | linked | - |
| R-005 | The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit. | non-functional (other) | ThemasSystem::thermostatMonitor | VerifyReportedDeviation | linked | linked | - |
| R-006 | When the THEMAS system is initialized, it shall first turn off all the heating and cooling units and then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on. | functional | ThemasSystem::temperatureController; ThemasSystem::unitPowerLimiter | VerifyUnitControlAndInit | linked | linked | - |
| R-007 | The THEMAS system shall respond only to thermostat temperatures that are within the specified valid range. | functional | ThemasSystem::thermostatMonitor | VerifyRangeAndLimits | linked | linked | - |
| R-008 | The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. | functional | ThemasSystem::temperatureController; ThemasSystem::thermostatMonitor | VerifyRangeAndLimits | linked | linked | - |
| R-009 | When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. | functional | ThemasSystem::temperatureController | VerifyUnitControlAndInit | linked | linked | - |
| R-010 | When a request to turn on a heating or cooling unit is denied, the THEMAS system shall generate an event and record that event. | functional | ThemasSystem::alarmEventManager; ThemasSystem::historyLog; ThemasSystem::unitPowerLimiter | VerifyMaxUnitsOn | linked | linked | - |
| R-011 | The THEMAS system shall enter an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits. | functional | ThemasSystem::alarmEventManager | VerifyRangeAndLimits | linked | linked | - |
| R-012 | The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any thermostat in the system. | functional | ThemasSystem::supervisorConsole; ThemasSystem::temperatureController | VerifySettingChange | linked | linked | - |
| R-013 | The THEMAS system shall provide the supervisor the ability to select between two types of reports: the operational history of the THEMAS system for the past twelve months, and a statistical summary for any selected month. | functional | ThemasSystem::historyLog; ThemasSystem::reportGenerator; ThemasSystem::supervisorConsole | VerifyReports | linked | linked | - |
