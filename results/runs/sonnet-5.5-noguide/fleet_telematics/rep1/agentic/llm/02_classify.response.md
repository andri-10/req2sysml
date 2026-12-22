{"classifications": [
{"id": "FT-01", "type": "functional", "subtype": null, "rationale": "Trucks report position to the backend; the 60 s interval is a parameter of the function, not its main point."},
{"id": "FT-02", "type": "functional", "subtype": null, "rationale": "System logs cargo temperature; the 2 minute interval is a parameter of the logging function."},
{"id": "FT-03", "type": "functional", "subtype": null, "rationale": "System alerts the dispatcher on out-of-range cargo temperature, which is a behaviour."},
{"id": "FT-04", "type": "functional", "subtype": null, "rationale": "Displaying all trucks on a live map is a user-facing function."},
{"id": "FT-05", "type": "functional", "subtype": null, "rationale": "Delivering new transport orders to the in-cab tablet is a system function."},
{"id": "FT-06", "type": "functional", "subtype": null, "rationale": "Downloading driving and rest times from the tachograph is a data-acquisition function."},
{"id": "FT-07", "type": "functional", "subtype": null, "rationale": "Forwarding delivery confirmations to the customer TMS is a function, even though it involves an external system."},
{"id": "FT-08", "type": "non-functional", "subtype": "reliability", "rationale": "Storing up to 30 days of data offline is a capacity/resilience constraint on operation without network coverage."},
{"id": "FT-09", "type": "non-functional", "subtype": "privacy", "rationale": "Restricts dispatcher visibility of driver location data outside working hours to protect personal data."},
{"id": "FT-10", "type": "non-functional", "subtype": "interoperability", "rationale": "Requires a REST API so the backend can integrate with third-party TMS products."}
]}