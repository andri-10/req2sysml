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
# Collaborative Robot Assembly Cell - Requirements

The assembly cell uses a six-axis collaborative robot to insert components into printed circuit boards while an operator works at the same bench. The plant manufacturing execution system (MES) is external.

## 1. Background

Cycle times are agreed with the production planning department.

## 2. Functional requirements

- **RC-F1**: The robot shall pick components from the feeder and insert them into the circuit board.
- **RC-F2**: The vision system shall determine the position and orientation of each circuit board before insertion.
- **RC-F3**: The cell shall reject boards on which a component is missing after insertion.
- **RC-F4**: The cell shall transport finished boards to the outfeed conveyor.
- **RC-F5**: The operator shall be able to select the product variant on the operator panel.
- **RC-F6**: The cell shall report the number of good and rejected boards to the MES after each shift.

## 3. Non-functional requirements

- **RC-N1**: The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.
- **RC-N2**: Pressing an emergency stop button shall stop all robot motion within 500 ms.
- **RC-N3**: The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.
- **RC-N4**: The cycle time per board shall not exceed 45 seconds.
- **RC-N5**: Components shall be placed with a positional accuracy of ±0.1 mm.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

