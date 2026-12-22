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
[B1 | section 'Outpatient Appointment Scheduling System - Requirements', line 3] The scheduling system manages outpatient appointments for a regional hospital with 14 clinics. The hospital information system (HIS) holds patient records and is external.
[B2 | section '1. Description of the required behaviour', line 7] Patients shall be able to book, reschedule and cancel appointments online. Some clinics currently book appointments by telephone only. The system shall only offer time slots in which the required clinician and examination room are both available. The system shall send an SMS reminder 48 hours before each appointment.
[B3 | section '1. Description of the required behaviour', line 9] Clinic staff shall be able to block time slots for holidays and training. The hospital wants to reduce no-shows. Confirmed appointments shall be transferred to the hospital information system. When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.
[B4 | section '1. Description of the required behaviour', line 11] The booking pages should load quickly even at peak times. Patient data shall be processed in accordance with the GDPR. Staff users shall log in with two-factor authentication.
[B5 | section '1. Description of the required behaviour', line 13] The system should be highly available.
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

