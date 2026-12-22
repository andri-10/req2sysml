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
  "id": "AGV-01",
  "text": "The fleet manager shall receive transport orders from the WMS and assign each transport order to an available AGV.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-02",
  "text": "Each AGV shall navigate to pick-up and drop-off locations without requiring physical guide lines.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-03",
  "text": "Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "load capacity",
    "operator": "<=",
    "value": "1,000",
    "unit": "kg",
    "source_quote": "with a load of up to 1,000 kg",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-04",
  "text": "The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "AGV-05",
  "text": "An AGV shall drive to a free charging station when its battery level falls below 20 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery level threshold",
    "operator": "<",
    "value": "20",
    "unit": "%",
    "source_quote": "falls below 20 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-06",
  "text": "The fleet manager shall report the completion of each transport order to the WMS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-07",
  "text": "An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "person detection distance",
    "operator": "<=",
    "value": "1",
    "unit": "m",
    "source_quote": "a person is detected within 1 m in its direction of travel",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-08",
  "text": "Each AGV shall travel at a maximum speed of 2 m/s when unloaded and at a maximum speed of 1.2 m/s when loaded.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "maximum speed (unloaded)",
    "operator": "<=",
    "value": "2",
    "unit": "m/s",
    "source_quote": "a maximum speed of 2 m/s when unloaded",
    "verified_in_source": true
   },
   {
    "parameter": "maximum speed (loaded)",
    "operator": "<=",
    "value": "1.2",
    "unit": "m/s",
    "source_quote": "1.2 m/s when loaded",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-09",
  "text": "The fleet shall handle at least 120 pallet movements per hour.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "pallet movement throughput",
    "operator": ">=",
    "value": "120",
    "unit": "pallet movements per hour",
    "source_quote": "at least 120 pallet movements per hour",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-10",
  "text": "Each AGV shall position pallets at drop-off locations with an accuracy of \u00b110 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "pallet positioning accuracy",
    "operator": "\u00b1",
    "value": "10",
    "unit": "mm",
    "source_quote": "with an accuracy of \u00b110 mm",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-11",
  "text": "If communication between an AGV and the fleet manager is lost, the AGV shall stop safely and wait for reconnection.",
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

