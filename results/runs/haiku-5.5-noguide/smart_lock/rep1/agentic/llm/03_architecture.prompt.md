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
  "id": "LK-1",
  "text": "The smart lock shall open when an authorised NFC badge is presented.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-2",
  "text": "The smart lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-3",
  "text": "The smart lock shall relock automatically 5 seconds after opening.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "relock delay after opening",
    "operator": "=",
    "value": "5",
    "unit": "seconds",
    "source_quote": "relock automatically 5 seconds after opening",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-4",
  "text": "The smart lock shall record every access attempt and upload the record via the gateway.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LK-5",
  "text": "The smart lock shall apply updated access rights within 1 minute of a change in the cloud access-control service.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "time to apply updated access rights after a change in the cloud service",
    "operator": "<=",
    "value": "1",
    "unit": "minute",
    "source_quote": "within 1 minute of a change in the cloud service",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-6",
  "text": "The smart lock battery shall last for at least 40,000 openings.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "battery life in openings",
    "operator": ">=",
    "value": "40,000",
    "unit": "openings",
    "source_quote": "The battery shall last for at least 40,000 openings",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LK-7",
  "text": "The door shall always be openable from the inside without a credential.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "LK-8",
  "text": "The smart lock shall protect credentials against cloning and replay attacks.",
  "type": "non-functional",
  "subtype": "security",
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

