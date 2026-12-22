# SYSTEM

[stage:architecture] You are a senior systems architect practising model-based systems engineering.
You derive a minimal, requirement-driven logical architecture. You do not add components that no
requirement needs. Every design decision that is not stated in the requirements is recorded as an
assumption.


# USER

Propose a logical system architecture for the requirements below.

<requirements>
[
 {
  "id": "SC-F01",
  "text": "The system shall detect whether the classroom is occupied using presence sensors.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F02",
  "text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when the classroom has been unoccupied for 10 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "unoccupied time before lights off",
    "operator": "=",
    "value": "10",
    "unit": "minutes",
    "source_quote": "unoccupied for 10 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-F03",
  "text": "The system shall adjust the light intensity according to the measured daylight level.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F04",
  "text": "The system shall regulate the room temperature to the set point configured by the facility manager.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F05",
  "text": "The system shall record student attendance by reading student ID cards at the classroom entrance.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F06",
  "text": "The system shall send attendance records to the campus identity management service at the end of each lecture.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F07",
  "text": "The system shall allow the lecturer to start the projector and select the video input from the lectern control panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F08",
  "text": "The system shall measure the CO2 concentration and increase ventilation when the CO2 concentration exceeds 1000 ppm.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "CO2 concentration threshold for increasing ventilation",
    "operator": ">",
    "value": "1000",
    "unit": "ppm",
    "source_quote": "exceeds 1000 ppm",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-F09",
  "text": "The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F10",
  "text": "The system shall allow the facility manager to configure schedules and set points remotely.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-N01",
  "text": "The system shall switch the lights in response to an occupancy change within 2 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "lighting response time to occupancy change",
    "operator": "<=",
    "value": "2",
    "unit": "seconds",
    "source_quote": "within 2 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-N02",
  "text": "The system shall keep the room temperature within \u00b11 \u00b0C of the set point during lectures.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "temperature deviation from set point",
    "operator": "<=",
    "value": "\u00b11",
    "unit": "\u00b0C",
    "source_quote": "within \u00b11 \u00b0C of the set point",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-N03",
  "text": "The system shall encrypt attendance data in transit and at rest.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "SC-N04",
  "text": "The system shall allow only authenticated facility managers to change configuration settings.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "SC-N05",
  "text": "The lectern control panel shall be usable by a first-time lecturer without training.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 },
 {
  "id": "SC-N06",
  "text": "The system shall be available 99.5 % of the time during teaching hours.",
  "type": "non-functional",
  "subtype": "availability",
  "constraints": [
   {
    "parameter": "availability during teaching hours",
    "operator": ">=",
    "value": "99.5",
    "unit": "%",
    "source_quote": "available 99.5 % of the time",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-N07",
  "text": "The system shall continue basic lighting control if the network connection to the campus services is lost.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "SC-N08",
  "text": "The system should be easy to maintain.",
  "type": "non-functional",
  "subtype": "maintainability",
  "constraints": []
 }
]
</requirements>

Return ONLY a JSON object:
```json
{
  "system_name": "UpperCamelCase name of the system of interest",
  "description": "one paragraph",
  "boundary": ["what is inside / outside the system boundary"],
  "components": [
    {"name": "UpperCamelCase part def name", "usage_name": "lowerCamelCase part usage name",
     "description": "...", "parent": null,
     "ports": [{"name": "lowerCamelCase", "port_type": "UpperCamelCase port def", "direction": "in|out|inout",
                "items": ["UpperCamelCase item def"]}],
     "attributes": [{"name": "lowerCamelCase", "type": "Real | Integer | Boolean | String | DurationValue | ...",
                     "value": null, "unit": null, "source_requirement": "REQ id or null"}],
     "multiplicity": null, "external": false}
  ],
  "port_types": ["UpperCamelCase port def names"],
  "interfaces": ["UpperCamelCase interface def names"],
  "connections": [{"name": "lowerCamelCase", "source": "usage.port", "target": "usage.port",
                   "interface": null, "description": "..."}],
  "allocations": [{"requirement_id": "REQ-001", "components": ["usage_name"], "rationale": "..."}],
  "verifications": [{"name": "lowerCamelCase", "requirement_ids": ["REQ-001"],
                     "method": "test|analysis|inspection|demonstration", "description": "..."}],
  "assumptions": ["design decisions not stated in the source"]
}
```
Rules:
- Every requirement ID must appear in exactly one allocation, allocated to the component(s) that
  realise it (use the most specific component; use several only when genuinely shared).
- Every requirement ID must be covered by at least one verification entry.
- Use only components justified by the requirements; 3-12 components is typical.
- External actors (users, external systems) may be listed with "external": true but requirements
  are allocated to components inside the system boundary.
- Names must be valid identifiers (letters, digits, underscore; no spaces or hyphens) and must not be
  SysML keywords (e.g. not `port`, `part`, `item`, `action`, `state`, `event`, `interface`, `connection`).

