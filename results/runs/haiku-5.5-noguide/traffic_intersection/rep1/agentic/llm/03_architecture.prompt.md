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
  "id": "TS-01",
  "text": "The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-02",
  "text": "The controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-03",
  "text": "The controller shall give approaching trams priority by extending or advancing their green phase.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-04",
  "text": "The controller shall send its signal plan status and detector counts to the TMC every 1 minute.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "reporting interval",
    "operator": "=",
    "value": "1",
    "unit": "minute",
    "source_quote": "every minute",
    "verified_in_source": false
   }
  ]
 },
 {
  "id": "TS-05",
  "text": "The external TMC shall be able to remotely switch the controller to a predefined fixed-time plan.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-06",
  "text": "The controller shall switch all signals to flashing amber within 300 ms of detecting conflicting green signals.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "response time",
    "operator": "<=",
    "value": "300",
    "unit": "ms",
    "source_quote": "within 300 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-07",
  "text": "The controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "pedestrian walking speed",
    "operator": "=",
    "value": "1.2",
    "unit": "m/s",
    "source_quote": "walking speed of 1.2 m/s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-08",
  "text": "If all vehicle detectors fail, the controller shall fall back to the fixed-time plan.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-09",
  "text": "The equipment shall operate within an ambient temperature range of -25 \u00b0C to 60 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "operating temperature",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "between -25 \u00b0C and 60 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "operating temperature",
    "operator": "<=",
    "value": "60",
    "unit": "\u00b0C",
    "source_quote": "between -25 \u00b0C and 60 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-10",
  "text": "The controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
  "type": "non-functional",
  "subtype": "safety",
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

