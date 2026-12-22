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
      "ambiguity": ["'occupied' is not defined (no occupancy threshold or criteria given)", "number and placement of presence sensors not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SC-F02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.",
      "normalized_text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "unoccupied duration before lights off", "operator": "=", "value": "10", "unit": "minutes", "source_quote": "unoccupied for 10 minutes"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["behaviour if the room becomes occupied again during the 10-minute countdown is not specified", "operator for the 10-minute threshold (exact vs. minimum) is not stated"],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": ["the mapping between daylight level and light intensity is not defined", "the daylight sensor and its measurement unit are not specified"],
      "confidence": 0.85,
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
      "ambiguity": ["the set point value, unit and allowed range are not specified in this requirement (unit appears only in SC-N02)"],
      "confidence": 0.9,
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
      "ambiguity": ["behaviour for unreadable, invalid or unrecognised ID cards is not specified", "reader technology and the data recorded per attendance event are not specified"],
      "confidence": 0.9,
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
      "ambiguity": ["the end of a lecture is not defined (no timetable or trigger source given)", "behaviour if the transfer fails is not specified"],
      "confidence": 0.9,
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
      "ambiguity": ["the available video inputs are not enumerated"],
      "confidence": 0.9,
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
        {"parameter": "CO2 concentration threshold", "operator": ">", "value": "1000", "unit": "ppm", "source_quote": "exceeds 1000 ppm"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the amount or rate of the ventilation increase is not specified", "behaviour once CO2 falls back below the threshold is not specified"],
      "confidence": 0.9,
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
      "ambiguity": ["display format and refresh rate are not specified"],
      "confidence": 0.9,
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
      "ambiguity": ["'remotely' does not specify the access channel or location", "the format of a schedule is not defined"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SC-N01",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The lights shall respond to an occupancy change within 2 seconds.",
      "normalized_text": "The system shall respond to an occupancy change by controlling the lights within 2 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "lighting response time", "operator": "<=", "value": "2", "unit": "seconds", "source_quote": "within 2 seconds"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the start and end points of the measured response time are not defined"],
      "confidence": 0.9,
      "inferred_notes": []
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
        {"parameter": "temperature deviation from set point", "operator": "±", "value": "1", "unit": "°C", "source_quote": "within ±1 °C of the set point during lectures"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'during lectures' is not defined (no timetable or start/end criteria)", "the measurement point and averaging period for the temperature are not specified"],
      "confidence": 0.9,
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
      "ambiguity": ["the encryption algorithm, key management and storage locations are not specified"],
      "confidence": 0.9,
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
      "ambiguity": ["the authentication mechanism is not specified", "'configuration settings' is not defined"],
      "confidence": 0.9,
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
      "ambiguity": ["'usable' is vague and has no measurable criterion", "no task success rate or time limit is defined"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "SC-N06",
      "id_from_source": true,
      "block": "B18",
      "original_text": "The system shall be available 99.5 % of the time during teaching hours.",
      "normalized_text": "The system shall be available at least 99.5 % of the time during teaching hours.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [
        {"parameter": "availability during teaching hours", "operator": ">=", "value": "99.5", "unit": "%", "source_quote": "available 99.5 % of the time during teaching hours"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'teaching hours' is not defined", "the measurement period for availability is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": ["'basic lighting control' is not defined", "'campus services' is not defined; the source identifies the campus identity management service as external", "no duration of the outage or recovery behaviour is specified"],
      "confidence": 0.85,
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
      "ambiguity": ["'easy to maintain' is vague and has no measurable criterion", "no maintenance tasks or effort limits are specified"],
      "confidence": 0.8,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 (provenance) and B2 (purpose and scope) contain no requirements and were excluded; B2 is used only as context.",
    "B1 states that the document is a synthetic example and not the original Smart Classroom requirements document.",
    "B2 mentions up to 60 students, but no requirement in the document references this capacity.",
    "B2 places the campus identity management service and the building management system outside the SCS; SC-F06 and SC-N07 depend on external services.",
    "The document gives no explicit acceptance criteria, so every acceptance_criteria array is empty.",
    "No 'TBD' markers appear in the document.",
    "SC-F10 and SC-N04 both refer to the facility manager as actor, and SC-N04 restricts configuration changes to authenticated facility managers.",
    "SC-N08 is the only requirement using 'should' rather than 'shall'; it is recorded as a non-functional requirement as written.",
    "Several requirements rely on undefined terms (occupied, lectures, teaching hours, basic lighting control, campus services), which are flagged in their ambiguity fields."
  ]
}
```