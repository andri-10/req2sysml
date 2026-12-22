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
  "id": "BESS-01",
  "text": "The residential battery energy storage system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-02",
  "text": "The residential battery energy storage system shall discharge the battery to cover household consumption when PV production is insufficient.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-03",
  "text": "During a grid outage the residential battery energy storage system shall supply backup power to the essential-loads circuit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-04",
  "text": "The residential battery energy storage system shall allow the owner to view state of charge and energy flows in the app.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-05",
  "text": "The residential battery energy storage system shall provide a usable battery capacity of at least 10 kWh.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "usable battery capacity",
    "operator": ">=",
    "value": "10",
    "unit": "kWh",
    "source_quote": "The usable battery capacity shall be at least 10 kWh.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-06",
  "text": "The residential battery energy storage system shall complete switch-over to backup mode in less than 20 ms.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "switch-over time to backup mode",
    "operator": "<",
    "value": "20",
    "unit": "ms",
    "source_quote": "Switch-over to backup mode shall take less than 20 ms.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-07",
  "text": "The battery management system (BMS) shall disconnect the battery if any cell temperature exceeds 60 \u00b0C.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "cell temperature",
    "operator": ">",
    "value": "60",
    "unit": "\u00b0C",
    "source_quote": "if any cell temperature exceeds 60 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-08",
  "text": "The battery shall retain at least 70 % of its capacity after 6,000 full cycles.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "capacity retention",
    "operator": ">=",
    "value": "70",
    "unit": "%",
    "source_quote": "retain at least 70 % of its capacity after 6,000 full cycles",
    "verified_in_source": true
   },
   {
    "parameter": "full cycles",
    "operator": "=",
    "value": "6,000",
    "unit": "cycles",
    "source_quote": "after 6,000 full cycles",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-09",
  "text": "The residential battery energy storage system grid connection shall comply with VDE-AR-N 4105.",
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

