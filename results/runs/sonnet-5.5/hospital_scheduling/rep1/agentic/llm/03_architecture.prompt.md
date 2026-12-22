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
  "text": "The system shall allow patients to book, reschedule and cancel appointments online.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "text": "The system shall only offer time slots in which the required clinician and the required examination room are both available.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "text": "The system shall send an SMS reminder to the patient 48 hours before each appointment.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "reminder lead time before appointment",
    "operator": "=",
    "value": "48",
    "unit": "hours",
    "source_quote": "48 hours before each appointment",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-004",
  "text": "The system shall allow clinic staff to block time slots for holidays and training.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "text": "The system shall transfer confirmed appointments to the hospital information system (HIS).",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "text": "When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "text": "The system should load the booking pages quickly, including at peak times.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-008",
  "text": "The system shall process patient data in accordance with the GDPR.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "R-009",
  "text": "The system shall require staff users to log in using two-factor authentication.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "R-010",
  "text": "The system should be highly available.",
  "type": "non-functional",
  "subtype": "availability",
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

