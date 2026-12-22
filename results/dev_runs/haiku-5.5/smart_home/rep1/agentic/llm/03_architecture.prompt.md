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
  "id": "SH-01",
  "text": "The system shall enable the resident to switch any light on or off from the mobile app.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-02",
  "text": "The system shall maintain each room at the temperature set point defined in the heating schedule.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-03",
  "text": "The system shall lock all external doors when the resident activates away mode.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-04",
  "text": "The system shall send a push notification to the resident when motion is detected while away mode is active.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-05",
  "text": "The system shall record a video clip of at least 30 seconds when a security camera detects motion.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "video clip duration",
    "operator": ">=",
    "value": "30",
    "unit": "s",
    "source_quote": "record a video clip of at least 30 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SH-06",
  "text": "The system shall turn on the hallway lights at sunset and turn them off at 23:00.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "hallway lights off time",
    "operator": "=",
    "value": "23:00",
    "unit": "",
    "source_quote": "turn them off at 23:00",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SH-07",
  "text": "The system shall cause commands issued from the mobile app to take effect within 1 second on the local network.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "command effect latency",
    "operator": "<=",
    "value": "1",
    "unit": "s",
    "source_quote": "take effect within 1 second on the local network",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SH-08",
  "text": "The system shall encrypt all communication between the mobile app and the hub using TLS 1.3.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "SH-09",
  "text": "The hub shall continue executing local automations when the internet connection is unavailable.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "SH-10",
  "text": "The mobile app shall be intuitive for elderly residents.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 },
 {
  "id": "SH-11",
  "text": "The hub shall consume less than 5 W in normal operation.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "power consumption",
    "operator": "<",
    "value": "5",
    "unit": "W",
    "source_quote": "consume less than 5 W in normal operation",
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

