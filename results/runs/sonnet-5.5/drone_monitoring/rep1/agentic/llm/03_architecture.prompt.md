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
  "id": "DM-1",
  "text": "The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-2",
  "text": "The drone shall capture thermal images of the pipeline during flight.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-3",
  "text": "The system shall detect temperature anomalies that indicate possible leaks.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-4",
  "text": "The system shall transmit detected anomalies to the ground control station together with their GNSS position.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-5",
  "text": "The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery charge (return-to-launch trigger)",
    "operator": "<",
    "value": "25",
    "unit": "%",
    "source_quote": "battery charge drops below 25 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-6",
  "text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "datalink loss duration (return-to-launch trigger)",
    "operator": ">",
    "value": "10",
    "unit": "seconds",
    "source_quote": "datalink is lost for more than 10 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-7",
  "text": "The system shall allow the operator to abort the mission from the ground control station at any time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-8",
  "text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "flight endurance",
    "operator": ">=",
    "value": "40",
    "unit": "minutes",
    "source_quote": "flight endurance of at least 40 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-9",
  "text": "The datalink shall have a range of at least 5 km in line of sight.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "datalink range (line of sight)",
    "operator": ">=",
    "value": "5",
    "unit": "km",
    "source_quote": "range of at least 5 km in line of sight",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-10",
  "text": "The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "obstacle size (collision avoidance applies)",
    "operator": ">",
    "value": "0.5",
    "unit": "m",
    "source_quote": "obstacles larger than 0.5 m",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-11",
  "text": "The drone shall be operable in wind speeds up to 12 m/s.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "operational wind speed",
    "operator": "<=",
    "value": "12",
    "unit": "m/s",
    "source_quote": "wind speeds up to 12 m/s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-12",
  "text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "flight altitude",
    "operator": "<=",
    "value": "120",
    "unit": "m above ground level",
    "source_quote": "flight altitude of 120 m above ground level",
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

