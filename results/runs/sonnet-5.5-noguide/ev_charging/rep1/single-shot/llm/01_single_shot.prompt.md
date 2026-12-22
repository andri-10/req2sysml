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
# Public DC Fast-Charging Station - Requirements

The charging station provides DC fast charging for electric vehicles in public car parks. It is connected to a charge point operator (CPO) back-end via OCPP. The electrical grid connection and the vehicles are external to the system.

Priority M = mandatory, S = should have.

## 1. Requirements

| ID | Requirement | Priority |
|---|---|---|
| EVC-001 | The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. | M |
| EVC-002 | The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. | M |
| EVC-003 | The station shall deliver DC charging power of up to 150 kW. | M |
| EVC-004 | The station shall measure the energy delivered in each session. | M |
| EVC-005 | The display shall show the state of charge, the delivered energy and the elapsed time during charging. | M |
| EVC-006 | The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. | M |
| EVC-007 | The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. | M |
| EVC-008 | The station shall interrupt charging within 100 ms when an insulation fault is detected. | M |
| EVC-009 | The energy meter shall be calibration-law compliant (MID class B). | M |
| EVC-010 | The station shall achieve an availability of at least 97 % per calendar year. | M |
| EVC-011 | The station shall operate at ambient temperatures from -25 °C to 45 °C. | M |
| EVC-012 | Communication with the CPO back-end shall use TLS with client certificates. | M |
| EVC-013 | User instructions on the display shall be available in at least English and German. | M |

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

