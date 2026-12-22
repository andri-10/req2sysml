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
  "id": "BS-01",
  "text": "The system shall allow users to unlock a bike with the app or with a contactless card at the station terminal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-02",
  "text": "The system shall end a rental when the bike is locked into any docking point.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-03",
  "text": "Docking stations shall charge the battery of each docked e-bike.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-04",
  "text": "The app shall show the number of available bikes and free docks at each station in real time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-05",
  "text": "The system shall charge the user through the external payment service provider (PSP) at the end of each rental.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-06",
  "text": "The system shall release a bike within 3 seconds after a valid unlock request.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "bike release time after valid unlock request",
    "operator": "<=",
    "value": "3",
    "unit": "s",
    "source_quote": "A bike shall be released within 3 seconds after a valid unlock request.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BS-07",
  "text": "The system shall provide at least 50 km of assisted range for a fully charged e-bike.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "assisted range of fully charged e-bike",
    "operator": ">=",
    "value": "50",
    "unit": "km",
    "source_quote": "A fully charged e-bike shall provide at least 50 km of assisted range.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BS-08",
  "text": "The operator's systems shall never store payment card data.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "BS-09",
  "text": "Stations and bikes shall be weatherproof to IP65.",
  "type": "non-functional",
  "subtype": "physical",
  "constraints": [
   {
    "parameter": "ingress protection rating",
    "operator": "=",
    "value": "IP65",
    "source_quote": "Stations and bikes shall be weatherproof to IP65.",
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

