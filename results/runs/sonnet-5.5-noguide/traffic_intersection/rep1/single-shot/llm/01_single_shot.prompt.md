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
# Adaptive Traffic Signal Controller - Requirements

The adaptive signal controller operates a four-arm urban intersection with pedestrian crossings and a tram line. The city traffic management centre (TMC) is external.

The intersection carries about 25,000 vehicles per day.

## 1. Requirements

| ID | Requirement | Priority |
|---|---|---|
| TS-01 | The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | M |
| TS-02 | The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. | M |
| TS-03 | Approaching trams shall receive priority by extending or advancing their green phase. | M |
| TS-04 | The controller shall send its signal plan status and detector counts to the TMC every minute. | M |
| TS-05 | The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. | M |
| TS-06 | The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. | M |
| TS-07 | Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. | M |
| TS-08 | If all detectors fail, the controller shall fall back to the fixed-time plan. | M |
| TS-09 | The equipment shall operate between -25 °C and 60 °C. | M |
| TS-10 | The controller shall comply with EN 12675 for functional safety of traffic signal controllers. | M |

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

