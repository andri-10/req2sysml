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
  "id": "EL-1.1",
  "text": "The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.2",
  "text": "The elevator shall serve all registered car calls in its current direction of travel before reversing.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.3",
  "text": "The doors shall reopen when an obstruction is detected while closing.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.4",
  "text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "car load (overload threshold)",
    "operator": ">",
    "value": "110",
    "unit": "% of rated load",
    "source_quote": "exceeds 110 % of rated load",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-1.5",
  "text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.6",
  "text": "The elevator shall provide an emergency intercom in the car enabling passengers to contact the 24-hour service centre.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "service centre availability",
    "operator": "=",
    "value": "24",
    "unit": "hour",
    "source_quote": "24-hour service centre",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.1",
  "text": "The system shall keep the average waiting time for hall calls at or below 30 seconds during peak traffic.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "average hall call waiting time",
    "operator": "<=",
    "value": "30",
    "unit": "seconds",
    "source_quote": "shall not exceed 30 seconds during peak traffic",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.2",
  "text": "The car shall stop level with the landing within \u00b15 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "landing levelling accuracy",
    "operator": "<=",
    "value": "\u00b15",
    "unit": "mm",
    "source_quote": "within \u00b15 mm",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.3",
  "text": "Car acceleration shall not exceed 1.0 m/s\u00b2.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": [
   {
    "parameter": "car acceleration",
    "operator": "<=",
    "value": "1.0",
    "unit": "m/s\u00b2",
    "source_quote": "shall not exceed 1.0 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.4",
  "text": "The safety gear shall engage when the car speed exceeds 115 % of rated speed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "car speed (safety gear trigger)",
    "operator": ">",
    "value": "115",
    "unit": "% of rated speed",
    "source_quote": "exceeds 115 % of rated speed",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.5",
  "text": "The installation shall comply with EN 81-20.",
  "type": "non-functional",
  "subtype": "compliance",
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

