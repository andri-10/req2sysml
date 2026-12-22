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
[B1 | section 'Ambulatory Insulin Pump - Requirements', line 3] The ambulatory insulin pump delivers basal and bolus insulin to patients with type 1 diabetes. A continuous glucose monitor (CGM) and the patient's smartphone are external devices.
[B2 | section '1. Background', line 7] This specification covers the pump only, not the infusion set.
[B3 | section '2. Functional requirements', line 11] - **IP-01**: The pump shall deliver basal insulin according to a programmable 24-hour profile.
[B4 | section '2. Functional requirements', line 12] - **IP-02**: The patient shall be able to request a bolus dose between 0.05 and 25 units.
[B5 | section '2. Functional requirements', line 13] - **IP-03**: The pump shall receive glucose readings from the CGM every 5 minutes.
[B6 | section '2. Functional requirements', line 14] - **IP-04**: The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.
[B7 | section '2. Functional requirements', line 15] - **IP-05**: The pump shall display the remaining insulin, the battery status and the last bolus.
[B8 | section '3. Non-functional requirements', line 19] - **IP-06**: The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.
[B9 | section '3. Non-functional requirements', line 20] - **IP-07**: A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount.
[B10 | section '3. Non-functional requirements', line 21] - **IP-08**: Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more.
[B11 | section '3. Non-functional requirements', line 22] - **IP-09**: The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.
[B12 | section '3. Non-functional requirements', line 23] - **IP-10**: Only paired devices shall be able to send commands to the pump.
[B13 | section '3. Non-functional requirements', line 24] - **IP-11**: The pump software shall be developed according to IEC 62304 class C.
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

