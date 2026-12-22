# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 18
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| SC-F01 | The system shall detect whether the classroom is occupied using presence sensors. | functional | SmartClassroomSystem::occupancySensor | lightingTest | linked | linked | - |
| SC-F02 | The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. | functional | SmartClassroomSystem::lightingController; SmartClassroomSystem::occupancySensor | lightingTest | linked | linked | - |
| SC-F03 | The system shall adjust the light intensity according to the measured daylight level. | functional | SmartClassroomSystem::daylightSensor; SmartClassroomSystem::lightingController | lightingTest | linked | linked | - |
| SC-F04 | The system shall regulate the room temperature to the set point configured by the facility manager. | functional | SmartClassroomSystem::climateController; SmartClassroomSystem::hvac | climateTest | linked | linked | - |
| SC-F05 | The system shall record student attendance by reading student ID cards at the classroom entrance. | functional | SmartClassroomSystem::attendanceReader | attendanceTest | linked | linked | - |
| SC-F06 | The system shall send attendance records to the campus identity management service at the end of each lecture. | functional | SmartClassroomSystem::attendanceReader; SmartClassroomSystem::networkGateway | attendanceTest | linked | linked | - |
| SC-F07 | The lecturer shall be able to start the projector and select the video input from the lectern control panel. | functional | SmartClassroomSystem::lecternPanel; SmartClassroomSystem::projectorController | lecternTest | linked | linked | - |
| SC-F08 | The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm. | functional | SmartClassroomSystem::climateController; SmartClassroomSystem::co2Sensor; SmartClassroomSystem::hvac | climateTest | linked | linked | - |
| SC-F09 | The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. | functional | SmartClassroomSystem::lecternPanel | lecternTest | linked | linked | - |
| SC-F10 | The system shall allow the facility manager to configure schedules and set points remotely. | functional | SmartClassroomSystem::configurationService; SmartClassroomSystem::networkGateway | administrationTest | linked | linked | - |
| SC-N01 | The lights shall respond to an occupancy change within 2 seconds. | functional | SmartClassroomSystem::lightingController | lightingTest | linked | linked | - |
| SC-N02 | The room temperature shall be kept within ±1 °C of the set point during lectures. | functional | SmartClassroomSystem::climateController | climateTest | linked | linked | - |
| SC-N03 | Attendance data shall be encrypted in transit and at rest. | functional | SmartClassroomSystem::attendanceReader; SmartClassroomSystem::networkGateway | attendanceTest | linked | linked | - |
| SC-N04 | Only authenticated facility managers shall be able to change configuration settings. | functional | SmartClassroomSystem::configurationService | administrationTest | linked | linked | - |
| SC-N05 | The lectern control panel shall be usable by a first-time lecturer without training. | functional | SmartClassroomSystem::lecternPanel | lecternTest | linked | linked | - |
| SC-N06 | The system shall be available 99.5 % of the time during teaching hours. | functional | smartClassroom | availabilityTest | linked | linked | - |
| SC-N07 | The system shall continue basic lighting control if the network connection to the campus services is lost. | functional | SmartClassroomSystem::lightingController | lightingTest | linked | linked | - |
| SC-N08 | The system should be easy to maintain. | functional | smartClassroom | administrationTest | linked | linked | - |
