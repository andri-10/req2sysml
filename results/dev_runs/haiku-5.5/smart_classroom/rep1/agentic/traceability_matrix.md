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
| SC-F02 | The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. | functional | SmartClassroomSystem::lightingControl | verifyLightSwitchingAndTiming | linked | linked | - |
| SC-F03 | The system shall adjust the light intensity according to the measured daylight level. | functional | SmartClassroomSystem::lightingControl | verifyDaylightDimming | linked | linked | - |
| SC-F04 | The system shall regulate the room temperature to the set point configured by the facility manager. | functional | SmartClassroomSystem::climateControl | verifyTemperatureRegulation | linked | linked | - |
| SC-F05 | The system shall record student attendance by reading student ID cards at the classroom entrance. | functional | SmartClassroomSystem::attendanceRecorder | verifyAttendanceCapture | linked | linked | - |
| SC-F06 | The system shall send attendance records to the campus identity management service at the end of each lecture. | functional | SmartClassroomSystem::attendanceSync | verifyAttendanceTransferAndEncryption | linked | linked | - |
| SC-F07 | The system shall allow the lecturer to start the projector and select the video input from the lectern control panel. | functional | SmartClassroomSystem::lecternPanel; SmartClassroomSystem::projectorControl | verifyProjectorControl | linked | linked | - |
| SC-F08 | The system shall measure the CO2 concentration and increase ventilation when the CO2 concentration exceeds 1000 ppm. | functional | SmartClassroomSystem::airQualityControl | verifyVentilationResponse | linked | linked | - |
| SC-F09 | The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. | functional | SmartClassroomSystem::lecternPanel; SmartClassroomSystem::roomController | verifyRoomStatusDisplay | linked | linked | - |
| SC-F10 | The system shall allow the facility manager to configure schedules and set points remotely. | functional | SmartClassroomSystem::configurationService | verifyRemoteConfiguration | linked | linked | - |
| SC-N01 | The system shall respond to an occupancy change by controlling the lights within 2 seconds. | non-functional (performance) | SmartClassroomSystem::lightingControl | verifyLightSwitchingAndTiming | linked | linked | - |
| SC-N02 | The system shall keep the room temperature within ±1 °C of the set point during lectures. | non-functional (performance) | SmartClassroomSystem::climateControl | verifyTemperatureRegulation | linked | linked | - |
| SC-N03 | The system shall encrypt attendance data in transit and at rest. | non-functional (security) | SmartClassroomSystem::attendanceRecorder; SmartClassroomSystem::attendanceSync | verifyAttendanceTransferAndEncryption | linked | linked | - |
| SC-N04 | The system shall allow only authenticated facility managers to change configuration settings. | non-functional (security) | SmartClassroomSystem::configurationService | verifyRemoteConfiguration | linked | linked | - |
| SC-N05 | The lectern control panel shall be usable by a first-time lecturer without training. | non-functional (usability) | SmartClassroomSystem::lecternPanel | verifyProjectorControl | linked | linked | - |
| SC-N06 | The system shall be available at least 99.5 % of the time during teaching hours. | non-functional (availability) | SmartClassroomSystem::roomController | verifyAvailability | linked | linked | - |
| SC-N07 | The system shall continue basic lighting control if the network connection to the campus services is lost. | non-functional (reliability) | SmartClassroomSystem::lightingControl | verifyOfflineLighting | linked | linked | - |
| SC-N08 | The system should be easy to maintain. | non-functional (maintainability) | SmartClassroomSystem::roomController | verifyMaintainability | linked | linked | - |
