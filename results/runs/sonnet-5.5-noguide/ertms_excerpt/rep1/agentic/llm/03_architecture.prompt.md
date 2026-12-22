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
  "id": "4.9.5.1",
  "text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.5.4",
  "text": "The ETCS shall allow the driver to manually confirm the train integrity to the RBC, and the confirmation shall require the train to be stationary.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.9.1",
  "text": "The on-board equipment shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.1",
  "text": "The ETCS shall allow a Movement Authority that has already been issued to a train to be revoked in a co-operative way between the RBC and the train.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.2",
  "text": "The ETCS shall allow the co-operative revocation of the Movement Authority to a new target location proposed by the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.3",
  "text": "The on-board equipment shall check the new target location for acceptance.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.4",
  "text": "If the train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.1",
  "text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.2",
  "text": "If the train is equipped with two operational radios, the system shall incur no performance penalty in train spacing and train speed as a result of a transition from one RBC to another.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "4.9.12.3",
  "text": "If the train is equipped with only one operational radio, the system shall still allow the train to pass from one RBC to another, although a performance penalty may result.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "5.2.1.1",
  "text": "If failures of the trainborne equipment compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "5.2.1.2a",
  "text": "The ETCS shall display the occurrence of a failure on the DMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.2c",
  "text": "In ETCS with RBC, the ETCS trainborne equipment shall, if possible, transmit the restriction on performance to the RBC.",
  "type": "functional",
  "subtype": null,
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

