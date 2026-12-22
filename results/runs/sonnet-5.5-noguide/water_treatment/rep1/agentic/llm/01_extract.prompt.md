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
[B1 | section 'Drinking Water Chlorination Control - Requirements', line 3] The chlorination control system doses sodium hypochlorite into the outlet of a small drinking water treatment plant. The SCADA system of the water utility is external.
[B2 | section '1 Context', line 7] The plant supplies a town of 15,000 inhabitants.
[B3 | section '2 System requirements', line 11] WT-1 The system shall dose hypochlorite proportionally to the measured water flow.
[B4 | section '2 System requirements', line 13] WT-2 The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.
[B5 | section '2 System requirements', line 15] WT-3 The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.
[B6 | section '2 System requirements', line 17] WT-4 The system shall warn the operator when the hypochlorite tank level falls below 15 %.
[B7 | section '2 System requirements', line 19] WT-5 The system shall transmit measured values and alarms to the utility SCADA system.
[B8 | section '2 System requirements', line 21] WT-6 Operators shall be able to switch between automatic and manual dosing on the local HMI.
[B9 | section '2 System requirements', line 23] WT-7 Dosing shall stop automatically when the water flow is zero.
[B10 | section '2 System requirements', line 25] WT-8 The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L.
[B11 | section '2 System requirements', line 27] WT-9 Remote access to the controller shall be protected according to IEC 62443 security level 2.
[B12 | section '2 System requirements', line 29] WT-10 Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.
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

