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

<document name="requirements.docx">
Automated Guided Vehicle Fleet for a Distribution Warehouse - Requirements
1 Introduction
A fleet of automated guided vehicles (AGVs) moves pallets between receiving, storage and shipping areas. The warehouse management system (WMS) issues transport orders and is external to the system.
The warehouse floor area is 18,000 square metres.
2 Requirements
ID | Requirement | Priority
AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. | M
AGV-02 | Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. | M
AGV-03 | Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. | M
AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. | M
AGV-05 | An AGV shall drive to a free charging station when its battery level falls below 20 %. | M
AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. | M
AGV-07 | An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. | M
AGV-08 | AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. | M
AGV-09 | The fleet shall handle at least 120 pallet movements per hour. | M
AGV-10 | AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. | M
AGV-11 | If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. | M
</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

