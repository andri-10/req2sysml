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
  "id": "EPS-010",
  "text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-020",
  "text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-030",
  "text": "The EPS shall provide a regulated 3.3 V bus, a regulated 5 V bus, and an unregulated battery bus.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "regulated bus voltage (3.3 V bus)",
    "operator": "=",
    "value": "3.3",
    "unit": "V",
    "source_quote": "regulated 3.3 V and 5 V buses",
    "verified_in_source": true
   },
   {
    "parameter": "regulated bus voltage (5 V bus)",
    "operator": "=",
    "value": "5",
    "unit": "V",
    "source_quote": "regulated 3.3 V and 5 V buses",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-040",
  "text": "The EPS shall provide each payload output with an individually switchable, current-limited channel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-050",
  "text": "The EPS shall report bus voltages, bus currents and battery temperature to the OBC on request.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-060",
  "text": "The EPS shall switch off non-essential loads when the battery voltage falls below 6.4 V.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery voltage threshold",
    "operator": "<",
    "value": "6.4",
    "unit": "V",
    "source_quote": "when the battery voltage drops below 6.4 V",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-070",
  "text": "The EPS shall heat the battery when the battery temperature falls below 0 \u00b0C.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery temperature threshold",
    "operator": "<",
    "value": "0",
    "unit": "\u00b0C",
    "source_quote": "when its temperature falls below 0 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-080",
  "text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "orbit-average power",
    "operator": ">=",
    "value": "6",
    "unit": "W",
    "source_quote": "an orbit-average power of at least 6 W at end of life",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-090",
  "text": "The EPS boards and battery shall have a total mass of no more than 350 g.",
  "type": "non-functional",
  "subtype": "physical",
  "constraints": [
   {
    "parameter": "total mass (EPS boards and battery)",
    "operator": "<=",
    "value": "350",
    "unit": "g",
    "source_quote": "a total mass not exceeding 350 g",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-100",
  "text": "The EPS shall automatically recover from a single-event latch-up.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "EPS-110",
  "text": "The EPS shall withstand a total ionising dose of 10 krad.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "total ionising dose",
    "operator": "=",
    "value": "10",
    "unit": "krad",
    "source_quote": "withstand a total ionising dose of 10 krad",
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

