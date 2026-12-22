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
OFFICE SMART LOCK SYSTEM - REQUIREMENTS

Battery-powered smart locks control access to offices in a co-working building. Access rights are managed in the building's cloud access-control service, which is external.

2 Functional requirements

LK-1: The lock shall open when an authorised NFC badge is presented.
LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.
LK-3: The lock shall relock automatically 5 seconds after opening.
LK-4: The lock shall record every access attempt and upload it via the gateway.
LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.

3 Non-functional requirements

LK-6: The battery shall last for at least 40,000 openings.
LK-7: The door shall always be openable from the inside without a credential.
LK-8: Credentials shall be protected against cloning and replay attacks.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

