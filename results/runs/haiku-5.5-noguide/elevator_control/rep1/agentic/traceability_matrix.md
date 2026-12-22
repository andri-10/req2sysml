# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EL-1.1 | The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. | functional | ElevatorInstallation::groupController | verifyHallCallAssignment | linked | linked | - |
| EL-1.2 | The elevator shall serve all registered car calls in its current direction of travel before reversing. | functional | ElevatorInstallation::carController | verifyCarCallDirectionSequencing | linked | linked | - |
| EL-1.3 | The elevator doors shall reopen when an obstruction is detected while the doors are closing. | functional | ElevatorInstallation::doorController | verifyDoorReopenOnObstruction | linked | linked | - |
| EL-1.4 | The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. | functional | ElevatorInstallation::carController; ElevatorInstallation::loadMonitor | verifyOverloadDepartureInhibit | linked | linked | - |
| EL-1.5 | On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. | functional | ElevatorInstallation::groupController | verifyFireRecall | linked | linked | - |
| EL-1.6 | The elevator shall allow passengers to contact the 24-hour service centre via the emergency intercom in the car. | functional | ElevatorInstallation::emergencyIntercom | verifyEmergencyIntercom | linked | linked | - |
| EL-2.1 | The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. | non-functional (performance) | ElevatorInstallation::groupController | verifyPeakHallCallWaitingTime | linked | linked | - |
| EL-2.2 | The car shall stop level with the landing within ±5 mm. | non-functional (performance) | ElevatorInstallation::driveUnit | verifyLevellingAccuracy | linked | linked | - |
| EL-2.3 | Car acceleration shall not exceed 1.0 m/s². | non-functional (usability) | ElevatorInstallation::driveUnit | verifyAccelerationLimit | linked | linked | - |
| EL-2.4 | The safety gear shall engage when the car speed exceeds 115 % of rated speed. | non-functional (safety) | ElevatorInstallation::safetyGearAssembly | verifyOverspeedSafetyGear | linked | linked | - |
| EL-2.5 | The installation shall comply with EN 81-20. | non-functional (compliance) | ElevatorInstallationContext::elevatorInstallation | verifyEn8120Compliance | linked | linked | - |
