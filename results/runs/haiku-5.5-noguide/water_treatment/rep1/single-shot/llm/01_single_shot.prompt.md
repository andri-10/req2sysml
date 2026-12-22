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
DRINKING WATER CHLORINATION CONTROL - REQUIREMENTS

The chlorination control system doses sodium hypochlorite into the outlet of a small drinking water treatment plant. The SCADA system of the water utility is external.

1 Context

The plant supplies a town of 15,000 inhabitants.

2 System requirements

WT-1 The system shall dose hypochlorite proportionally to the measured water flow.

WT-2 The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.

WT-3 The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.

WT-4 The system shall warn the operator when the hypochlorite tank level falls below 15 %.

WT-5 The system shall transmit measured values and alarms to the utility SCADA system.

WT-6 Operators shall be able to switch between automatic and manual dosing on the local HMI.

WT-7 Dosing shall stop automatically when the water flow is zero.

WT-8 The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L.

WT-9 Remote access to the controller shall be protected according to IEC 62443 security level 2.

WT-10 Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

