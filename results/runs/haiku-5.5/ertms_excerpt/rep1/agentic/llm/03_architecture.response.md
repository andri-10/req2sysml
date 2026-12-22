```json
{
  "system_name": "EtcsOnboard",
  "description": "EtcsOnboard is the ETCS trainborne equipment that supervises train movement in cooperation with Radio Block Centres (RBCs). It reports train integrity and train data to the trackside, co-operatively revokes Movement Authorities with proposed new target locations, transitions automatically between RBC areas (with or without dual radios), and handles trainborne equipment failures by commanding the brake, displaying the failure to the driver, and reporting performance restrictions to the RBC. Train integrity detection, driver input, the RBC, and the brake system are outside the system boundary.",
  "boundary": [
    "Inside: TrainIntegrityManager, TrainDataReporter, MovementAuthorityManager, RbcTransitionManager, RadioManager, FailureSupervisor, DriverInterface",
    "Outside: ExternalTrainIntegritySystem (detects train integrity), Driver (provides confirmation and commands), Rbc (trackside Radio Block Centre), BrakeSystem (executes braking)"
  ],
  "components": [
    {
      "name": "TrainIntegrityManager",
      "usage_name": "trainIntegrityManager",
      "description": "Receives train integrity status detected by an external system, accepts driver manual confirmation only while the train is stationary, and forwards the confirmed integrity to the RBC.",
      "parent": null,
      "ports": [
        {"name": "integrityIn", "port_type": "TrainIntegrityPort", "direction": "in", "items": ["IntegrityStatus"]},
        {"name": "driverConfirm", "port_type": "DriverInputPort", "direction": "in", "items": ["DriverCommand"]},
        {"name": "integrityStatusOut", "port_type": "TrainIntegrityPort", "direction": "out", "items": ["IntegrityStatus"]},
        {"name": "trackside", "port_type": "TracksideLinkPort", "direction": "out", "items": ["TracksideMessage"]}
      ],
      "attributes": [
        {"name": "trainSpeed", "type": "Real", "value": null, "unit": "km/h", "source_requirement": "4.9.5.4"},
        {"name": "integrityConfirmed", "type": "Boolean", "value": null, "unit": null, "source_requirement": "4.9.5.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TrainDataReporter",
      "usage_name": "trainDataReporter",
      "description": "Sends train data to the trackside after driver confirmation or on entry into an RBC area.",
      "parent": null,
      "ports": [
        {"name": "confirmIn", "port_type": "TrainIntegrityPort", "direction": "in", "items": ["IntegrityStatus"]},
        {"name": "rbcAreaIn", "port_type": "RbcAreaPort", "direction": "in", "items": ["RbcAreaEvent"]},
        {"name": "trackside", "port_type": "TracksideLinkPort", "direction": "out", "items": ["TracksideMessage", "TrainData"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "MovementAuthorityManager",
      "usage_name": "movementAuthorityManager",
      "description": "Handles co-operative revocation of a Movement Authority: receives the RBC's proposed new target location, checks whether the train can stop there, and either accepts the revocation or rejects it and keeps the old target.",
      "parent": null,
      "ports": [
        {"name": "trackside", "port_type": "TracksideLinkPort", "direction": "inout", "items": ["TracksideMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RbcTransitionManager",
      "usage_name": "rbcTransitionManager",
      "description": "Performs automatic handover from one RBC area to another without driver intervention, using the available radio(s); with a single radio the transition is still performed, possibly with a performance penalty.",
      "parent": null,
      "ports": [
        {"name": "areaOut", "port_type": "RbcAreaPort", "direction": "out", "items": ["RbcAreaEvent"]},
        {"name": "radioLink", "port_type": "RadioLinkPort", "direction": "inout", "items": ["RadioMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RadioManager",
      "usage_name": "radioManager",
      "description": "Manages the trainborne radio(s), routes application messages between onboard functions and the RBC, and supports simultaneous connections when two operational radios are fitted.",
      "parent": null,
      "ports": [
        {"name": "onboardBus", "port_type": "TracksideLinkPort", "direction": "inout", "items": ["TracksideMessage"]},
        {"name": "rbcLink", "port_type": "TracksideLinkPort", "direction": "inout", "items": ["TracksideMessage"]},
        {"name": "rbcTransitionCtl", "port_type": "RadioLinkPort", "direction": "inout", "items": ["RadioMessage"]}
      ],
      "attributes": [
        {"name": "radioCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "4.9.12.2"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FailureSupervisor",
      "usage_name": "failureSupervisor",
      "description": "Detects trainborne equipment failures that compromise train supervision safety, immediately commands the brake, signals the failure to the DMI, and reports the resulting performance restriction to the RBC if possible.",
      "parent": null,
      "ports": [
        {"name": "trackside", "port_type": "TracksideLinkPort", "direction": "out", "items": ["TracksideMessage"]},
        {"name": "brakeCmd", "port_type": "BrakeCommandPort", "direction": "out", "items": ["BrakeCommand"]},
        {"name": "dmiOut", "port_type": "DisplayPort", "direction": "out", "items": ["FailureIndication"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DriverInterface",
      "usage_name": "driverInterface",
      "description": "Driver Machine Interface (DMI) that presents failure occurrences to the driver and carries the driver's manual integrity confirmation to the onboard logic.",
      "parent": null,
      "ports": [
        {"name": "driverIn", "port_type": "DriverInputPort", "direction": "in", "items": ["DriverCommand"]},
        {"name": "confirmOut", "port_type": "DriverInputPort", "direction": "out", "items": ["DriverCommand"]},
        {"name": "failureIn", "port_type": "DisplayPort", "direction": "in", "items": ["FailureIndication"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ExternalTrainIntegritySystem",
      "usage_name": "externalTrainIntegritySystem",
      "description": "System outside ETCS that detects train integrity.",
      "parent": null,
      "ports": [
        {"name": "integrityOut", "port_type": "TrainIntegrityPort", "direction": "out", "items": ["IntegrityStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Driver",
      "usage_name": "driver",
      "description": "Train driver who confirms train integrity and issues commands via the DMI.",
      "parent": null,
      "ports": [
        {"name": "driverCmd", "port_type": "DriverInputPort", "direction": "out", "items": ["DriverCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Rbc",
      "usage_name": "rbc",
      "description": "Trackside Radio Block Centre that issues Movement Authorities and receives train data and integrity status.",
      "parent": null,
      "ports": [
        {"name": "tracksideLink", "port_type": "TracksideLinkPort", "direction": "inout", "items": ["TracksideMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "BrakeSystem",
      "usage_name": "brakeSystem",
      "description": "Train brake system that executes brake commands from ETCS.",
      "parent": null,
      "ports": [
        {"name": "brakeIn", "port_type": "BrakeCommandPort", "direction": "in", "items": ["BrakeCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "TrainIntegrityPort",
    "DriverInputPort",
    "DisplayPort",
    "TracksideLinkPort",
    "RadioLinkPort",
    "RbcAreaPort",
    "BrakeCommandPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "integrityFeed",
      "source": "externalTrainIntegritySystem.integrityOut",
      "target": "trainIntegrityManager.integrityIn",
      "interface": null,
      "description": "Train integrity status detected outside ETCS is delivered to the onboard integrity function."
    },
    {
      "name": "driverEntry",
      "source": "driver.driverCmd",
      "target": "driverInterface.driverIn",
      "interface": null,
      "description": "Driver issues the integrity confirmation through the DMI."
    },
    {
      "name": "driverConfirmation",
      "source": "driverInterface.confirmOut",
      "target": "trainIntegrityManager.driverConfirm",
      "interface": null,
      "description": "Manual integrity confirmation forwarded to the integrity manager for stationary check and processing."
    },
    {
      "name": "integrityToData",
      "source": "trainIntegrityManager.integrityStatusOut",
      "target": "trainDataReporter.confirmIn",
      "interface": null,
      "description": "Confirmed integrity triggers the train data report."
    },
    {
      "name": "rbcAreaEvent",
      "source": "rbcTransitionManager.areaOut",
      "target": "trainDataReporter.rbcAreaIn",
      "interface": null,
      "description": "Entry into an RBC area triggers the train data report."
    },
    {
      "name": "integrityUplink",
      "source": "trainIntegrityManager.trackside",
      "target": "radioManager.onboardBus",
      "interface": null,
      "description": "Integrity status message to the RBC via the radio manager."
    },
    {
      "name": "dataUplink",
      "source": "trainDataReporter.trackside",
      "target": "radioManager.onboardBus",
      "interface": null,
      "description": "Train data message to the RBC via the radio manager."
    },
    {
      "name": "maUplink",
      "source": "movementAuthorityManager.trackside",
      "target": "radioManager.onboardBus",
      "interface": null,
      "description": "Movement Authority revocation exchange (proposal, acceptance or rejection) with the RBC via the radio manager."
    },
    {
      "name": "failureUplink",
      "source": "failureSupervisor.trackside",
      "target": "radioManager.onboardBus",
      "interface": null,
      "description": "Performance restriction report to the RBC, if possible."
    },
    {
      "name": "transitionControl",
      "source": "rbcTransitionManager.radioLink",
      "target": "radioManager.rbcTransitionCtl",
      "interface": null,
      "description": "Radio control for RBC handover, using one or two radios as available."
    },
    {
      "name": "rbcLink",
      "source": "radioManager.rbcLink",
      "target": "rbc.tracksideLink",
      "interface": null,
      "description": "Radio link between the train and the RBC."
    },
    {
      "name": "brakeCommand",
      "source": "failureSupervisor.brakeCmd",
      "target": "brakeSystem.brakeIn",
      "interface": null,
      "description": "Immediate brake command on failure compromising train supervision safety."
    },
    {
      "name": "failureDisplay",
      "source": "failureSupervisor.dmiOut",
      "target": "driverInterface.failureIn",
      "interface": null,
      "description": "Failure occurrence shown on the DMI."
    }
  ],
  "allocations": [
    {
      "requirement_id": "4.9.5.1",
      "components": ["trainIntegrityManager"],
      "rationale": "Integrity status from the external detection system is handled and sent to the trackside by the integrity manager."
    },
    {
      "requirement_id": "4.9.5.4",
      "components": ["trainIntegrityManager"],
      "rationale": "Driver confirmation logic, including the stationary-only check, belongs to the integrity manager; the DMI only relays the input."
    },
    {
      "requirement_id": "4.9.9.1",
      "components": ["trainDataReporter"],
      "rationale": "Train data reporting is triggered by driver confirmation or RBC area entry, both handled by this component."
    },
    {
      "requirement_id": "4.9.10.1",
      "components": ["movementAuthorityManager"],
      "rationale": "Co-operative Movement Authority revocation is managed by the MA manager."
    },
    {
      "requirement_id": "4.9.10.2",
      "components": ["movementAuthorityManager"],
      "rationale": "Revocation to a new target location proposed by the RBC is handled by the MA manager."
    },
    {
      "requirement_id": "4.9.10.3",
      "components": ["movementAuthorityManager"],
      "rationale": "Acceptance check of the proposed target location is part of the MA manager's revocation logic."
    },
    {
      "requirement_id": "4.9.10.4",
      "components": ["movementAuthorityManager"],
      "rationale": "Rejection of the revocation and retention of the old target is decided by the MA manager."
    },
    {
      "requirement_id": "4.9.12.1",
      "components": ["rbcTransitionManager"],
      "rationale": "Automatic RBC-to-RBC transition is performed by the transition manager."
    },
    {
      "requirement_id": "4.9.12.2",
      "components": ["radioManager"],
      "rationale": "Dual-radio operation without performance penalty depends on the radio manager's use of two operational radios."
    },
    {
      "requirement_id": "4.9.12.3",
      "components": ["rbcTransitionManager"],
      "rationale": "The transition must still be possible with one radio; the transition manager performs it using the single available radio."
    },
    {
      "requirement_id": "5.2.1.1",
      "components": ["failureSupervisor"],
      "rationale": "The failure supervisor detects safety-relevant equipment failures and commands the brake immediately."
    },
    {
      "requirement_id": "5.2.1.2a",
      "components": ["driverInterface"],
      "rationale": "The DMI displays failure occurrences to the driver."
    },
    {
      "requirement_id": "5.2.1.2c",
      "components": ["failureSupervisor"],
      "rationale": "The failure supervisor owns the performance restriction and reports it to the RBC if possible."
    }
  ],
  "verifications": [
    {
      "name": "integrityReportingTest",
      "requirement_ids": ["4.9.5.1"],
      "method": "test",
      "description": "Inject integrity status from the external system and verify it is transmitted to the RBC."
    },
    {
      "name": "driverConfirmationStationaryTest",
      "requirement_ids": ["4.9.5.4"],
      "method": "test",
      "description": "Verify driver integrity confirmation is accepted only at zero speed and rejected when the train is moving."
    },
    {
      "name": "trainDataTriggerTest",
      "requirement_ids": ["4.9.9.1"],
      "method": "test",
      "description": "Verify train data is sent after driver confirmation and on entry into an RBC area."
    },
    {
      "name": "maRevocationCooperativeTest",
      "requirement_ids": ["4.9.10.1", "4.9.10.2"],
      "method": "test",
      "description": "Verify a Movement Authority can be revoked cooperatively with a new target location proposed by the RBC."
    },
    {
      "name": "maRevocationAcceptanceTest",
      "requirement_ids": ["4.9.10.3", "4.9.10.4"],
      "method": "test",
      "description": "Verify the proposed target is checked for stoppability, that an unstoppable target is rejected, and that the old target is retained."
    },
    {
      "name": "rbcTransitionTest",
      "requirement_ids": ["4.9.12.1", "4.9.12.3"],
      "method": "test",
      "description": "Verify automatic RBC transition without driver intervention with one radio, including the performance-penalty case."
    },
    {
      "name": "dualRadioTransitionAnalysis",
      "requirement_ids": ["4.9.12.2"],
      "method": "analysis",
      "description": "Analyse timing and speed/spacing profiles for RBC transition with two operational radios to show no performance penalty."
    },
    {
      "name": "failureBrakeTest",
      "requirement_ids": ["5.2.1.1"],
      "method": "test",
      "description": "Inject a safety-relevant equipment failure and verify the brake is commanded immediately and the train stops."
    },
    {
      "name": "failureDisplayInspection",
      "requirement_ids": ["5.2.1.2a"],
      "method": "inspection",
      "description": "Inspect the DMI to confirm a failure occurrence is displayed."
    },
    {
      "name": "restrictionReportingTest",
      "requirement_ids": ["5.2.1.2c"],
      "method": "test",
      "description": "Verify the performance restriction is transmitted to the RBC when possible."
    }
  ],
  "assumptions": [
    "The integrity detection system, driver, RBC and brake system are external actors; their internal behaviour is not part of the architecture.",
    "Movement Authority revocation acceptance (4.9.10.3) uses train speed, position and braking data that are assumed to be available from other ETCS onboard functions not modelled here.",
    "The stationary check in 4.9.5.4 uses a speed value supplied to TrainIntegrityManager; the source of that speed is not specified.",
    "Train integrity is confirmed by the driver through the DMI; the DMI relays input but does not own the confirmation logic.",
    "Failure detection of trainborne equipment is internal to FailureSupervisor; no separate diagnostic component is assumed.",
    "All trackside-bound messages share a single onboard bus provided by RadioManager, which is a modelling simplification.",
    "The radio count is a configuration attribute of RadioManager; single-radio operation is a degraded mode of the same components.",
    "Performance restriction reporting (5.2.1.2c) is 'if possible', so it is modelled as best-effort uplink without a separate acknowledgement path.",
    "Only the messages named in the requirements are modelled; detailed message content and encoding are not specified."
  ]
}
```