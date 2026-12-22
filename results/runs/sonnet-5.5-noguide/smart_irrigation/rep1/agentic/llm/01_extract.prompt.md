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
[B1 | section 'Smart Irrigation Controller For Orchards - Requirements', line 3] The irrigation controller waters an apple orchard of 12 hectares divided into six zones. Water comes from a well with an electric pump. The regional weather service is an external data source.
[B2 | section '1 Description of the required behaviour', line 7] The system shall measure the soil moisture in each zone. The orchard owner currently irrigates manually twice a week. The system shall open the valve of a zone when its soil moisture falls below the configured threshold. The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.
[B3 | section '1 Description of the required behaviour', line 9] The pump shall only run while at least one zone valve is open. Soil in the orchard is mostly sandy loam. The system shall record the water volume used per zone and per day. The farmer shall be able to view moisture levels and water consumption on a web dashboard.
[B4 | section '1 Description of the required behaviour', line 11] The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. Sensor nodes shall operate for at least two years on one battery set. The dashboard should be simple enough for farmers with little computer experience.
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

