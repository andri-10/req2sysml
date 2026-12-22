```json
{
  "requirements": [
    {
      "id": "4.9.5.1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS",
      "normalized_text": "The ETCS on-board equipment shall be capable of sending train integrity information, detected by a system outside ETCS, to the trackside.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The external system that detects train integrity is not identified.",
        "'train integrity information' is not defined (content, format, or data elements)."
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Actor 'ETCS on-board' is taken from the source wording; 'trackside' is interpreted as the trackside equipment described in B2."
      ]
    },
    {
      "id": "4.9.5.4",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
      "normalized_text": "The driver shall be able to manually confirm train integrity to the RBC, and this confirmation shall only be possible while the train is stationary.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "The confirmation requires the train to be stationary."
      ],
      "ambiguity": [
        "'stationary' is not quantified (no speed threshold such as 0 km/h or a tolerance is given).",
        "The mechanism of the manual confirmation (input method, interface element) is not specified."
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The second sentence is kept with the first because it states a condition of the same confirmation capability."
      ]
    },
    {
      "id": "4.9.9.1",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
      "normalized_text": "The ETCS on-board equipment shall be capable of sending train data to the trackside after the driver confirms it, or when the train enters the RBC area.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "Train data is sent after confirmation by the driver, or when entering the RBC area."
      ],
      "ambiguity": [
        "'train data' is not defined (content and data elements are not specified).",
        "It is unclear whether both triggers apply in all cases or whether the driver confirmation is required before sending on RBC entry.",
        "'RBC area' is not defined in the excerpt."
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "The actor is written as 'The on board' in the source and is normalised to 'ETCS on-board equipment' for consistency with 4.9.5.1."
      ]
    },
    {
      "id": "4.9.10.1",
      "id_from_source": true,
      "block": "B5",
      "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
      "normalized_text": "The system shall support revoking a Movement Authority already issued to a train, performed co-operatively between the RBC and the train.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'in a co-operative way' is vague and is not described further in the excerpt.",
        "No actor is named (the requirement is a capability statement, 'It shall be possible')."
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "The system is taken to be the RBC/ETCS combination implied by the wording 'between RBC and train'."
      ]
    },
    {
      "id": "4.9.10.2",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
      "normalized_text": "The co-operative revocation of a Movement Authority shall be possible to a new target location proposed by the RBC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'MA' is an abbreviation used without definition in the excerpt (presumably Movement Authority).",
        "The format or identification of a 'new target location' is not defined."
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "4.9.10.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The new target location shall be checked for acceptance by the on board.",
      "normalized_text": "The ETCS on-board equipment shall check the proposed new target location for acceptance.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The acceptance criteria used by the on-board check are not defined.",
        "The outcome of a failed check is not stated in this requirement (it is addressed in 4.9.10.4)."
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "'on board' is normalised to 'ETCS on-board equipment' for consistency with other requirements in this excerpt."
      ]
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
      "acceptance_criteria": [
        "The train rejects the request and keeps the old target location if it cannot stop at the proposed new target location."
      ],
      "ambiguity": [
        "The criteria by which the train determines it 'cannot stop' at the location are not defined.",
        "'the old target location' is not further defined."
      ],
      "confidence": 0.9,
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
      "acceptance_criteria": [
        "The transition from one RBC area to another occurs without driver intervention."
      ],
      "ambiguity": [
        "'RBC area' boundaries and the handover trigger are not defined in the excerpt."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "4.9.12.2",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
      "normalized_text": "If the train is equipped with two operational radios, a transition from one RBC to another shall result in no performance penalty to train spacing or train speed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "No performance penalty results from an RBC-to-RBC transition when the train has two operational radios.",
        "The performance measures covered are train spacing and train speed."
      ],
      "ambiguity": [
        "'performance penalty' is not quantified (no maximum allowed deviation in spacing or speed is given).",
        "No actor is named; the requirement describes a condition on the train and a non-penalty outcome.",
        "'operational' is not defined."
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Whether the 'no performance penalty' obligation is placed on the on-board equipment, the RBC or the overall system is not stated."
      ]
    },
    {
      "id": "4.9.12.3",
      "id_from_source": true,
      "block": "B6",
      "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
      "normalized_text": "If the train is equipped with only one operational radio, the train shall still be able to pass from one RBC to another, although this may result in a performance penalty.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "Passing from one RBC to another remains possible when the train has only one operational radio."
      ],
      "ambiguity": [
        "'might result in a performance penalty' is non-deterministic and the penalty is not quantified.",
        "No actor is named (it states 'shall still be possible')."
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
      "acceptance_criteria": [
        "The ETCS trainborne equipment commands the brake and brings the train to a stop when a failure compromises the safety of train supervision."
      ],
      "ambiguity": [
        "'compromise the safety of train supervision' is vague and has no defined criteria for determining when a failure qualifies.",
        "'immediately' has no measurable time limit.",
        "'failures' is not classified or defined."
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "This requirement is safety-relevant (it governs emergency braking on failure). It is classified as functional because it specifies a system behaviour, but it may also be relevant to a safety classification."
      ]
    },
    {
      "id": "5.2.1.2a",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The occurrence of a failure shall be displayed on the DMI.",
      "normalized_text": "The occurrence of a failure shall be displayed on the Driver Machine Interface (DMI).",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "The occurrence of a failure is displayed on the DMI."
      ],
      "ambiguity": [
        "The set of failures to be displayed is not defined (it is not restricted to the failures in 5.2.1.1).",
        "No timing or presentation format for the display is specified.",
        "No actor is named."
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The DMI is defined in B2 as the on-board Driver Machine Interface."
      ]
    },
    {
      "id": "5.2.1.2c",
      "id_from_source": true,
      "block": "B7",
      "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
      "normalized_text": "In an ETCS configuration with RBC, the ETCS trainborne equipment shall, where possible, transmit the performance restriction to the RBC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'this restriction on performance' refers to a restriction that is not defined in this excerpt.",
        "'if possible' is conditional and vague; the conditions under which transmission is not possible are not defined.",
        "The actor is not explicitly named."
      ],
      "confidence": 0.7,
      "inferred_notes": [
        "The referenced restriction most likely belongs to requirement 5.2.1.2b, which is absent from this excerpt, so the requirement cannot be fully understood on its own.",
        "The actor is inferred to be the ETCS trainborne equipment from the context of requirement 5.2.1.1."
      ]
    }
  ],
  "notes": [
    "Block B1 is excerpt metadata and block B2 is context describing ETCS architecture. Neither was extracted as a requirement.",
    "The trailing priority marker '[M]' (mandatory) was removed from original_text for each requirement. All selected requirements are marked mandatory in the source.",
    "Requirement IDs use the section numbers from the source (for example 4.9.5.1). Requirements 4.9.5.1 and 4.9.5.4 are listed separately because the source numbers them separately, even though they share block B3.",
    "Gaps in the source numbering exist: 4.9.5.2 and 4.9.5.3 are not in the excerpt, 5.2.1.2b is missing (5.2.1.2c refers to a 'restriction on performance' that may be defined there), and 4.9.9.x and 4.9.10.x have no additional clauses. Missing clauses were not invented.",
    "Several requirements have no explicitly named actor (4.9.10.1, 4.9.12.2, 4.9.12.3, 5.2.1.2a). The actor was inferred only in normalized_text and is flagged in ambiguity.",
    "No quantitative constraints (values with units) are stated anywhere in the excerpt, so every constraints array is empty. Vague terms such as 'performance penalty', 'stationary', 'immediately' and 'if possible' are flagged instead.",
    "The source uses 'on board' and 'ETCS on-board' inconsistently. Normalised text uses 'ETCS on-board equipment' throughout.",
    "The source is ERA/ERTMS/003204 FRS v5.00 (2007-06-21), as included in the PURE dataset (Zenodo record 1414117, CC BY 4.0), per block B1."
  ]
}
```