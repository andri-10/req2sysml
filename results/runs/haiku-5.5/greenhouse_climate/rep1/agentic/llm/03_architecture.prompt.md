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
  "text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and for night.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "text": "The system shall open the roof vents when the humidity is too high.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "text": "The system shall close the energy screen at night to reduce heat loss.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2",
  "text": "The system shall dose CO2 during daylight when the vents are closed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-2",
  "text": "The system shall allow the grower to change setpoints from the office PC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-3",
  "text": "The system should minimise its energy use.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-007",
  "text": "If the climate computer fails, the system shall move the vents to a safe position.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "R-008",
  "text": "The system's software screens should be clear and not overloaded.",
  "type": "non-functional",
  "subtype": "usability",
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

