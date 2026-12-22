# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 18
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| SC-F01 | The system shall detect whether the classroom is occupied using presence sensors. | functional | SmartClassroomSystem::occupancySensor | verifyOccupancyDetection | linked | linked | - |
| SC-F02 | The system shall switch the lights on when the classroom becomes occupied and switch them off when the classroom has been unoccupied for 10 minutes. | functional | SmartClassroomSystem::lightingController; SmartClassroomSystem::luminaires | verifyLightingLogic | linked | linked | - |
| SC-F03 | The system shall adjust the light intensity according to the measured daylight level. | functional | SmartClassroomSystem::daylightSensor; SmartClassroomSystem::lightingController; SmartClassroomSystem::luminaires | verifyLightingLogic | linked | linked | ambiguous source requirement: The mapping between daylight level and light intensity is not specified; No daylight sensor or measurement unit stated |
| SC-F04 | The system shall regulate the room temperature to the set point configured by the facility manager. | functional | SmartClassroomSystem::climateController; SmartClassroomSystem::environmentSensor; SmartClassroomSystem::hvacUnit | verifyTemperatureControl | linked | linked | - |
| SC-F05 | The system shall record student attendance by reading student ID cards at the classroom entrance. | functional | SmartClassroomSystem::attendanceRecorder; SmartClassroomSystem::cardReader | verifyAttendanceCapture | linked | linked | - |
| SC-F06 | The system shall send attendance records to the campus identity management service at the end of each lecture. | functional | SmartClassroomSystem::attendanceRecorder | verifyAttendanceCapture | linked | linked | ambiguous source requirement: How the end of a lecture is determined is not specified |
| SC-F07 | The system shall allow the lecturer to start the projector and select the video input from the lectern control panel. | functional | SmartClassroomSystem::lecternPanel | verifyLecternFunctions | linked | linked | - |
| SC-F08 | The system shall measure the CO2 concentration and increase ventilation when the CO2 concentration exceeds 1000 ppm. | functional | SmartClassroomSystem::climateController; SmartClassroomSystem::environmentSensor; SmartClassroomSystem::hvacUnit | verifyCo2Ventilation | linked | linked | ambiguous source requirement: Amount of ventilation increase is not specified |
| SC-F09 | The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. | functional | SmartClassroomSystem::lecternPanel | verifyLecternFunctions | linked | linked | - |
| SC-F10 | The system shall allow the facility manager to configure schedules and set points remotely. | functional | SmartClassroomSystem::configurationGateway | verifyRemoteConfiguration | linked | linked | ambiguous source requirement: 'Remotely' is not defined (access channel/network not specified) |
| SC-N01 | The system shall switch the lights in response to an occupancy change within 2 seconds. | non-functional (performance) | SmartClassroomSystem::lightingController; SmartClassroomSystem::occupancySensor | verifyLightingResponseTime | linked | linked | - |
| SC-N02 | The system shall keep the room temperature within ±1 °C of the set point during lectures. | non-functional (performance) | SmartClassroomSystem::climateController; SmartClassroomSystem::environmentSensor; SmartClassroomSystem::hvacUnit | verifyTemperatureControl | linked | linked | - |
| SC-N03 | The system shall encrypt attendance data in transit and at rest. | non-functional (security) | SmartClassroomSystem::attendanceRecorder; SmartClassroomSystem::cardReader | verifyAttendanceEncryption | linked | linked | ambiguous source requirement: Encryption algorithm and strength not specified |
| SC-N04 | The system shall allow only authenticated facility managers to change configuration settings. | non-functional (security) | SmartClassroomSystem::configurationGateway | verifyConfigurationAccessControl | linked | linked | ambiguous source requirement: Authentication mechanism not specified |
| SC-N05 | The lectern control panel shall be usable by a first-time lecturer without training. | non-functional (usability) | SmartClassroomSystem::lecternPanel | verifyLecternUsability | linked | linked | ambiguous source requirement: 'Usable' has no measurable criterion (e.g. task completion time or success rate) |
| SC-N06 | The system shall be available 99.5 % of the time during teaching hours. | non-functional (availability) | SmartClassroomSystem::climateController; SmartClassroomSystem::lecternPanel; SmartClassroomSystem::lightingController | verifyAvailability | linked | linked | ambiguous source requirement: 'Teaching hours' not defined; Measurement period for availability not specified |
| SC-N07 | The system shall continue basic lighting control if the network connection to the campus services is lost. | non-functional (reliability) | SmartClassroomSystem::lightingController | verifyOfflineLighting | linked | linked | ambiguous source requirement: 'Basic lighting control' is not defined |
| SC-N08 | The system should be easy to maintain. | non-functional (maintainability) | SmartClassroomSystem::attendanceRecorder; SmartClassroomSystem::cardReader; SmartClassroomSystem::climateController; SmartClassroomSystem::configurationGateway; SmartClassroomSystem::daylightSensor; SmartClassroomSystem::environmentSensor; SmartClassroomSystem::hvacUnit; SmartClassroomSystem::lecternPanel; SmartClassroomSystem::lightingController; SmartClassroomSystem::luminaires; SmartClassroomSystem::occupancySensor | verifyMaintainability | linked | linked | ambiguous source requirement: 'Easy to maintain' is vague and has no measurable criterion; Uses 'should' rather than 'shall', indicating a weaker obligation |

## Model-level findings

- **ambiguous_requirement** (SC-F03): The mapping between daylight level and light intensity is not specified; No daylight sensor or measurement unit stated
- **ambiguous_requirement** (SC-F06): How the end of a lecture is determined is not specified
- **ambiguous_requirement** (SC-F08): Amount of ventilation increase is not specified
- **ambiguous_requirement** (SC-F10): 'Remotely' is not defined (access channel/network not specified)
- **ambiguous_requirement** (SC-N03): Encryption algorithm and strength not specified
- **ambiguous_requirement** (SC-N04): Authentication mechanism not specified
- **ambiguous_requirement** (SC-N05): 'Usable' has no measurable criterion (e.g. task completion time or success rate)
- **ambiguous_requirement** (SC-N06): 'Teaching hours' not defined; Measurement period for availability not specified
- **ambiguous_requirement** (SC-N07): 'Basic lighting control' is not defined
- **ambiguous_requirement** (SC-N08): 'Easy to maintain' is vague and has no measurable criterion; Uses 'should' rather than 'shall', indicating a weaker obligation
