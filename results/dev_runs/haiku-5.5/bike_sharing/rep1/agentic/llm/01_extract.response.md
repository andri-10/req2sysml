```json
{
  "requirements": [
    {
      "id": "BS-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "Users shall be able to unlock a bike with the app or with a contactless card at the station terminal.",
      "normalized_text": "The system shall allow users to unlock a bike with the app or with a contactless card at the station terminal.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["contactless card type and accepted card standards are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BS-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall end a rental when the bike is locked into any docking point.",
      "normalized_text": "The system shall end a rental when the bike is locked into any docking point.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'docking point' and 'docking station' are used inconsistently across the document; the relationship between them is not defined"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BS-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "Docking stations shall charge the battery of each docked e-bike.",
      "normalized_text": "Docking stations shall charge the battery of each docked e-bike.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["charging rate, charge completion criteria and charging power are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BS-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The app shall show the number of available bikes and free docks at each station in real time.",
      "normalized_text": "The app shall show the number of available bikes and free docks at each station in real time.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'in real time' has no measurable latency or refresh value"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BS-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The system shall charge the user through the PSP at the end of each rental.",
      "normalized_text": "The system shall charge the user through the external payment service provider (PSP) at the end of each rental.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the amount to be charged and the charging basis (e.g., time or distance) are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BS-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "A bike shall be released within 3 seconds after a valid unlock request.",
      "normalized_text": "The system shall release a bike within 3 seconds after a valid unlock request.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "bike release time after valid unlock request",
          "operator": "<=",
          "value": "3",
          "unit": "s",
          "source_quote": "A bike shall be released within 3 seconds after a valid unlock request."
        }
      ],
      "acceptance_criteria": ["A bike is released within 3 seconds after a valid unlock request."],
      "ambiguity": ["'valid unlock request' is not defined"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BS-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "A fully charged e-bike shall provide at least 50 km of assisted range.",
      "normalized_text": "The system shall provide at least 50 km of assisted range for a fully charged e-bike.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "assisted range of fully charged e-bike",
          "operator": ">=",
          "value": "50",
          "unit": "km",
          "source_quote": "A fully charged e-bike shall provide at least 50 km of assisted range."
        }
      ],
      "acceptance_criteria": ["A fully charged e-bike provides at least 50 km of assisted range."],
      "ambiguity": ["'assisted range' test conditions are not defined (e.g., rider weight, terrain, assistance level, temperature)"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BS-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Payment card data shall never be stored by the operator's systems.",
      "normalized_text": "The operator's systems shall never store payment card data.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'never' is absolute and no verification method is stated", "it is not stated whether the external PSP is in scope of this restriction"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BS-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Stations and bikes shall be weatherproof to IP65.",
      "normalized_text": "Stations and bikes shall be weatherproof to IP65.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {
          "parameter": "ingress protection rating",
          "operator": "=",
          "value": "IP65",
          "unit": null,
          "source_quote": "Stations and bikes shall be weatherproof to IP65."
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'weatherproof' is not defined beyond the IP65 reference", "the IP65 rating is stated without a test method or reference to its standard version"],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 contains descriptive context (500 bikes, 50 stations, external PSP) with no 'shall' statement, so it was not extracted as a requirement. Its PSP statement is relevant to BS-05 and BS-08.",
    "Block B2 (Background) is context and was not extracted.",
    "Requirements BS-01 to BS-05 are functional; BS-06 to BS-09 are non-functional, under the sections as labelled in the source.",
    "No acceptance criteria beyond the stated values are given for BS-01 to BS-05 and BS-08 to BS-09.",
    "Terminology is inconsistent: 'docking point' (BS-02) and 'docking station' (BS-03, BS-04) are used for related concepts.",
    "No actors are missing: each requirement names the system, users, docking stations, or the app."
  ]
}
```