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
  "id": "RC-F1",
  "text": "The robot shall pick components from the feeder and insert them into the circuit board.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F2",
  "text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F3",
  "text": "The cell shall reject boards on which a component is missing after insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F4",
  "text": "The cell shall transport finished boards to the outfeed conveyor.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F5",
  "text": "The operator shall be able to select the product variant on the operator panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F6",
  "text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-N1",
  "text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "robot speed (reduced, when a person enters the collaborative zone)",
    "operator": "<=",
    "value": "250",
    "unit": "mm/s",
    "source_quote": "reduce its speed to 250 mm/s when a person enters the collaborative zone",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N2",
  "text": "The system shall stop all robot motion within 500 ms of an emergency stop button being pressed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "emergency stop response time (stop all robot motion)",
    "operator": "<=",
    "value": "500",
    "unit": "ms",
    "source_quote": "stop all robot motion within 500 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N3",
  "text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "RC-N4",
  "text": "The cycle time per board shall not exceed 45 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "cycle time per board",
    "operator": "<=",
    "value": "45",
    "unit": "seconds",
    "source_quote": "The cycle time per board shall not exceed 45 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N5",
  "text": "The cell shall place components with a positional accuracy of \u00b10.1 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "positional accuracy of placed components",
    "operator": "\u00b1",
    "value": "0.1",
    "unit": "mm",
    "source_quote": "placed with a positional accuracy of \u00b10.1 mm",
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

