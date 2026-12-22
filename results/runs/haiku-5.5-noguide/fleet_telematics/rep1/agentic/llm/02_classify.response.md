{"classifications": [
{"id": "FT-01", "type": "functional", "subtype": null, "rationale": "Defines a reporting function (position sent to backend while ignition is on); the 60 s interval is a periodicity parameter of the function, not its main point."},
{"id": "FT-02", "type": "functional", "subtype": null, "rationale": "Defines a logging function (cargo temperature recorded every 2 minutes); the interval specifies the behaviour rather than a performance quality."},
{"id": "FT-03", "type": "functional", "subtype": null, "rationale": "Defines an alerting function triggered when cargo temperature leaves the shipment range."},
{"id": "FT-04", "type": "functional", "subtype": null, "rationale": "Defines a display function: dispatchers see all trucks on a live map."},
{"id": "FT-05", "type": "functional", "subtype": null, "rationale": "Defines a delivery function: drivers receive new transport orders on the in-cab tablet."},
{"id": "FT-06", "type": "functional", "subtype": null, "rationale": "Defines a data-import function: driving and rest times are downloaded from the digital tachograph."},
{"id": "FT-07", "type": "functional", "subtype": null, "rationale": "Defines a forwarding function: delivery confirmations are sent to the customer TMS."},
{"id": "FT-08", "type": "non-functional", "subtype": "reliability", "rationale": "Constrains the system's ability to keep operating and retain data during loss of network coverage (storage capacity and offline resilience), a reliability quality rather than a function."},
{"id": "FT-09", "type": "non-functional", "subtype": "privacy", "rationale": "Constrains visibility of driver location data outside working hours, a data-privacy quality attribute."},
{"id": "FT-10", "type": "functional", "subtype": null, "rationale": "Defines a provided interface (REST API) for third-party TMS integration; the requirement's main point is the existence of the API function. Interoperability is noted but the requirement states what the backend provides."}
]}