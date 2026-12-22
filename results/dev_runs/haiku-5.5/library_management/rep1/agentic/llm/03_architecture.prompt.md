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
  "id": "LIB-01",
  "text": "The kiosk shall identify the borrower by reading the university ID card.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-02",
  "text": "The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-03",
  "text": "The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "unpaid fees",
    "operator": ">",
    "value": "10",
    "unit": "EUR",
    "source_quote": "unpaid fees above 10 EUR",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LIB-04",
  "text": "The kiosk shall print or email a receipt listing all borrowed items and their due dates.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-05",
  "text": "The return machine shall accept returned items at any time and reactivate their security tags.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-06",
  "text": "The security gate shall raise an alarm when an item with an active security tag passes through it.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-07",
  "text": "The system shall send a reminder email three days before the due date of each loan.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "reminder lead time before due date",
    "operator": "=",
    "value": "three",
    "unit": "days",
    "source_quote": "three days before the due date",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LIB-08",
  "text": "The self-service system shall complete a loan transaction of up to five items in less than 30 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "loan transaction duration",
    "operator": "<",
    "value": "30",
    "unit": "seconds",
    "source_quote": "shall take less than 30 seconds",
    "verified_in_source": true
   },
   {
    "parameter": "items per loan transaction",
    "operator": "<=",
    "value": "five",
    "unit": "items",
    "source_quote": "up to five items",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LIB-09",
  "text": "The self-service system shall require borrowers to authenticate via the university SSO service before displaying their loan history.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "LIB-10",
  "text": "The kiosk user interface shall conform to WCAG 2.1 level AA.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 },
 {
  "id": "LIB-11",
  "text": "The self-service system shall be available during all library opening hours.",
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

