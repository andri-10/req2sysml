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
  "text": "The ACC shall allow the driver to activate ACC and set a target speed from 30 km/h to 180 km/h.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "target speed",
    "operator": ">=",
    "value": "30",
    "unit": "km/h",
    "source_quote": "set a target speed between 30 and 180 km/h",
    "verified_in_source": true
   },
   {
    "parameter": "target speed",
    "operator": "<=",
    "value": "180",
    "unit": "km/h",
    "source_quote": "set a target speed between 30 and 180 km/h",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-02",
  "text": "The ACC shall maintain the set speed when no preceding vehicle is detected ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-03",
  "text": "The ACC shall detect a preceding vehicle in the same lane at distances up to 150 m ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "detection distance ahead",
    "operator": "<=",
    "value": "150",
    "unit": "m",
    "source_quote": "detect a preceding vehicle in the same lane up to 150 m ahead",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-04",
  "text": "The ACC shall adjust the vehicle speed to maintain the driver-selected time gap to the preceding vehicle.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-05",
  "text": "The ACC shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "selectable time gap",
    "operator": "in",
    "value": "1.0, 1.5, 2.0",
    "unit": "s",
    "source_quote": "select one of three time gaps: 1.0 s, 1.5 s or 2.0 s",
    "verified_in_source": false
   }
  ]
 },
 {
  "id": "ACC-06",
  "text": "The ACC shall deactivate when the driver presses the brake pedal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-07",
  "text": "The ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-08",
  "text": "The ACC shall command a deceleration that does not exceed 3.5 m/s\u00b2.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "commanded deceleration",
    "operator": "<=",
    "value": "3.5",
    "unit": "m/s\u00b2",
    "source_quote": "The deceleration commanded by ACC shall not exceed 3.5 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-09",
  "text": "The ACC function shall be developed according to ISO 26262 at ASIL B.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "ACC-10",
  "text": "The ACC shall react to a cut-in vehicle within 300 ms of its detection.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "reaction time after cut-in vehicle detection",
    "operator": "<=",
    "value": "300",
    "unit": "ms",
    "source_quote": "react to a cut-in vehicle within 300 ms of its detection",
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

