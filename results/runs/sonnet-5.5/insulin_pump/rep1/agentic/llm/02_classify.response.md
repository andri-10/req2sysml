{"classifications": [
{"id": "IP-01", "type": "functional", "subtype": null, "rationale": "Describes core insulin delivery behaviour per a programmable profile."},
{"id": "IP-02", "type": "functional", "subtype": null, "rationale": "Patient-requested bolus function; the range merely defines allowed input."},
{"id": "IP-03", "type": "functional", "subtype": null, "rationale": "Pump receives CGM readings; the 5-minute interval is a data-exchange behaviour, not the main point."},
{"id": "IP-04", "type": "functional", "subtype": null, "rationale": "Defines a behaviour: suspend basal delivery on a low glucose threshold."},
{"id": "IP-05", "type": "functional", "subtype": null, "rationale": "Specifies information the pump displays to the user."},
{"id": "IP-06", "type": "non-functional", "subtype": "safety", "rationale": "Occlusion detection with a limit on missed insulin (1 unit) is a safety constraint on the function."},
{"id": "IP-07", "type": "non-functional", "subtype": "safety", "rationale": "Limits harm from a single fault (max 0.5 units overdelivery)."},
{"id": "IP-08", "type": "non-functional", "subtype": "performance", "rationale": "Delivery accuracy of ±5 % is a quantified quality limit."},
{"id": "IP-09", "type": "functional", "subtype": null, "rationale": "Pump issues a warning about battery or reservoir depletion; the 4-hour lead time is secondary to the warning function."},
{"id": "IP-10", "type": "non-functional", "subtype": "security", "rationale": "Restricts command access to paired devices (access control/authentication)."},
{"id": "IP-11", "type": "non-functional", "subtype": "compliance", "rationale": "Mandates conformance to the IEC 62304 class C software lifecycle standard."}
]}