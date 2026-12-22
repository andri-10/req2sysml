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
  "id": "EVC-001",
  "text": "The station shall authorise a charging session either by RFID card or by a remote start command from the CPO back-end.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-002",
  "text": "The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-003",
  "text": "The station shall deliver DC charging power of up to 150 kW.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "DC charging power",
    "operator": "<=",
    "value": "150",
    "unit": "kW",
    "source_quote": "deliver DC charging power of up to 150 kW",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-004",
  "text": "The station shall measure the energy delivered in each session.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-005",
  "text": "The station display shall show the state of charge, the delivered energy and the elapsed time during charging.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-006",
  "text": "The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-007",
  "text": "The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-008",
  "text": "The station shall interrupt charging within 100 ms when an insulation fault is detected.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "charging interruption time after insulation fault detection",
    "operator": "<=",
    "value": "100",
    "unit": "ms",
    "source_quote": "interrupt charging within 100 ms when an insulation fault is detected",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-009",
  "text": "The energy meter shall be calibration-law compliant, meeting MID class B.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "EVC-010",
  "text": "The station shall achieve an availability of at least 97 % per calendar year.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "availability",
    "operator": ">=",
    "value": "97",
    "unit": "%",
    "source_quote": "an availability of at least 97 % per calendar year",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-011",
  "text": "The station shall operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "ambient temperature (minimum)",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "ambient temperature (maximum)",
    "operator": "<=",
    "value": "45",
    "unit": "\u00b0C",
    "source_quote": "operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-012",
  "text": "The station shall use TLS with client certificates for communication with the CPO back-end.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "EVC-013",
  "text": "The station display shall present user instructions in at least English and German.",
  "type": "non-functional",
  "subtype": "usability",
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

