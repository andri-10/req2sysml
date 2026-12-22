# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. Priority: M | functional | fleetManager | - | linked | missing | unverified |
| AGV-02 | Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. Priority: M | functional | agv1 | - | linked | missing | unverified |
| AGV-03 | Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. Priority: M | functional | agv1 | - | linked | missing | unverified |
| AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. Priority: M | functional | fleetManager | - | linked | missing | unverified |
| AGV-05 | An AGV shall drive to a free charging station when its battery level falls below 20 %. Priority: M | functional | agv1 | - | linked | missing | unverified |
| AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. Priority: M | functional | fleetManager | - | linked | missing | unverified |
| AGV-07 | An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. Priority: M | functional | agv1 | - | linked | missing | unverified |
| AGV-08 | AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. Priority: M | functional | agv1 | - | linked | missing | unverified |
| AGV-09 | The fleet shall handle at least 120 pallet movements per hour. Priority: M | functional | fleetManager | - | linked | missing | unverified |
| AGV-10 | AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. Priority: M | functional | agv1 | - | linked | missing | unverified |
| AGV-11 | If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. Priority: M | functional | agv1 | - | linked | missing | unverified |
