```json
{
  "requirements": [
    {
      "id": "SC-F01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The system shall detect whether the classroom is occupied using presence sensors.",
      "normalized_text": "The system shall detect whether the classroom is occupied using presence sensors.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.97,
      "inferred_notes": []
    },
    {
      "id": "SC-F02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.",
      "normalized_text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when the classroom has been unoccupied for 10 minutes.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "unoccupied time before lights off", "operator": "=", "value": "10", "unit": "minutes", "source_quote": "unoccupied for 10 minutes"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["Operator '=' chosen for the 10-minute delay; the source does not state whether it is a minimum or exact value."]
    },
    {
      "id": "SC-F03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall adjust the light intensity according to the measured daylight level.",
      "normalized_text": "The system shall adjust the light intensity according to the measured daylight level.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The mapping between daylight level and light intensity is not specified", "No daylight sensor or measurement unit stated"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "SC-F04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The system shall regulate the room temperature to the set point configured by the facility manager.",
      "normalized_text": "The system shall regulate the room temperature to the set point configured by the facility manager.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.96,
      "inferred_notes": []
    },
    {
      "id": "SC-F05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The system shall record student attendance by reading student ID cards at the classroom entrance.",
      "normalized_text": "The system shall record student attendance by reading student ID cards at the classroom entrance.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.97,
      "inferred_notes": []
    },
    {
      "id": "SC-F06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The system shall send attendance records to the campus identity management service at the end of each lecture.",
      "normalized_text": "The system shall send attendance records to the campus identity management service at the end of each lecture.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["How the end of a lecture is determined is not specified"],
      "confidence": 0.94,
      "inferred_notes": []
    },
    {
      "id": "SC-F07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The lecturer shall be able to start the projector and select the video input from the lectern control panel.",
      "normalized_text": "The system shall allow the lecturer to start the projector and select the video input from the lectern control panel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "SC-F08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm.",
      "normalized_text": "The system shall measure the CO2 concentration and increase ventilation when the CO2 concentration exceeds 1000 ppm.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "CO2 concentration threshold for increasing ventilation", "operator": ">", "value": "1000", "unit": "ppm", "source_quote": "exceeds 1000 ppm"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Amount of ventilation increase is not specified"],
      "confidence": 0.96,
      "inferred_notes": []
    },
    {
      "id": "SC-F09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.",
      "normalized_text": "The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.97,
      "inferred_notes": []
    },
    {
      "id": "SC-F10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The system shall allow the facility manager to configure schedules and set points remotely.",
      "normalized_text": "The system shall allow the facility manager to configure schedules and set points remotely.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'Remotely' is not defined (access channel/network not specified)"],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "SC-N01",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The lights shall respond to an occupancy change within 2 seconds.",
      "normalized_text": "The system shall switch the lights in response to an occupancy change within 2 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "lighting response time to occupancy change", "operator": "<=", "value": "2", "unit": "seconds", "source_quote": "within 2 seconds"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.96,
      "inferred_notes": ["Relationship to the 10-minute off-delay in SC-F02 is not stated; 'occupancy change' may refer to the occupancy state detection rather than the light switching."]
    },
    {
      "id": "SC-N02",
      "id_from_source": true,
      "block": "B14",
      "original_text": "The room temperature shall be kept within ±1 °C of the set point during lectures.",
      "normalized_text": "The system shall keep the room temperature within ±1 °C of the set point during lectures.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "temperature deviation from set point", "operator": "<=", "value": "±1", "unit": "°C", "source_quote": "within ±1 °C of the set point"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "SC-N03",
      "id_from_source": true,
      "block": "B15",
      "original_text": "Attendance data shall be encrypted in transit and at rest.",
      "normalized_text": "The system shall encrypt attendance data in transit and at rest.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Encryption algorithm and strength not specified"],
      "confidence": 0.96,
      "inferred_notes": []
    },
    {
      "id": "SC-N04",
      "id_from_source": true,
      "block": "B16",
      "original_text": "Only authenticated facility managers shall be able to change configuration settings.",
      "normalized_text": "The system shall allow only authenticated facility managers to change configuration settings.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Authentication mechanism not specified"],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "SC-N05",
      "id_from_source": true,
      "block": "B17",
      "original_text": "The lectern control panel shall be usable by a first-time lecturer without training.",
      "normalized_text": "The lectern control panel shall be usable by a first-time lecturer without training.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'Usable' has no measurable criterion (e.g. task completion time or success rate)"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "SC-N06",
      "id_from_source": true,
      "block": "B18",
      "original_text": "The system shall be available 99.5 % of the time during teaching hours.",
      "normalized_text": "The system shall be available 99.5 % of the time during teaching hours.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [
        {"parameter": "availability during teaching hours", "operator": ">=", "value": "99.5", "unit": "%", "source_quote": "available 99.5 % of the time"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'Teaching hours' not defined", "Measurement period for availability not specified"],
      "confidence": 0.95,
      "inferred_notes": ["Operator '>=' inferred from the availability phrasing."]
    },
    {
      "id": "SC-N07",
      "id_from_source": true,
      "block": "B19",
      "original_text": "The system shall continue basic lighting control if the network connection to the campus services is lost.",
      "normalized_text": "The system shall continue basic lighting control if the network connection to the campus services is lost.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'Basic lighting control' is not defined"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "SC-N08",
      "id_from_source": true,
      "block": "B20",
      "original_text": "The system should be easy to maintain.",
      "normalized_text": "The system should be easy to maintain.",
      "type": "non-functional",
      "subtype": "maintainability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'Easy to maintain' is vague and has no measurable criterion", "Uses 'should' rather than 'shall', indicating a weaker obligation"],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "B1 (provenance), B2 (purpose and scope) contain no requirements and were excluded.",
    "The document has 10 functional (SC-F01 to SC-F10) and 8 non-functional (SC-N01 to SC-N08) requirements, all with source IDs.",
    "SC-F02 combines switching on and off in one sentence; it was kept as one requirement because the source lists it as a single ID.",
    "The scope states a capacity of up to 60 students and external systems (campus identity management, building management), but these are context rather than requirements."
  ]
}
```