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
# Residential Battery Energy Storage System - Requirements

The residential battery energy storage system stores surplus photovoltaic (PV) energy and supplies the household in the evening. The PV inverter, the grid and the household loads are external.

Typical households have a PV system of 8 kWp.

## 1. Requirements

| ID | Requirement | Priority |
|---|---|---|
| BESS-01 | The system shall charge the battery from PV surplus that would otherwise be exported to the grid. | M |
| BESS-02 | The system shall discharge the battery to cover household consumption when PV production is insufficient. | M |
| BESS-03 | During a grid outage the system shall supply backup power to the essential-loads circuit. | M |
| BESS-04 | The owner shall be able to view state of charge and energy flows in the app. | M |
| BESS-05 | The usable battery capacity shall be at least 10 kWh. | M |
| BESS-06 | Switch-over to backup mode shall take less than 20 ms. | M |
| BESS-07 | The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. | M |
| BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | M |
| BESS-09 | Grid connection shall comply with VDE-AR-N 4105. | M |

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

