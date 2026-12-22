# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- AGV-01: The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV.
- AGV-02: Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.
- AGV-03: Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.
- AGV-04: The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions.
- AGV-05: An AGV shall drive to a free charging station when its battery level falls below 20 %.
- AGV-06: The fleet manager shall report the completion of each transport order to the WMS.
- AGV-07: An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.
- AGV-08: AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.
- AGV-09: The fleet shall handle at least 120 pallet movements per hour.
- AGV-10: AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm.
- AGV-11: If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

