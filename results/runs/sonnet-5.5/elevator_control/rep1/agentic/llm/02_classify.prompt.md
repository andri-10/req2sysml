# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- EL-1.1: The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.
- EL-1.2: The elevator shall serve all registered car calls in its current direction of travel before reversing.
- EL-1.3: The doors shall reopen when an obstruction is detected while closing.
- EL-1.4: The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.
- EL-1.5: On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.
- EL-1.6: Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.
- EL-2.1: The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.
- EL-2.2: The car shall stop level with the landing within ±5 mm.
- EL-2.3: Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort.
- EL-2.4: The safety gear shall engage when the car speed exceeds 115 % of rated speed.
- EL-2.5: The installation shall comply with EN 81-20.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

