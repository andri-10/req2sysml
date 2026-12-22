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
  "id": "R-001",
  "text": "The system shall equip each parking space with a sensor that detects whether a vehicle occupies it.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "text": "The system shall keep the entry barrier closed when the car park is full, except for vehicles with a valid season ticket.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "text": "The system shall allow drivers to check the current number of free spaces in a mobile app before arriving.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "text": "The system shall update displayed occupancy figures no later than 5 seconds after a space changes state.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "occupancy display update time after space state change",
    "operator": "<=",
    "value": "5",
    "unit": "s",
    "source_quote": "no later than 5 seconds after a space changes state",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-008",
  "text": "The system shall recognise licence plates correctly in at least 98 percent of passages in daylight.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "licence plate recognition rate in daylight",
    "operator": ">=",
    "value": "98",
    "unit": "percent",
    "source_quote": "at least 98 percent of passages in daylight",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-009",
  "text": "The space sensors shall operate at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "minimum ambient operating temperature",
    "operator": ">=",
    "value": "-20",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "maximum ambient operating temperature",
    "operator": "<=",
    "value": "50",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-010",
  "text": "The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding.",
  "type": "non-functional",
  "subtype": "privacy",
  "constraints": [
   {
    "parameter": "licence plate data retention after vehicle leaves",
    "operator": "=",
    "value": "24",
    "unit": "hours",
    "source_quote": "deleted 24 hours after the vehicle has left",
    "verified_in_source": true
   }
  ]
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

