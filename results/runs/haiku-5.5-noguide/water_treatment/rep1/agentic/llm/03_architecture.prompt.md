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
  "id": "WT-1",
  "text": "The chlorination control system shall dose hypochlorite proportionally to the measured water flow.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-2",
  "text": "The chlorination control system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual free chlorine at outlet",
    "operator": "=",
    "value": "0.3",
    "unit": "mg/L",
    "source_quote": "keep the residual free chlorine at the outlet at 0.3 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-3",
  "text": "The chlorination control system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual chlorine (lower alarm limit)",
    "operator": "<",
    "value": "0.1",
    "unit": "mg/L",
    "source_quote": "residual chlorine is below 0.1 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "residual chlorine (upper alarm limit)",
    "operator": ">",
    "value": "0.6",
    "unit": "mg/L",
    "source_quote": "above 0.6 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "duration of out-of-limit condition before alarm",
    "operator": ">",
    "value": "5",
    "unit": "minutes",
    "source_quote": "for more than 5 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-4",
  "text": "The chlorination control system shall warn the operator when the hypochlorite tank level falls below 15 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "hypochlorite tank level",
    "operator": "<",
    "value": "15",
    "unit": "%",
    "source_quote": "tank level falls below 15 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-5",
  "text": "The chlorination control system shall transmit measured values and alarms to the utility SCADA system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-6",
  "text": "The chlorination control system shall allow operators to switch between automatic and manual dosing on the local HMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-7",
  "text": "The chlorination control system shall stop dosing automatically when the water flow is zero.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "water flow",
    "operator": "=",
    "value": "0",
    "source_quote": "when the water flow is zero",
    "verified_in_source": false
   }
  ]
 },
 {
  "id": "WT-8",
  "text": "The chlorine analyser shall have a measurement accuracy of \u00b10.02 mg/L.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "measurement accuracy",
    "operator": "\u00b1",
    "value": "0.02",
    "unit": "mg/L",
    "source_quote": "measurement accuracy of \u00b10.02 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-9",
  "text": "The chlorination control system shall protect remote access to the controller according to IEC 62443 security level 2.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": [
   {
    "parameter": "IEC 62443 security level",
    "operator": "=",
    "value": "2",
    "source_quote": "IEC 62443 security level 2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-10",
  "text": "The chlorination control system shall retain records of chlorine values for at least 3 years.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": [
   {
    "parameter": "record retention period",
    "operator": ">=",
    "value": "3",
    "unit": "years",
    "source_quote": "retained for at least 3 years",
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

