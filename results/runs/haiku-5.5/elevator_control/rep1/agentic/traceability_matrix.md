# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EL-1.1 | The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. | functional | ElevatorInstallation::elevatorGroupController | hallCallAssignmentTest | linked | linked | - |
| EL-1.2 | The elevator shall serve all registered car calls in its current direction of travel before reversing. | functional | ElevatorCar::carController | carCallDirectionTest | linked | linked | - |
| EL-1.3 | The door system shall reopen the doors when an obstruction is detected while the doors are closing. | functional | ElevatorCar::doorSystem | doorObstructionTest | linked | linked | - |
| EL-1.4 | The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. | functional | ElevatorCar::loadMonitor | overloadInhibitTest | linked | linked | - |
| EL-1.5 | On receipt of the fire signal, the elevator group control system shall cause all elevators to travel to the ground floor and park with doors open. | functional | ElevatorInstallation::elevatorGroupController | fireRecallTest | linked | linked | - |
| EL-1.6 | The elevator car shall provide an emergency intercom through which passengers can contact the 24-hour service centre. | functional | ElevatorCar::emergencyIntercom | intercomCallTest | linked | linked | - |
| EL-2.1 | The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. | non-functional (performance) | ElevatorInstallation::elevatorGroupController | peakWaitingTimeAnalysis | linked | linked | - |
| EL-2.2 | The car shall stop level with the landing within ±5 mm. | non-functional (performance) | ElevatorCar::driveSystem | levelingAccuracyMeasurement | linked | linked | - |
| EL-2.3 | Car acceleration shall not exceed 1.0 m/s². | non-functional (other) | ElevatorCar::driveSystem | accelerationMeasurement | linked | linked | - |
| EL-2.4 | The safety gear shall engage when the car speed exceeds 115 % of rated speed. | non-functional (safety) | ElevatorCar::safetyGear | overspeedTripTest | linked | linked | - |
| EL-2.5 | The installation shall comply with EN 81-20. | non-functional (compliance) | ElevatorSystemContext::elevatorInstallation | en81ComplianceInspection | linked | linked | - |
