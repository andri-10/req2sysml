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
  "text": "The system shall measure the soil moisture in each of the six orchard zones.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "text": "The system shall open the valve of a zone when the measured soil moisture of that zone falls below the configured threshold.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "forecast predicted rainfall",
    "operator": ">",
    "value": "5",
    "unit": "mm",
    "source_quote": "predicts more than 5 mm of rain",
    "verified_in_source": true
   },
   {
    "parameter": "forecast horizon",
    "operator": "=",
    "value": "24",
    "unit": "hours",
    "source_quote": "in the next 24 hours",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-004",
  "text": "The system shall run the pump only while at least one zone valve is open.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "text": "The system shall record the water volume used per zone and per day.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "text": "The system shall allow the farmer to view soil moisture levels and water consumption on a web dashboard.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-008",
  "text": "The sensor nodes shall operate for at least two years on one battery set.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "battery operating duration",
    "operator": ">=",
    "value": "2",
    "unit": "years",
    "source_quote": "operate for at least two years on one battery set",
    "verified_in_source": false
   }
  ]
 },
 {
  "id": "R-009",
  "text": "The dashboard should be simple enough for farmers with little computer experience to use.",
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

