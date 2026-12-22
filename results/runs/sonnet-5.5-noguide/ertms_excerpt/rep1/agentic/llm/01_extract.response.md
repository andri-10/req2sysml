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
      "normalized_text": "The ETCS shall allow the driver to manually confirm the train integrity to the RBC, and the confirmation shall require the train to be stationary.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The system actor is not stated; the statement is phrased in terms of the driver's ability."
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The source text states two sentences under one ID; they are kept as a single requirement because the source does not list them separately.",
        "The system actor (ETCS on-board / DMI) is inferred from context."
      ]
    },
    {
      "id": "4.9.9.1",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
      "normalized_text": "The on-board equipment shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Unclear whether the two triggers (driver confirmation, entering the RBC area) are alternatives or apply in different situations."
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
        "The actor is not stated ('It shall be possible').",
        "'Co-operative way' is not defined."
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
        "The actor is not stated.",
        "'MA' is an abbreviation not defined in the excerpt; it is used together with 'Movement Authority' in 4.9.10.1."
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "MA is read as Movement Authority."
      ]
    },
    {
      "id": "4.9.10.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The new target location shall be checked for acceptance by the on board.",
      "normalized_text": "The on-board equipment shall check the new target location for acceptance.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Acceptance criteria for the target location are not specified."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.4",
      "id_from_source": true,
      "block": "B5",
      "original_text": "If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.",
      "normalized_text": "If the train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The conditions under which a train 'cannot stop' are not defined."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.1",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
      "normalized_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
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
      "normalized_text": "If the train is equipped with two operational radios, the system shall incur no performance penalty in train spacing and train speed as a result of a transition from one RBC to another.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Performance penalty' is not quantified; no measurable threshold is given for train spacing or train speed."
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.3",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
      "normalized_text": "If the train is equipped with only one operational radio, the system shall still allow the train to pass from one RBC to another, although a performance penalty may result.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Might result in a performance penalty' is non-binding and not quantified."
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional because the binding part states that the RBC transition must remain possible."
      ]
    },
    {
      "id": "5.2.1.1",
      "id_from_source": true,
      "block": "B7",
      "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
      "normalized_text": "If failures of the trainborne equipment compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Immediately' has no measurable time value.",
        "'Compromise the safety of train supervision' is not precisely defined."
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
        "The type of failure is not specified; it is presumably trainborne equipment failure, as in the preceding requirement.",
        "The actor is not stated."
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
        "'This restriction on performance' refers to a preceding requirement (5.2.1.2b) that is not included in the excerpt.",
        "'If possible' is vague and no condition is defined.",
        "The actor is not stated."
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "The actor is inferred to be the ETCS trainborne equipment."
      ]
    }
  ],
  "notes": [
    "Blocks B3, B5, B6 and B7 each contain several requirements with their own IDs; they were split by ID.",
    "Block B1 (source and excerpt information) and B2 (system description) are context and were not extracted as requirements.",
    "Trailing [M] priority markers in the source (mandatory) were not included in original_text.",
    "Requirement IDs 5.2.1.2b and others are missing from the excerpt because only selected requirements were included.",
    "The document contains no numeric quantities, so no constraints were extracted."
  ]
}
```