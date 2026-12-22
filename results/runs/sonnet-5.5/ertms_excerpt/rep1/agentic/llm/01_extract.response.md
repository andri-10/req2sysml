```json
{
  "requirements": [
    {
      "id": "4.9.5.1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS",
      "normalized_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "4.9.5.4",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
      "normalized_text": "The ETCS shall allow the driver to confirm the train integrity to the RBC manually, and the confirmation shall require the train to be stationary.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The system performing the function is not named; the driver is the actor, so the ETCS (DMI/on-board) is assumed",
        "'Stationary' is not defined with a measurable speed value"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The source text states the driver as the subject; the normalized text assigns the capability to the ETCS."
      ]
    },
    {
      "id": "4.9.9.1",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
      "normalized_text": "The ETCS on-board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'on board' is used without 'ETCS'",
        "'train data' is not defined in this excerpt",
        "The two triggering conditions are joined by 'or', so it is unclear whether either alone is sufficient"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.1",
      "id_from_source": true,
      "block": "B5",
      "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
      "normalized_text": "The ETCS shall allow a Movement Authority that has already been issued to a train to be revoked in a co-operative way between the RBC and the train.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The actor is not stated ('It shall be possible')",
        "'Co-operative way' is not defined in this requirement"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.2",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
      "normalized_text": "The ETCS shall allow the co-operative revocation of the Movement Authority to a new target location proposed by the RBC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The actor is not stated",
        "The abbreviation 'MA' is used without definition in this excerpt"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "'MA' is read as Movement Authority based on 4.9.10.1."
      ]
    },
    {
      "id": "4.9.10.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The new target location shall be checked for acceptance by the on board.",
      "normalized_text": "The on-board shall check the new target location for acceptance.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The acceptance check criteria are not specified here (4.9.10.4 gives only the case where the train cannot stop)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.4",
      "id_from_source": true,
      "block": "B5",
      "original_text": "If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.",
      "normalized_text": "If a train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The condition 'cannot stop' does not specify how it is determined (for example braking curve or distance)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.1",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
      "normalized_text": "The train shall be able to pass automatically from one RBC area to another without driver intervention.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.2",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
      "normalized_text": "If the train is equipped with two operational radios, a transition from one RBC to another shall cause no performance penalty in train spacing and train speed.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Performance penalty' is not quantified; no measurable thresholds for train spacing or train speed are given"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The condition 'two operational radios' is a precondition, not a measurable constraint, so it is not listed in constraints."
      ]
    },
    {
      "id": "4.9.12.3",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
      "normalized_text": "If the train is equipped with only one operational radio, the train shall still be able to pass from one RBC to another, possibly with a performance penalty.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'might result in' is permissive and not testable",
        "'Performance penalty' is not quantified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "5.2.1.1",
      "id_from_source": true,
      "block": "B7",
      "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
      "normalized_text": "If failures of the trainborne equipment compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Immediately' has no measurable time value",
        "'Compromise the safety of train supervision' is not defined",
        "The type of brake command (service or emergency) is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The requirement is safety-related, but it describes a behaviour (command the brake, stop the train), so it is classed as functional."
      ]
    },
    {
      "id": "5.2.1.2a",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The occurrence of a failure shall be displayed on the DMI.",
      "normalized_text": "The ETCS shall display the occurrence of a failure on the DMI.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The kind of failure is not specified (presumably trainborne equipment failures)",
        "No timing or display format is given"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "5.2.1.2c",
      "id_from_source": true,
      "block": "B7",
      "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
      "normalized_text": "In ETCS with RBC, the ETCS trainborne equipment shall, if possible, transmit the restriction on performance to the RBC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'This restriction on performance' refers to a preceding requirement (probably 5.2.1.2b) that is not in the excerpt",
        "'If possible' does not say under which conditions transmission is possible",
        "The actor is not stated"
      ],
      "confidence": 0.75,
      "inferred_notes": [
        "The sender is assumed to be the ETCS trainborne equipment because the sentence is passive."
      ]
    }
  ],
  "notes": [
    "The excerpt is a selection from the ERTMS/ETCS FRS; the IDs have gaps (for example 4.9.5.2, 4.9.5.3 and 5.2.1.2b are missing), so some referenced context is absent.",
    "The trailing priority marker [M] (mandatory) applies to all extracted requirements. It is not included in original_text.",
    "In B3, B5, B6 and B7 several requirements share one block line, and each was split by its source ID.",
    "B1 and B2 (source information and system description) contain no requirements."
  ]
}
```