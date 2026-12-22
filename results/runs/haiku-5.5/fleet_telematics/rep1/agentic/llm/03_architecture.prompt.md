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
  "id": "FT-01",
  "text": "The truck telematics unit shall report its position to the fleet backend every 60 seconds while the ignition is on.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "position reporting interval",
    "operator": "=",
    "value": "60",
    "unit": "seconds",
    "source_quote": "every 60 seconds while the ignition is on",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-02",
  "text": "The telematics system shall log the cargo temperature every 2 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "cargo temperature logging interval",
    "operator": "=",
    "value": "2",
    "unit": "minutes",
    "source_quote": "log the cargo temperature every 2 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-03",
  "text": "The telematics system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-04",
  "text": "The dispatcher interface shall display all trucks on a live map.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-05",
  "text": "The system shall deliver new transport orders to drivers on the in-cab tablet.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-06",
  "text": "The telematics system shall download driving and rest times from the digital tachograph.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-07",
  "text": "The telematics system shall forward delivery confirmations to the customer TMS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-08",
  "text": "The telematics unit shall store up to 30 days of data while out of network coverage.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "offline data storage duration",
    "operator": "<=",
    "value": "30",
    "unit": "days",
    "source_quote": "store up to 30 days of data while out of network coverage",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-09",
  "text": "The system shall not make driver location data outside working hours visible to dispatchers.",
  "type": "non-functional",
  "subtype": "privacy",
  "constraints": []
 },
 {
  "id": "FT-10",
  "text": "The fleet backend shall provide a REST API for integration with third-party TMS products.",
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

