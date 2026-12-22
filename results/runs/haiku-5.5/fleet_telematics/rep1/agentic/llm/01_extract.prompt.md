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
[B1 | section 'Truck Fleet Telematics System - Requirements', line 3] The telematics system tracks a fleet of 200 refrigerated trucks and supports dispatchers and drivers. The customer's transport management system (TMS) is external.
[B2 | section '1. Description of the required behaviour', line 7] Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). Trucks operate across the EU. The system shall log the cargo temperature every 2 minutes (FT-02). The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).
[B3 | section '1. Description of the required behaviour', line 9] Dispatchers shall see all trucks on a live map (FT-04). Drivers shall receive new transport orders on the in-cab tablet (FT-05). The system shall download driving and rest times from the digital tachograph (FT-06).
[B4 | section '1. Description of the required behaviour', line 11] Delivery confirmations shall be forwarded to the customer TMS (FT-07). The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). Driver location data outside working hours shall not be visible to dispatchers (FT-09).
[B5 | section '1. Description of the required behaviour', line 13] The backend shall provide a REST API for integration with third-party TMS products (FT-10).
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

