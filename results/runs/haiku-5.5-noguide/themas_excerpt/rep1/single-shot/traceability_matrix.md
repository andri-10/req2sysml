# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 14
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-002 | The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-003 | Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-004 | There shall be a maximum number of heating or cooling units that can be on at any given time. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-005 | The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-006 | When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-007 | Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-008 | The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-009 | The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-010 | When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-011 | When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-012 | There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-013 | The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-014 | The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 308: 'satisfy requirement runsOnWindowsNT by theMAS;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 309: 'satisfy requirement controlsHeatingCoolingUnits by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 310: 'satisfy requirement uniqueThermostatIdentifier by theMAS.thermostat1;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 311: 'satisfy requirement uniqueThermostatIdentifier by theMAS.thermostat2;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 312: 'satisfy requirement maxConcurrentUnitsLimit by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 313: 'satisfy requirement temperatureDeviationLimit by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 314: 'satisfy requirement initializeTurnOffAllUnits by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 315: 'satisfy requirement initializeCheckThermostatSettings by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 316: 'satisfy requirement validTemperatureRangeOnly by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 317: 'satisfy requirement monitorOvertemperatureLimits by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 318: 'satisfy requirement activateUnitOnPredefinedMargin by theMAS.controller;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 319: 'satisfy requirement recordDenialEvent by theMAS.recorder;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 320: 'satisfy requirement alarmOnEventCondition by theMAS.alarmManager;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 321: 'satisfy requirement changeThermostatSettingMechanism by theMAS.supervisor;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 322: 'satisfy requirement reportSelection by theMAS.supervisor;' declares a new requirement instead of referencing an existing one
