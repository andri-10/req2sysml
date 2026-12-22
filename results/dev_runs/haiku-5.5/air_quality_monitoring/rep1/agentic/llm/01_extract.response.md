```json
{
  "requirements": [
    {
      "id": "AQ-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "Each station shall measure NO2 and O3 concentrations.",
      "normalized_text": "The station shall measure NO2 and O3 concentrations.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No measurement range, units, or accuracy stated for NO2 and O3 concentrations"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AQ-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "Each station shall measure PM2.5 and PM10 concentrations.",
      "normalized_text": "The station shall measure PM2.5 and PM10 concentrations.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No measurement range, units, or accuracy stated for PM2.5 and PM10 concentrations"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AQ-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "Stations shall transmit 10-minute averages to the data platform.",
      "normalized_text": "The station shall transmit 10-minute averages to the data platform.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "averaging interval",
          "operator": "=",
          "value": "10",
          "unit": "min",
          "source_quote": "10-minute averages"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No transmission frequency, latency, or retry behaviour stated"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AQ-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The data platform shall flag measurements that fail plausibility checks.",
      "normalized_text": "The data platform shall flag measurements that fail plausibility checks.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'plausibility checks' is not defined; the checks and their limits are unspecified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AQ-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "Validated hourly values shall be published on the open-data portal.",
      "normalized_text": "The data platform shall publish validated hourly values on the open-data portal.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'validated' is not defined and the validation process or actor is not stated",
        "No publication latency or timing stated"
      ],
      "confidence": 0.85,
      "inferred_notes": ["Actor for the publishing step is inferred as the data platform; the source does not name it."]
    },
    {
      "id": "AQ-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³.",
      "normalized_text": "The platform shall alert the operator when the PM10 daily mean exceeds 50 µg/m³.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "PM10 daily mean",
          "operator": ">",
          "value": "50",
          "unit": "µg/m³",
          "source_quote": "PM10 daily mean exceeds 50 µg/m³"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Alert channel, timing, and recipient details are not specified beyond 'the operator'",
        "'operator' is not defined as an actor"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AQ-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Stations shall operate autonomously on solar power for at least 5 days without sunshine.",
      "normalized_text": "The station shall operate autonomously on solar power for at least 5 days without sunshine.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [
        {
          "parameter": "autonomous operation without sunshine",
          "operator": ">=",
          "value": "5",
          "unit": "days",
          "source_quote": "operate autonomously on solar power for at least 5 days without sunshine"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'operate autonomously' does not state which functions must continue during the period",
        "Battery or storage capacity and charge-state requirements are not stated"
      ],
      "confidence": 0.8,
      "inferred_notes": ["Classified as availability because the requirement concerns continued operation without external power input."]
    },
    {
      "id": "AQ-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.",
      "normalized_text": "The station shall keep measurement uncertainty for NO2 at the hourly limit value at or below 25 %.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "measurement uncertainty for NO2 at the hourly limit value",
          "operator": "<=",
          "value": "25",
          "unit": "%",
          "source_quote": "Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value."
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'hourly limit value' is not defined in the document",
        "The basis of the uncertainty figure (for example expanded or standard uncertainty, coverage factor) is not stated",
        "Actor responsible for meeting the requirement is not named"
      ],
      "confidence": 0.85,
      "inferred_notes": ["Classified as performance because it constrains measurement accuracy."]
    },
    {
      "id": "AQ-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Stations shall buffer at least 7 days of data locally when the mobile network is unavailable.",
      "normalized_text": "The station shall buffer at least 7 days of data locally when the mobile network is unavailable.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "local data buffer duration",
          "operator": ">=",
          "value": "7",
          "unit": "days",
          "source_quote": "buffer at least 7 days of data locally"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'data' is not defined and the data volume or sampling content of the buffer is not stated",
        "'mobile network is unavailable' is not defined",
        "Buffer storage capacity and overflow behaviour are not stated"
      ],
      "confidence": 0.8,
      "inferred_notes": ["Classified as reliability because it concerns preserving data during communication loss."]
    },
    {
      "id": "AQ-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Data exports shall follow the INSPIRE data specification for environmental monitoring facilities.",
      "normalized_text": "The system shall ensure that data exports follow the INSPIRE data specification for environmental monitoring facilities.",
      "type": "non-functional",
      "subtype": "interoperability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The version of the INSPIRE data specification is not stated",
        "The export formats and the actor responsible for exports are not specified"
      ],
      "confidence": 0.8,
      "inferred_notes": ["Classified as interoperability because it governs the structure of exported data for exchange."]
    }
  ],
  "notes": [
    "Block B1 (system context) and B2 (background, plan of 40 stations in the first phase) contain no requirements and were excluded.",
    "B1 states that the national environment agency receives official reports, but no requirement in the document covers those reports. This is a possible coverage gap.",
    "No requirement names a recipient for the AQ-06 alert, and 'operator' is not defined.",
    "The document uses 'Each station' in AQ-01 and AQ-02 and 'Stations' in AQ-03, AQ-07, and AQ-09. The actor is consistent in meaning but the wording varies.",
    "Requirements AQ-01 to AQ-06 are functional and AQ-07 to AQ-10 are non-functional. No requirement contains the word 'TBD'.",
    "No requirement specifies acceptance criteria, so the acceptance_criteria fields are empty throughout."
  ]
}
```