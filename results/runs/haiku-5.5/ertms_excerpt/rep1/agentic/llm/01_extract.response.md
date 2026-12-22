```json
{
  "requirements": [
    {
      "id": "4.9.5.1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS",
      "normalized_text": "The ETCS on-board shall be capable of sending train integrity information, detected by a system outside ETCS, to the trackside.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'train integrity information' is not defined in the excerpt",
        "'a system outside ETCS' is not identified",
        "no timing, frequency or triggering condition for sending is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.5.4",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
      "normalized_text": "The driver shall be able to manually confirm the train integrity to the RBC, and this confirmation shall only be possible while the train is stationary.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "The confirmation requires the train to be stationary."
      ],
      "ambiguity": [
        "'stationary' has no measurable threshold (speed value not given)",
        "the means of manual confirmation (user interface element) is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The second sentence is treated as part of the same requirement because it states a condition on the same behaviour."
      ]
    },
    {
      "id": "4.9.9.1",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
      "normalized_text": "The ETCS on-board shall be capable of sending train data to the trackside after driver confirmation or when entering an RBC area.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'train data' is not defined and its content is unspecified",
        "'the on board' is an abbreviated actor name; 'ETCS on-board' is assumed"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.1",
      "id_from_source": true,
      "block": "B5",
      "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
      "normalized_text": "The system shall support revoking an already issued Movement Authority for a train, in a co-operative way between the RBC and the train.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'in a co-operative way' is not defined",
        "the actor performing the revocation is not explicitly stated; 'It shall be possible' does not name the system"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.2",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
      "normalized_text": "The co-operative revocation of the Movement Authority shall be possible to a new target location proposed by the RBC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'new target location' is not defined (no criteria for selecting or validating it)",
        "'MA' abbreviation is used; expansion 'Movement Authority' is inferred from 4.9.10.1"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The new target location shall be checked for acceptance by the on board.",
      "normalized_text": "The ETCS on-board shall check the proposed new target location for acceptance.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "acceptance criteria for the new target location are not stated",
        "'the on board' is an abbreviated actor name; 'ETCS on-board' is assumed"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.4",
      "id_from_source": true,
      "block": "B5",
      "original_text": "If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.",
      "normalized_text": "If the train cannot stop at the proposed new target location, the train shall reject the revocation request and keep the old target location.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'cannot stop at' is not defined (no criteria for determining stoppability)",
        "the actor 'it' is assumed to be the train (on-board equipment)"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.1",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
      "normalized_text": "The train shall be able to automatically transition from one RBC area to another without driver intervention.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no conditions or timing for the RBC handover are stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.2",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
      "normalized_text": "If the train is equipped with two operational radios, a transition from one RBC to another shall incur no performance penalty in train spacing or train speed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "There shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed), when the train is equipped with two operational radios."
      ],
      "ambiguity": [
        "'operational' radio is not defined",
        "'performance penalty' is only partially defined via the parenthetical '(train spacing and train speed)'; no quantitative limits are given"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.3",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
      "normalized_text": "If the train is equipped with only one operational radio, a transition from one RBC to another shall still be possible, although it may result in a performance penalty.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'might result in a performance penalty' is non-deterministic and does not state which penalty applies or how large it is",
        "'operational' radio is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "5.2.1.1",
      "id_from_source": true,
      "block": "B7",
      "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
      "normalized_text": "If trainborne equipment failures compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'compromise the safety of train supervision' is vague; no criteria for classifying a failure as compromising safety",
        "'immediately' has no measurable time value",
        "'failures' of trainborne equipment are not classified or enumerated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "This requirement is safety-related (it prescribes an emergency reaction to failures), but it prescribes a system reaction, so it is classified as functional. Reclassify as non-functional/safety if the project's convention differs."
      ]
    },
    {
      "id": "5.2.1.2a",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The occurrence of a failure shall be displayed on the DMI.",
      "normalized_text": "The ETCS trainborne equipment shall display the occurrence of a failure on the DMI.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'a failure' is not defined and is not linked to the failure classes in 5.2.1.1",
        "the responsible actor is not explicitly stated",
        "no timing for the display is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The responsible actor is assumed to be the ETCS trainborne equipment, and the display target is the DMI as described in the document's context section."
      ]
    },
    {
      "id": "5.2.1.2c",
      "id_from_source": true,
      "block": "B7",
      "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
      "normalized_text": "In ETCS with RBC, the restriction on performance shall, if possible, be transmitted to the RBC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'this restriction on performance' refers to a restriction that is not defined in this excerpt",
        "'if possible' is an undefined condition with no criteria",
        "the actor transmitting the restriction is not explicitly stated"
      ],
      "confidence": 0.7,
      "inferred_notes": [
        "The requirement depends on the restriction defined in requirement 5.2.1.2b, which is not included in this excerpt."
      ]
    }
  ],
  "notes": [
    "The excerpt contains no numeric quantities, so no constraints were extracted for any requirement.",
    "Context and definition blocks (B1, B2) were excluded as non-requirements; B2 was used only to identify the DMI and RBC.",
    "Block B3 contains two requirements (4.9.5.1 and 4.9.5.4) and block B5 contains four (4.9.10.1 to 4.9.10.4). B6 and B7 also contain multiple requirements, each listed separately with its own ID, so each was extracted separately.",
    "All requirements carry the source priority marker [M] (mandatory). The marker was excluded from original_text because it is not part of the requirement sentence.",
    "Requirement 5.2.1.2b is referenced by 5.2.1.2c but is absent from the excerpt, so the ID sequence 5.2.1.2a, 5.2.1.2c has a gap.",
    "Several terms are undefined in the excerpt, including 'train integrity information', 'train data', 'co-operative way', 'new target location', 'operational radio', and 'failure'. Ambiguity flags were recorded for each affected requirement.",
    "The source uses the abbreviations 'MA' (Movement Authority), 'RBC' (Radio Block Centre), and 'DMI' (Driver Machine Interface), and the abbreviation 'on board' for the ETCS on-board equipment."
  ]
}
```