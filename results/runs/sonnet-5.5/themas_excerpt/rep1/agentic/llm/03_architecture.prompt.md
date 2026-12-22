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
  "id": "R-001",
  "text": "The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.",
  "type": "non-functional",
  "subtype": "portability",
  "constraints": []
 },
 {
  "id": "R-002",
  "text": "The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "text": "The THEMAS system shall identify each thermostat by a unique identifier.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "text": "The THEMAS system shall limit the number of heating or cooling units that can be on at any given time to a maximum number.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "text": "The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "maximum deviation of reported thermostat temperature",
    "operator": "<=",
    "value": "3",
    "unit": "degrees Fahrenheit",
    "source_quote": "maximum deviation value of 3 degrees Fahrenheit",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-006",
  "text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units, then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-008",
  "text": "The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-009",
  "text": "When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-010",
  "text": "When a request for a heating or cooling unit to be turned on is denied, the THEMAS system shall generate an event and record that event.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-011",
  "text": "The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-012",
  "text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-013",
  "text": "The THEMAS system shall provide the supervisor the ability to select between two report types: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "operational history report period",
    "operator": "=",
    "value": "twelve",
    "unit": "months",
    "source_quote": "for the past twelve months",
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

