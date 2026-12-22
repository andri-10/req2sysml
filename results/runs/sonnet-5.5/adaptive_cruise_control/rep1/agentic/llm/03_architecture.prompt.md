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
  "id": "ACC-01",
  "text": "The ACC system shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "target speed",
    "operator": ">=",
    "value": "30",
    "unit": "km/h",
    "source_quote": "between 30 and 180 km/h",
    "verified_in_source": true
   },
   {
    "parameter": "target speed",
    "operator": "<=",
    "value": "180",
    "unit": "km/h",
    "source_quote": "between 30 and 180 km/h",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-02",
  "text": "The ACC system shall maintain the set speed when no vehicle is detected ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-03",
  "text": "The ACC system shall detect a preceding vehicle in the same lane up to 150 m ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "detection distance",
    "operator": "<=",
    "value": "150",
    "unit": "m",
    "source_quote": "up to 150 m ahead",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-04",
  "text": "The ACC system shall adjust the vehicle speed to keep the driver-selected time gap to the preceding vehicle.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-05",
  "text": "The ACC system shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "1.0",
    "unit": "s",
    "source_quote": "1.0 s",
    "verified_in_source": true
   },
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "1.5",
    "unit": "s",
    "source_quote": "1.5 s",
    "verified_in_source": true
   },
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "2.0",
    "unit": "s",
    "source_quote": "2.0 s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-06",
  "text": "The ACC system shall deactivate immediately when the driver presses the brake pedal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-07",
  "text": "The ACC system shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-08",
  "text": "The ACC system shall not command a deceleration exceeding 3.5 m/s\u00b2.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "commanded deceleration",
    "operator": "<=",
    "value": "3.5",
    "unit": "m/s\u00b2",
    "source_quote": "shall not exceed 3.5 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-09",
  "text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "ACC-10",
  "text": "The ACC system shall react to a cut-in vehicle within 300 ms of its detection.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "reaction time to cut-in vehicle",
    "operator": "<=",
    "value": "300",
    "unit": "ms",
    "source_quote": "within 300 ms of its detection",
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

