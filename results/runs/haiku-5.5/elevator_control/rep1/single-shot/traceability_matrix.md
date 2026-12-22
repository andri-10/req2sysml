# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| EL-1.1 | The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. | functional | ElevatorGroupControlSystem::groupController | hallCallTest | linked | linked | - |
| EL-1.2 | The elevator shall serve all registered car calls in its current direction of travel before reversing. | functional | ElevatorGroupControlSystem::car1; ElevatorGroupControlSystem::car2; ElevatorGroupControlSystem::car3 | serviceAndDirectionTest | linked | linked | - |
| EL-1.3 | The doors shall reopen when an obstruction is detected while closing. | functional | Car::doorSystem | loadAndDoorTest | linked | linked | - |
| EL-1.4 | The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. | functional | ElevatorGroupControlSystem::car1; ElevatorGroupControlSystem::car2; ElevatorGroupControlSystem::car3 | loadAndDoorTest | linked | linked | - |
| EL-1.5 | On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. | functional | ElevatorGroupControlSystem::car1; ElevatorGroupControlSystem::car2; ElevatorGroupControlSystem::car3; ElevatorGroupControlSystem::groupController | fireAndComplianceTest | linked | linked | - |
| EL-1.6 | Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. | functional | Car::intercom | serviceAndDirectionTest | linked | linked | - |
| EL-2.1 | The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. | functional | ElevatorGroupControlSystem::groupController | hallCallTest | linked | linked | - |
| EL-2.2 | The car shall stop level with the landing within ±5 mm. | functional | ElevatorGroupControlSystem::car1; ElevatorGroupControlSystem::car2; ElevatorGroupControlSystem::car3 | carMotionTest | linked | linked | - |
| EL-2.3 | Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. | functional | ElevatorGroupControlSystem::car1; ElevatorGroupControlSystem::car2; ElevatorGroupControlSystem::car3 | carMotionTest | linked | linked | - |
| EL-2.4 | The safety gear shall engage when the car speed exceeds 115 % of rated speed. | functional | Car::safetyGear | carMotionTest | linked | linked | - |
| EL-2.5 | The installation shall comply with EN 81-20. | functional | elevatorGroup | fireAndComplianceTest | linked | linked | - |
