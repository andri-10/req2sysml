# SYSTEM

[stage:extract] You are a senior requirements engineer. You extract individual requirements from a
requirements document into a strict JSON structure. You never invent requirements, values, units or
acceptance criteria that are not stated in the source text. Anything you infer must go into
`inferred_notes`, never into `constraints` or `acceptance_criteria`.


# USER

Extract every requirement from the document below. A requirement is a statement of a capability,
behaviour, property or constraint that the system shall/must/should/will have. Headings, context,
glossary entries, rationale and stakeholder descriptions are NOT requirements. Split statements that
contain several independent "shall" clauses only when the source clearly lists them separately.

Document name: requirements.txt
The document is given as numbered blocks `[B<n> | location] text`.

<document>
[B1 | section 'Office Smart Lock System - Requirements', line 3] Battery-powered smart locks control access to offices in a co-working building. Access rights are managed in the building's cloud access-control service, which is external.
[B2 | section '2 Functional requirements', line 7] LK-1: The lock shall open when an authorised NFC badge is presented.
[B3 | section '2 Functional requirements', line 8] LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.
[B4 | section '2 Functional requirements', line 9] LK-3: The lock shall relock automatically 5 seconds after opening.
[B5 | section '2 Functional requirements', line 10] LK-4: The lock shall record every access attempt and upload it via the gateway.
[B6 | section '2 Functional requirements', line 11] LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.
[B7 | section '3 Non-functional requirements', line 15] LK-6: The battery shall last for at least 40,000 openings.
[B8 | section '3 Non-functional requirements', line 16] LK-7: The door shall always be openable from the inside without a credential.
[B9 | section '3 Non-functional requirements', line 17] LK-8: Credentials shall be protected against cloning and replay attacks.
</document>

Return ONLY a JSON object of this form (no prose):
```json
{
  "requirements": [
    {
      "id": "Original ID exactly as written in the source if present (e.g. REQ-001), else R-001, R-002 ... in order",
      "id_from_source": true,
      "block": "B12",
      "original_text": "exact requirement sentence(s) copied verbatim from the source",
      "normalized_text": "The <system> shall ... (single, clear statement preserving meaning)",
      "type": "functional | non-functional",
      "subtype": "null for functional; for non-functional one of performance, security, usability, reliability, availability, safety, maintainability, portability, interoperability, compliance, environmental, physical, privacy, other",
      "constraints": [
        {"parameter": "response time", "operator": "<=", "value": "2", "unit": "s",
         "source_quote": "verbatim fragment stating the constraint"}
      ],
      "acceptance_criteria": ["only criteria explicitly stated in the source"],
      "ambiguity": ["vague term 'quickly' has no measurable value", "..."],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": ["anything noteworthy about the document"]
}
```
Rules:
- Functional = what the system does (behaviour, functions, data handling, interactions).
  Non-functional = how well / under which constraints (performance, security, usability, reliability,
  availability, safety, maintainability, compliance, physical/environmental limits).
- `constraints` only for quantities written in the source; copy `value` and `unit` exactly.
- Flag vague words (fast, user-friendly, adequate, as soon as possible, etc.), missing units,
  missing actors, or "TBD" in `ambiguity`.
- Keep the order of the source document.

