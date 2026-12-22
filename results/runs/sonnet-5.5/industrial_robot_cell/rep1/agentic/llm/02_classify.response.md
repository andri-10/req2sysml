{"classifications": [
{"id": "RC-F1", "type": "functional", "subtype": null, "rationale": "Describes the pick-and-insert behaviour of the robot."},
{"id": "RC-F2", "type": "functional", "subtype": null, "rationale": "Vision system function: determine board position and orientation."},
{"id": "RC-F3", "type": "functional", "subtype": null, "rationale": "Cell function: detect and reject boards with missing components."},
{"id": "RC-F4", "type": "functional", "subtype": null, "rationale": "Cell function: transport finished boards to the outfeed conveyor."},
{"id": "RC-F5", "type": "functional", "subtype": null, "rationale": "Operator-facing function: select product variant on the panel."},
{"id": "RC-F6", "type": "functional", "subtype": null, "rationale": "Reporting function: send good/rejected counts to the MES."},
{"id": "RC-N1", "type": "non-functional", "subtype": "safety", "rationale": "Speed limit in the collaborative zone protects people; a safety constraint."},
{"id": "RC-N2", "type": "non-functional", "subtype": "safety", "rationale": "Emergency stop with a 500 ms limit; the stopping time is the main point and it is safety-driven."},
{"id": "RC-N3", "type": "non-functional", "subtype": "safety", "rationale": "Contact force limits per ISO/TS 15066 for human safety; also tied to compliance with the standard."},
{"id": "RC-N4", "type": "non-functional", "subtype": "performance", "rationale": "Cycle time limit of 45 s per board is a time-behaviour constraint."},
{"id": "RC-N5", "type": "non-functional", "subtype": "performance", "rationale": "Placement accuracy of ±0.1 mm is a quantitative precision constraint."}
]}