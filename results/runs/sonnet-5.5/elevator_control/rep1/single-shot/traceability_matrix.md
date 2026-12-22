# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EL-1.1 | The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. | functional | ElevatorGroupControlSystem::groupController | GroupControlTest | linked | linked | - |
| EL-1.2 | The elevator shall serve all registered car calls in its current direction of travel before reversing. | functional | ElevatorGroupControlSystem::elevator1; ElevatorGroupControlSystem::elevator2; ElevatorGroupControlSystem::elevator3 | ElevatorOperationTest | linked | linked | - |
| EL-1.3 | The doors shall reopen when an obstruction is detected while closing. | functional | ElevatorCar::doors | ElevatorOperationTest | linked | linked | - |
| EL-1.4 | The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. | functional | ElevatorGroupControlSystem::elevator1; ElevatorGroupControlSystem::elevator2; ElevatorGroupControlSystem::elevator3 | ElevatorOperationTest | linked | linked | - |
| EL-1.5 | On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. | functional | ElevatorGroupControlSystem::elevator1; ElevatorGroupControlSystem::elevator2; ElevatorGroupControlSystem::elevator3; ElevatorGroupControlSystem::groupController | GroupControlTest | linked | linked | - |
| EL-1.6 | Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. | functional | ElevatorCar::intercom | IntercomTest | linked | linked | - |
| EL-2.1 | The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. | functional | ElevatorGroupControlSystem::groupController | GroupControlTest | linked | linked | - |
| EL-2.2 | The car shall stop level with the landing within ±5 mm. | functional | ElevatorCar::drive | RideQualityTest | linked | linked | - |
| EL-2.3 | Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. | functional | ElevatorCar::drive | RideQualityTest | linked | linked | - |
| EL-2.4 | The safety gear shall engage when the car speed exceeds 115 % of rated speed. | functional | ElevatorCar::safetyGear | SafetyGearTest | linked | linked | - |
| EL-2.5 | The installation shall comply with EN 81-20. | functional | ElevatorGroupControlSystem::elevator1; ElevatorGroupControlSystem::elevator2; ElevatorGroupControlSystem::elevator3 | ComplianceInspection | linked | linked | - |
