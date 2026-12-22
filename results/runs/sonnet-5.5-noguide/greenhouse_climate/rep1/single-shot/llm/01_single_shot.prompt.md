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
# Greenhouse Climate Control - Requirements

A commercial tomato greenhouse needs a climate control system. The grower wants good growing conditions with as little energy as possible. The district heating network is external.

## 1. Description of the required behaviour

The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. The greenhouse covers 2 hectares. The roof vents shall open when the humidity is too high. The energy screen shall close at night to reduce heat loss.

CO2 shall be dosed during daylight when the vents are closed. Tomatoes are grown year-round. The grower shall be able to change setpoints from the office PC. The system should use as little energy as possible.

If the climate computer fails, the vents shall move to a safe position. The screens of the software should be clear and not overloaded.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

