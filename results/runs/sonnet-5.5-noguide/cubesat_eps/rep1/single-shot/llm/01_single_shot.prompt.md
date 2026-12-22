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

<document name="requirements.md">
# CubeSat Electrical Power Subsystem - Requirements

The electrical power subsystem (EPS) of a 3U CubeSat generates, stores and distributes electrical power. The on-board computer (OBC) and the payload are external to the EPS.

## 1. Context

The satellite will operate in a 550 km sun-synchronous orbit.

## 2. System requirements

EPS-010 The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.

EPS-020 The EPS shall store energy in a lithium-ion battery pack for eclipse operation.

EPS-030 The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.

EPS-040 Each payload output shall have an individually switchable, current-limited channel.

EPS-050 The EPS shall report bus voltages, currents and battery temperature to the OBC on request.

EPS-060 The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.

EPS-070 The EPS shall heat the battery when its temperature falls below 0 °C.

EPS-080 The EPS shall provide an orbit-average power of at least 6 W at end of life.

EPS-090 The EPS boards and battery shall have a total mass not exceeding 350 g.

EPS-100 The EPS shall recover automatically from a single-event latch-up.

EPS-110 The EPS shall withstand a total ionising dose of 10 krad.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

