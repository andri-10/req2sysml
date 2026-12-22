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
[B1 | section 'Ertms/Etcs Functional Requirements Specification (Frs) - Excerpt', line 3] Source: ERA/ERTMS/003204, ERTMS/ETCS Functional Requirements Specification FRS, version 5.00, 2007-06-21, as included in the PURE dataset (Ferrari, Spagnolo and Gnesi, 2017; Zenodo record 1414117, CC BY 4.0). Excerpt prepared for the Req2SysML benchmark: only the requirements listed below were selected; requirement text is verbatim, the trailing priority marker "M" (mandatory) of the source is shown as "[M]". Section titles are paraphrased.
[B2 | section 'Ertms/Etcs Functional Requirements Specification (Frs) - Excerpt', line 9] ETCS (European Train Control System) consists of trackside equipment, including the Radio Block Centre (RBC), and on-board (trainborne) equipment with the Driver Machine Interface (DMI).
[B3 | section 'Train Integrity', line 14] 4.9.5.1 The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS [M] 4.9.5.4 The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. [M]
[B4 | section 'Train Data', line 19] 4.9.9.1 The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area [M]
[B5 | section 'Co-Operative Revocation Of Movement Authority', line 23] 4.9.10.1 It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. [M] 4.9.10.2 The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. [M] 4.9.10.3 The new target location shall be checked for acceptance by the on board. [M] 4.9.10.4 If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. [M]
[B6 | section 'Rbc/Rbc Handover', line 30] 4.9.12.1 The train shall be able to automatically pass from one RBC area to another without driver intervention. [M] 4.9.12.2 If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). [M] 4.9.12.3 If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. [M]
[B7 | section 'Failures Of Trainborne Equipment', line 36] 5.2.1.1 If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. [M] 5.2.1.2a The occurrence of a failure shall be displayed on the DMI. [M] 5.2.1.2c In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. [M]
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

