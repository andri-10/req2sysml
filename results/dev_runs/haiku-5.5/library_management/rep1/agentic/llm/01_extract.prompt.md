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

Document name: requirements.md
The document is given as numbered blocks `[B<n> | location] text`.

<document>
[B1 | section 'University Library Self-Service System - Requirements', line 3] The self-service system lets university members borrow and return books without staff assistance. It integrates with the existing library catalogue and the university single sign-on (SSO) service.
[B2 | section '1. Background', line 7] The library holds about 800,000 items.
[B3 | section '2. Functional requirements', line 11] - **LIB-01**: The kiosk shall identify the borrower by reading the university ID card.
[B4 | section '2. Functional requirements', line 12] - **LIB-02**: The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.
[B5 | section '2. Functional requirements', line 13] - **LIB-03**: The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.
[B6 | section '2. Functional requirements', line 14] - **LIB-04**: The kiosk shall print or email a receipt listing all borrowed items and their due dates.
[B7 | section '2. Functional requirements', line 15] - **LIB-05**: The return machine shall accept returned items at any time and reactivate their security tags.
[B8 | section '2. Functional requirements', line 16] - **LIB-06**: The security gate shall raise an alarm when an item with an active security tag passes through it.
[B9 | section '2. Functional requirements', line 17] - **LIB-07**: The system shall send a reminder email three days before the due date of each loan.
[B10 | section '3. Non-functional requirements', line 21] - **LIB-08**: A complete loan transaction of up to five items shall take less than 30 seconds.
[B11 | section '3. Non-functional requirements', line 22] - **LIB-09**: Borrowers shall authenticate via the university SSO service before viewing their loan history.
[B12 | section '3. Non-functional requirements', line 23] - **LIB-10**: The kiosk user interface shall conform to WCAG 2.1 level AA.
[B13 | section '3. Non-functional requirements', line 24] - **LIB-11**: The self-service system shall be available during all library opening hours.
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

