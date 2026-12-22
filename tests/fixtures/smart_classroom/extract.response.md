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
      "ambiguity": [
        "term 'occupied' is not defined (no detection threshold or occupancy condition stated)",
        "number, type and coverage of presence sensors not specified"
      ],
      "confidence": 0.95,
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
        {
          "parameter": "unoccupied duration before lights are switched off",
          "operator": "=",
          "value": "10",
          "unit": "minutes",
          "source_quote": "switch them off when it has been unoccupied for 10 minutes"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "source does not state whether 10 minutes is an exact delay or a minimum threshold"
      ],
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
      "ambiguity": [
        "relationship between daylight level and light intensity is not defined",
        "source of the measured daylight level (sensor) is not specified"
      ],
      "confidence": 0.9,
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
      "ambiguity": [
        "no set point value or range is stated in the source",
        "control tolerance is not stated in this requirement (see SC-N02)"
      ],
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
      "ambiguity": [
        "card reader type and read success rate are not specified",
        "handling of unreadable or unrecognised cards is not stated"
      ],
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
      "ambiguity": [
        "behaviour on failed transmission is not stated",
        "data format and interface to the external campus identity management service are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SC-F07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The lecturer shall be able to start the projector and select the video input from the lectern control panel.",
      "normalized_text": "The lecturer shall be able to start the projector and select the video input from the lectern control panel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the requirement is stated for the lecturer as actor rather than for the system"
      ],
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
        {
          "parameter": "CO2 concentration threshold for increasing ventilation",
          "operator": ">",
          "value": "1000",
          "unit": "ppm",
          "source_quote": "when it exceeds 1000 ppm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "amount or rate of the ventilation increase is not specified",
        "measurement accuracy and sampling interval for CO2 are not stated"
      ],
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
      "ambiguity": [
        "'current' has no defined update frequency or maximum data age"
      ],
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
      "ambiguity": [
        "'remotely' is not defined (access channel and location of the facility manager are not specified)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SC-N01",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The lights shall respond to an occupancy change within 2 seconds.",
      "normalized_text": "The lights shall respond to an occupancy change within 2 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "response time to an occupancy change",
          "operator": "<=",
          "value": "2",
          "unit": "seconds",
          "source_quote": "within 2 seconds"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'respond' is not defined (start of switching or completion of switching is not stated)"
      ],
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
        {
          "parameter": "room temperature deviation from set point",
          "operator": "±",
          "value": "1",
          "unit": "°C",
          "source_quote": "within ±1 °C of the set point during lectures"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "start and end of 'lectures' as a time window are not defined",
        "the set point value is not stated in the source"
      ],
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
      "ambiguity": [
        "encryption algorithm and key management are not specified"
      ],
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
      "ambiguity": [
        "authentication method is not specified",
        "'configuration settings' is not defined"
      ],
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
      "ambiguity": [
        "'usable' is not measurable (no task, time or success-rate criterion stated)"
      ],
      "confidence": 0.85,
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
        {
          "parameter": "availability during teaching hours",
          "operator": ">=",
          "value": "99.5",
          "unit": "%",
          "source_quote": "available 99.5 % of the time during teaching hours"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'teaching hours' is not defined",
        "measurement period and method for availability are not stated"
      ],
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
      "ambiguity": [
        "'basic lighting control' is not defined",
        "'campus services' is not defined and may or may not refer to the campus identity management service"
      ],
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
      "ambiguity": [
        "vague term 'easy' has no measurable value",
        "'should' expresses a weaker obligation than 'shall'"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 states the document is a synthetic example (Req2SysML project, 2026), not the original Smart Classroom requirements document.",
    "Block B2 (purpose and scope) is context and was not extracted. It names the campus identity management service and the building management system as external to the SCS.",
    "The document contains 18 requirements: SC-F01 to SC-F10 (functional) and SC-N01 to SC-N08 (non-functional).",
    "No requirement contains an explicit acceptance criterion, so all acceptance_criteria arrays are empty.",
    "No 'TBD' markers were found.",
    "SC-F02 contains two behaviours (switch on, switch off after a delay) under one 'shall' and was kept as a single requirement.",
    "Units are copied as written in the source ('minutes', 'seconds', '%', '°C', 'ppm'), not normalised.",
    "SC-F04 (set point regulation) and SC-N02 (±1 °C tolerance) are related, but the set point value is not given anywhere in the document.",
    "SC-N08 uses 'should' rather than 'shall', so its obligation strength differs from the other requirements.",
    "SC-N07 refers to 'campus services' while B2 names the campus identity management service as external; the scope of 'campus services' is unclear."
  ]
}
```