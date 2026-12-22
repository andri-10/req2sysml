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
  "id": "IP-01",
  "text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "basal profile duration",
    "operator": "=",
    "value": "24",
    "unit": "hour",
    "source_quote": "programmable 24-hour profile",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-02",
  "text": "The pump shall allow the patient to request a bolus dose between 0.05 and 25 units.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "bolus dose",
    "operator": ">=",
    "value": "0.05",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   },
   {
    "parameter": "bolus dose",
    "operator": "<=",
    "value": "25",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-03",
  "text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "glucose reading interval",
    "operator": "=",
    "value": "5",
    "unit": "minutes",
    "source_quote": "every 5 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-04",
  "text": "The pump shall suspend basal delivery when the CGM glucose value is below 70 mg/dL.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "CGM glucose value (suspension trigger)",
    "operator": "<",
    "value": "70",
    "unit": "mg/dL",
    "source_quote": "falls below 70 mg/dL",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-05",
  "text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "IP-06",
  "text": "The pump shall detect an occlusion and raise an alarm before more than 1 unit of insulin is missed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "missed insulin volume (at time of alarm)",
    "operator": "<=",
    "value": "1",
    "unit": "unit",
    "source_quote": "before more than 1 unit of insulin is missed",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-07",
  "text": "The pump shall ensure that a single fault does not result in delivery of more than 0.5 units of insulin above the programmed amount.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "over-delivery above programmed amount due to a single fault",
    "operator": "<=",
    "value": "0.5",
    "unit": "units",
    "source_quote": "more than 0.5 units of insulin above the programmed amount",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-08",
  "text": "The pump shall deliver bolus volumes of 1 unit or more with delivery accuracy within \u00b15 %.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "delivery accuracy",
    "operator": "\u00b1",
    "value": "5",
    "unit": "%",
    "source_quote": "within \u00b15 %",
    "verified_in_source": true
   },
   {
    "parameter": "bolus volume",
    "operator": ">=",
    "value": "1",
    "unit": "unit",
    "source_quote": "bolus volumes of 1 unit or more",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-09",
  "text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "warning lead time before depletion",
    "operator": ">=",
    "value": "4",
    "unit": "hours",
    "source_quote": "at least 4 hours before",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-10",
  "text": "The pump shall accept commands only from paired devices.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "IP-11",
  "text": "The pump software shall be developed in accordance with IEC 62304 class C.",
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

