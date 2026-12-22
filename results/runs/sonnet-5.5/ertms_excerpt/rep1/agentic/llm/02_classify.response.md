{"classifications": [
{"id": "4.9.5.1", "type": "functional", "subtype": null, "rationale": "On-board sends externally detected train integrity information to trackside."},
{"id": "4.9.5.4", "type": "functional", "subtype": null, "rationale": "Driver can manually confirm train integrity to RBC; stationary condition is a precondition of the function."},
{"id": "4.9.9.1", "type": "functional", "subtype": null, "rationale": "On-board sends train data to trackside after driver confirmation or on entering RBC area."},
{"id": "4.9.10.1", "type": "functional", "subtype": null, "rationale": "Capability to co-operatively revoke an issued Movement Authority."},
{"id": "4.9.10.2", "type": "functional", "subtype": null, "rationale": "Revocation to a new RBC-proposed target location is a system behaviour."},
{"id": "4.9.10.3", "type": "functional", "subtype": null, "rationale": "On-board checks the proposed target location for acceptance."},
{"id": "4.9.10.4", "type": "functional", "subtype": null, "rationale": "On-board rejects the request and keeps the old target if it cannot stop in time."},
{"id": "4.9.12.1", "type": "functional", "subtype": null, "rationale": "Automatic RBC-to-RBC handover without driver intervention is a function."},
{"id": "4.9.12.2", "type": "non-functional", "subtype": "performance", "rationale": "Main point is no performance penalty (train spacing and speed) during RBC transition with two radios."},
{"id": "4.9.12.3", "type": "non-functional", "subtype": "performance", "rationale": "States that handover with one radio is still possible but may incur a performance penalty; the focus is performance degradation."},
{"id": "5.2.1.1", "type": "functional", "subtype": null, "rationale": "On safety-compromising failure, equipment commands brake and stops the train; this is a behaviour, though safety-related."},
{"id": "5.2.1.2a", "type": "functional", "subtype": null, "rationale": "System displays failure occurrence on the DMI."},
{"id": "5.2.1.2c", "type": "functional", "subtype": null, "rationale": "Performance restriction information is transmitted to the RBC where possible."}
]}