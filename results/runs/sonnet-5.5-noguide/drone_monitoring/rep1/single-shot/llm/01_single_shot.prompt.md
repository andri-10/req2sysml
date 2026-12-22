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
# Pipeline Inspection Drone System - Requirements

The system uses a quadcopter drone to inspect overground oil pipelines and transmits findings to a ground control station. Air traffic control and the pipeline operator's asset database are external.

## 1. Context

Inspection flights typically cover 20 km of pipeline.

## 2. System requirements

DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.

DM-2 The drone shall capture thermal images of the pipeline during flight.

DM-3 The system shall detect temperature anomalies that indicate possible leaks.

DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position.

DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %.

DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds.

DM-7 The operator shall be able to abort the mission from the ground control station at any time.

DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload.

DM-9 The datalink shall have a range of at least 5 km in line of sight.

DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.

DM-11 The drone shall be operable in wind speeds up to 12 m/s.

DM-12 The drone shall not exceed a flight altitude of 120 m above ground level.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

