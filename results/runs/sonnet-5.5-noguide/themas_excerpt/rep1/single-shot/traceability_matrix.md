# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 13
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-002 | The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. The definitions of the individual heating and cooling systems reside in an initialization file. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-003 | Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-004 | There shall be a maximum number of heating or cooling units that can be on at any given time. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-005 | The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-006 | When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-007 | The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-008 | The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-009 | When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-010 | When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-011 | There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-012 | The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-013 | The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 216: 'satisfy Requirements::operatingSystemReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 217: 'satisfy Requirements::controlUnitsReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 218: 'satisfy Requirements::thermostatUniqueIdReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 219: 'satisfy Requirements::maxUnitsOnReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 220: 'satisfy Requirements::maxDeviationReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 221: 'satisfy Requirements::initializeSystemReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 222: 'satisfy Requirements::validateTemperatureReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 223: 'satisfy Requirements::monitorOvertemperatureReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 224: 'satisfy Requirements::activateUnitReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 225: 'satisfy Requirements::recordDeniedRequestReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 226: 'satisfy Requirements::generateAlarmReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 227: 'satisfy Requirements::changeSettingReq by themas;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 228: 'satisfy Requirements::generateReportsReq by themas;' declares a new requirement instead of referencing an existing one
- **dangling_verify**: line 236: verify 'Requirements::operatingSystemReq;' does not resolve to a requirement
- **dangling_verify**: line 240: verify 'Requirements::controlUnitsReq;' does not resolve to a requirement
- **dangling_verify**: line 244: verify 'Requirements::thermostatUniqueIdReq;' does not resolve to a requirement
- **dangling_verify**: line 248: verify 'Requirements::maxUnitsOnReq;' does not resolve to a requirement
- **dangling_verify**: line 252: verify 'Requirements::maxDeviationReq;' does not resolve to a requirement
- **dangling_verify**: line 256: verify 'Requirements::initializeSystemReq;' does not resolve to a requirement
- **dangling_verify**: line 260: verify 'Requirements::validateTemperatureReq;' does not resolve to a requirement
- **dangling_verify**: line 264: verify 'Requirements::monitorOvertemperatureReq;' does not resolve to a requirement
- **dangling_verify**: line 268: verify 'Requirements::activateUnitReq;' does not resolve to a requirement
- **dangling_verify**: line 272: verify 'Requirements::recordDeniedRequestReq;' does not resolve to a requirement
- **dangling_verify**: line 276: verify 'Requirements::generateAlarmReq;' does not resolve to a requirement
- **dangling_verify**: line 280: verify 'Requirements::changeSettingReq;' does not resolve to a requirement
- **dangling_verify**: line 284: verify 'Requirements::generateReportsReq;' does not resolve to a requirement
