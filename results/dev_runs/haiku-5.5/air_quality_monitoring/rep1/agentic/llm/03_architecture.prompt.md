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
  "id": "AQ-01",
  "text": "The station shall measure NO2 and O3 concentrations.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-02",
  "text": "The station shall measure PM2.5 and PM10 concentrations.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-03",
  "text": "The station shall transmit 10-minute averages to the data platform.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "averaging interval",
    "operator": "=",
    "value": "10",
    "unit": "min",
    "source_quote": "10-minute averages",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-04",
  "text": "The data platform shall flag measurements that fail plausibility checks.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-05",
  "text": "The data platform shall publish validated hourly values on the open-data portal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-06",
  "text": "The platform shall alert the operator when the PM10 daily mean exceeds 50 \u00b5g/m\u00b3.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "PM10 daily mean",
    "operator": ">",
    "value": "50",
    "unit": "\u00b5g/m\u00b3",
    "source_quote": "PM10 daily mean exceeds 50 \u00b5g/m\u00b3",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-07",
  "text": "The station shall operate autonomously on solar power for at least 5 days without sunshine.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "autonomous operation without sunshine",
    "operator": ">=",
    "value": "5",
    "unit": "days",
    "source_quote": "operate autonomously on solar power for at least 5 days without sunshine",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-08",
  "text": "The station shall keep measurement uncertainty for NO2 at the hourly limit value at or below 25 %.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "measurement uncertainty for NO2 at the hourly limit value",
    "operator": "<=",
    "value": "25",
    "unit": "%",
    "source_quote": "Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-09",
  "text": "The station shall buffer at least 7 days of data locally when the mobile network is unavailable.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "local data buffer duration",
    "operator": ">=",
    "value": "7",
    "unit": "days",
    "source_quote": "buffer at least 7 days of data locally",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-10",
  "text": "The system shall ensure that data exports follow the INSPIRE data specification for environmental monitoring facilities.",
  "type": "non-functional",
  "subtype": "interoperability",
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

