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

<document name="requirements.txt">
SMART PARKING GUIDANCE SYSTEM - REQUIREMENTS

This document describes the parking guidance system for a municipal multi-storey car park with 400 spaces on five levels. Payment is handled by the existing city payment platform.

1 Description of the required behaviour

Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. The car park is open 24 hours a day. The system shall show the number of free spaces per level on the display at the entrance of each level. The system shall read the licence plate of each vehicle entering or leaving the car park.

The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. Approximately 3,000 vehicles use the car park on a typical weekday. Drivers shall be able to check the current number of free spaces in a mobile app before arriving. The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.

Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. Space sensors shall operate at ambient temperatures between -20 °C and 50 °C.

Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

