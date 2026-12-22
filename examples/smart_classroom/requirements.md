# Smart Classroom System — Requirements Specification

> **Provenance:** SYNTHETIC example written for the Req2SysML project (2026). It is *not* the
> original Smart Classroom requirements document referenced in the literature, which was not
> available to the authors. License: CC BY 4.0.

## 1. Purpose and scope

The Smart Classroom System (SCS) automates lighting, climate, attendance and presentation equipment
in a university classroom with up to 60 students. The campus identity management service and the
building management system are external to the SCS.

## 2. Functional requirements

- **SC-F01**: The system shall detect whether the classroom is occupied using presence sensors.
- **SC-F02**: The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.
- **SC-F03**: The system shall adjust the light intensity according to the measured daylight level.
- **SC-F04**: The system shall regulate the room temperature to the set point configured by the facility manager.
- **SC-F05**: The system shall record student attendance by reading student ID cards at the classroom entrance.
- **SC-F06**: The system shall send attendance records to the campus identity management service at the end of each lecture.
- **SC-F07**: The lecturer shall be able to start the projector and select the video input from the lectern control panel.
- **SC-F08**: The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm.
- **SC-F09**: The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.
- **SC-F10**: The system shall allow the facility manager to configure schedules and set points remotely.

## 3. Non-functional requirements

- **SC-N01**: The lights shall respond to an occupancy change within 2 seconds.
- **SC-N02**: The room temperature shall be kept within ±1 °C of the set point during lectures.
- **SC-N03**: Attendance data shall be encrypted in transit and at rest.
- **SC-N04**: Only authenticated facility managers shall be able to change configuration settings.
- **SC-N05**: The lectern control panel shall be usable by a first-time lecturer without training.
- **SC-N06**: The system shall be available 99.5 % of the time during teaching hours.
- **SC-N07**: The system shall continue basic lighting control if the network connection to the campus services is lost.
- **SC-N08**: The system should be easy to maintain.
