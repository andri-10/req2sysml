{"classifications": [
{"id": "R-001", "type": "functional", "subtype": null, "rationale": "Describes a sensing function: measuring soil moisture per zone."},
{"id": "R-002", "type": "functional", "subtype": null, "rationale": "Describes control behaviour: open valve when moisture is below threshold."},
{"id": "R-003", "type": "functional", "subtype": null, "rationale": "Describes decision logic: skip irrigation based on rain forecast. The 5 mm figure is a rule parameter, not a quality limit."},
{"id": "R-004", "type": "functional", "subtype": null, "rationale": "Specifies pump interlock behaviour tied to valve state. It could be read as a safety constraint, but it defines a concrete system function."},
{"id": "R-005", "type": "functional", "subtype": null, "rationale": "Describes a data recording function for water volume per zone and day."},
{"id": "R-006", "type": "functional", "subtype": null, "rationale": "Describes a user-facing capability: viewing moisture and consumption on a web dashboard."},
{"id": "R-007", "type": "functional", "subtype": null, "rationale": "Describes detection and response behaviour: stop the pump and raise an alarm on a suspected burst pipe."},
{"id": "R-008", "type": "non-functional", "subtype": "other", "rationale": "Battery life of two years is an operational quality or constraint on the sensor nodes. It fits no ISO 25010 subtype cleanly, though it is closest to environmental or physical."},
{"id": "R-009", "type": "non-functional", "subtype": "usability", "rationale": "Ease of use for farmers with little computer experience is a usability quality."}
]}