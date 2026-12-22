# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EL-1.1 | The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. | functional | ElevatorSystem::groupController | verifyHallCallAssignment | linked | linked | - |
| EL-1.2 | The elevator shall serve all registered car calls in its current direction of travel before reversing. | functional | ElevatorCar::carController | verifyDirectionalServing | linked | linked | - |
| EL-1.3 | The elevator doors shall reopen when an obstruction is detected while closing. | functional | ElevatorCar::doorOperator | verifyDoorReopen | linked | linked | - |
| EL-1.4 | The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. | functional | ElevatorCar::carController; ElevatorCar::carPanel; ElevatorCar::loadWeigher | verifyOverload | linked | linked | - |
| EL-1.5 | On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. | functional | ElevatorCar::carController; ElevatorSystem::groupController | verifyFireRecall | linked | linked | - |
| EL-1.6 | The elevator shall provide an emergency intercom in the car that allows passengers to contact the 24-hour service centre. | functional | ElevatorCar::intercom | verifyIntercom | linked | linked | - |
| EL-2.1 | The system shall keep the average waiting time for hall calls at or below 30 seconds during peak traffic. | non-functional (performance) | ElevatorSystem::groupController | verifyPeakWaitingTime | linked | linked | - |
| EL-2.2 | The car shall stop level with the landing within ±5 mm. | non-functional (performance) | ElevatorCar::driveUnit | verifyLevelling | linked | linked | - |
| EL-2.3 | Car acceleration shall not exceed 1.0 m/s². | non-functional (usability) | ElevatorCar::driveUnit | verifyAcceleration | linked | linked | - |
| EL-2.4 | The safety gear shall engage when the car speed exceeds 115 % of rated speed. | non-functional (safety) | ElevatorCar::safetyGear | verifySafetyGearTrip | linked | linked | - |
| EL-2.5 | The installation shall comply with EN 81-20. | non-functional (compliance) | elevatorSystem | verifyStandardCompliance | linked | linked | - |
