# SYSTEM

[stage:single_shot] You are an expert SysML v2 modeler and requirements engineer. You write
syntactically valid SysML v2 textual notation accepted by the OMG SysML v2 Pilot Implementation. You
never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Read the requirements document below and produce, in one step, a complete SysML v2 model of the system:
requirements (one requirement usage per source requirement, with the original requirement ID as the
short name, e.g. `requirement <'REQ-001'> name`, or `<'R-001'>`, `<'R-002'>` ... in document order when
the source has no IDs), part definitions and usages, ports, connections, attributes and constraints,
satisfaction relationships for every requirement and verification cases for every requirement.

<document name="requirements.pdf">
Elevator Group Control System - Requirements
1 Introduction
The control system operates a group of three passenger elevators in a ten-storey office building. The building
fire alarm system is external and provides a fire signal. Peak traffic occurs between 08:00 and 09:00.
2 System requirements
EL-1.1 The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.
EL-1.2 The elevator shall serve all registered car calls in its current direction of travel before reversing.
EL-1.3 The doors shall reopen when an obstruction is detected while closing.
EL-1.4 The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated
load.
EL-1.5 On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.
EL-1.6 Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.
EL-2.1 The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.

EL-2.2 The car shall stop level with the landing within ±5 mm.
EL-2.3 Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort.
EL-2.4 The safety gear shall engage when the car speed exceeds 115 % of rated speed.
EL-2.5 The installation shall comply with EN 81-20.
</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

