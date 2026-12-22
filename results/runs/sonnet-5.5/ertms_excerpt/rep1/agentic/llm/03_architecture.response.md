```json
{
  "system_name": "EtcsOnboardTrackside",
  "description": "Logical architecture of the ETCS on-board subsystem and its interaction with the RBC (trackside). The on-board comprises an on-board supervisor (European Vital Computer function) that supervises the train, commands the brake and handles failures; a train integrity handler that accepts integrity information from an external system or driver confirmation; a train data handler that sends train data; a movement authority revocation handler that evaluates RBC-proposed target locations; an RBC transition manager that performs automatic RBC-to-RBC handover; a radio communication unit supporting one or two operational radios; and a DMI for driver interaction. The RBC, external train integrity monitoring system, driver and train brake are external.",
  "boundary": [
    "Inside: ETCS on-board equipment (OnboardSupervisor, TrainIntegrityHandler, TrainDataHandler, MaRevocationHandler, RbcTransitionManager, RadioCommunicationUnit, Dmi)",
    "Outside: Driver, Radio Block Centre (RBC) trackside, external train integrity monitoring system, train brake system, train odometry/speed source (ETCS-external or abstracted)"
  ],
  "components": [
    {
      "name": "OnboardSupervisor",
      "usage_name": "onboardSupervisor",
      "description": "Core on-board supervision function. Supervises train safety, detects failures of trainborne equipment that compromise supervision, commands the brake to stop the train, requests failure display, and reports performance restrictions to the RBC. Provides train standstill status.",
      "parent": null,
      "ports": [
        {"name": "brakeCmdPort", "port_type": "BrakeCommandPort", "direction": "out", "items": ["BrakeCommand"]},
        {"name": "displayPort", "port_type": "DisplayPort", "direction": "out", "items": ["FailureIndication"]},
        {"name": "statusPort", "port_type": "TrainStatusPort", "direction": "out", "items": ["TrainStatus"]},
        {"name": "restrictionPort", "port_type": "RestrictionReportPort", "direction": "out", "items": ["PerformanceRestriction"]},
        {"name": "targetCheckPort", "port_type": "TargetCheckPort", "direction": "in", "items": ["TargetCheckRequest", "TargetCheckResult"]},
        {"name": "speedPort", "port_type": "TrainMotionPort", "direction": "in", "items": ["TrainMotionData"]}
      ],
      "attributes": [
        {"name": "safetyCompromised", "type": "Boolean", "value": null, "unit": null, "source_requirement": "5.2.1.1"},
        {"name": "standstill", "type": "Boolean", "value": null, "unit": null, "source_requirement": "4.9.5.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TrainIntegrityHandler",
      "usage_name": "trainIntegrityHandler",
      "description": "Collects train integrity information from an external integrity monitoring system or from manual driver confirmation (only accepted at standstill) and forwards it to the RBC.",
      "parent": null,
      "ports": [
        {"name": "externalIntegrityPort", "port_type": "IntegrityInputPort", "direction": "in", "items": ["ExternalIntegrityInfo"]},
        {"name": "driverConfirmPort", "port_type": "DriverConfirmationPort", "direction": "in", "items": ["IntegrityConfirmation"]},
        {"name": "statusPort", "port_type": "TrainStatusPort", "direction": "in", "items": ["TrainStatus"]},
        {"name": "integrityOutPort", "port_type": "TrackMessagePort", "direction": "out", "items": ["TrainIntegrityReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TrainDataHandler",
      "usage_name": "trainDataHandler",
      "description": "Sends train data to the trackside after driver confirmation or on entering an RBC area.",
      "parent": null,
      "ports": [
        {"name": "driverConfirmPort", "port_type": "DriverConfirmationPort", "direction": "in", "items": ["TrainDataConfirmation"]},
        {"name": "areaEntryPort", "port_type": "AreaEntryPort", "direction": "in", "items": ["RbcAreaEntryEvent"]},
        {"name": "trainDataOutPort", "port_type": "TrackMessagePort", "direction": "out", "items": ["TrainData"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "MaRevocationHandler",
      "usage_name": "maRevocationHandler",
      "description": "Handles co-operative Movement Authority revocation: receives a new target location proposed by the RBC, checks acceptability (ability to stop), accepts it or rejects and retains the old target location.",
      "parent": null,
      "ports": [
        {"name": "revocationInPort", "port_type": "TrackMessagePort", "direction": "in", "items": ["MaRevocationProposal"]},
        {"name": "revocationOutPort", "port_type": "TrackMessagePort", "direction": "out", "items": ["MaRevocationResponse"]},
        {"name": "targetCheckPort", "port_type": "TargetCheckPort", "direction": "out", "items": ["TargetCheckRequest", "TargetCheckResult"]}
      ],
      "attributes": [
        {"name": "currentTargetLocation", "type": "Real", "value": null, "unit": "m", "source_requirement": "4.9.10.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RbcTransitionManager",
      "usage_name": "rbcTransitionManager",
      "description": "Performs automatic handover between RBC areas without driver intervention, using one or two radios; with two radios there is no performance penalty, with one radio handover may incur a penalty.",
      "parent": null,
      "ports": [
        {"name": "handoverPort", "port_type": "TrackMessagePort", "direction": "inout", "items": ["HandoverMessage"]},
        {"name": "areaEntryPort", "port_type": "AreaEntryPort", "direction": "out", "items": ["RbcAreaEntryEvent"]},
        {"name": "radioControlPort", "port_type": "RadioControlPort", "direction": "out", "items": ["RadioSessionCommand"]}
      ],
      "attributes": [
        {"name": "operationalRadioCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "4.9.12.2"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RadioCommunicationUnit",
      "usage_name": "radioCommunicationUnit",
      "description": "Provides the radio link(s) to the RBC; one or two operational radios. Multiplexes outgoing on-board messages and distributes incoming RBC messages.",
      "parent": null,
      "ports": [
        {"name": "integrityIn", "port_type": "TrackMessagePort", "direction": "in", "items": ["TrainIntegrityReport"]},
        {"name": "trainDataIn", "port_type": "TrackMessagePort", "direction": "in", "items": ["TrainData"]},
        {"name": "restrictionIn", "port_type": "RestrictionReportPort", "direction": "in", "items": ["PerformanceRestriction"]},
        {"name": "revocationToOnboard", "port_type": "TrackMessagePort", "direction": "out", "items": ["MaRevocationProposal"]},
        {"name": "revocationFromOnboard", "port_type": "TrackMessagePort", "direction": "in", "items": ["MaRevocationResponse"]},
        {"name": "handoverPort", "port_type": "TrackMessagePort", "direction": "inout", "items": ["HandoverMessage"]},
        {"name": "radioControlPort", "port_type": "RadioControlPort", "direction": "in", "items": ["RadioSessionCommand"]},
        {"name": "rbcLink", "port_type": "RadioLinkPort", "direction": "inout", "items": ["RadioMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Dmi",
      "usage_name": "dmi",
      "description": "Driver-Machine Interface: displays failure occurrence and accepts driver confirmations (train integrity, train data).",
      "parent": null,
      "ports": [
        {"name": "displayPort", "port_type": "DisplayPort", "direction": "in", "items": ["FailureIndication"]},
        {"name": "integrityConfirmOut", "port_type": "DriverConfirmationPort", "direction": "out", "items": ["IntegrityConfirmation"]},
        {"name": "trainDataConfirmOut", "port_type": "DriverConfirmationPort", "direction": "out", "items": ["TrainDataConfirmation"]},
        {"name": "driverPort", "port_type": "DriverInterfacePort", "direction": "inout", "items": ["DriverInput", "DriverDisplay"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Driver",
      "usage_name": "driver",
      "description": "Train driver (external actor).",
      "parent": null,
      "ports": [
        {"name": "driverPort", "port_type": "DriverInterfacePort", "direction": "inout", "items": ["DriverInput", "DriverDisplay"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Rbc",
      "usage_name": "rbc",
      "description": "Trackside Radio Block Centre (external).",
      "parent": null,
      "ports": [
        {"name": "rbcLink", "port_type": "RadioLinkPort", "direction": "inout", "items": ["RadioMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ExternalIntegritySystem",
      "usage_name": "externalIntegritySystem",
      "description": "System outside ETCS that detects train integrity (external).",
      "parent": null,
      "ports": [
        {"name": "integrityOut", "port_type": "IntegrityInputPort", "direction": "out", "items": ["ExternalIntegrityInfo"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "TrainBrake",
      "usage_name": "trainBrake",
      "description": "Train brake system commanded by ETCS (external).",
      "parent": null,
      "ports": [
        {"name": "brakeCmdPort", "port_type": "BrakeCommandPort", "direction": "in", "items": ["BrakeCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "BrakeCommandPort",
    "DisplayPort",
    "TrainStatusPort",
    "RestrictionReportPort",
    "TargetCheckPort",
    "TrainMotionPort",
    "IntegrityInputPort",
    "DriverConfirmationPort",
    "TrackMessagePort",
    "AreaEntryPort",
    "RadioControlPort",
    "RadioLinkPort",
    "DriverInterfacePort"
  ],
  "interfaces": [
    "BrakeCommandInterface",
    "DisplayInterface",
    "TrainStatusInterface",
    "RestrictionReportInterface",
    "TargetCheckInterface",
    "IntegrityInputInterface",
    "DriverConfirmationInterface",
    "TrackMessageInterface",
    "AreaEntryInterface",
    "RadioControlInterface",
    "RadioLinkInterface",
    "DriverInterface"
  ],
  "connections": [
    {"name": "supervisorToBrake", "source": "onboardSupervisor.brakeCmdPort", "target": "trainBrake.brakeCmdPort", "interface": "BrakeCommandInterface", "description": "Emergency/service brake command on safety-compromising failure."},
    {"name": "supervisorToDmi", "source": "onboardSupervisor.displayPort", "target": "dmi.displayPort", "interface": "DisplayInterface", "description": "Failure indication to DMI."},
    {"name": "supervisorStatusToIntegrity", "source": "onboardSupervisor.statusPort", "target": "trainIntegrityHandler.statusPort", "interface": "TrainStatusInterface", "description": "Standstill status for manual integrity confirmation."},
    {"name": "supervisorRestrictionToRadio", "source": "onboardSupervisor.restrictionPort", "target": "radioCommunicationUnit.restrictionIn", "interface": "RestrictionReportInterface", "description": "Performance restriction report to RBC."},
    {"name": "revocationTargetCheck", "source": "maRevocationHandler.targetCheckPort", "target": "onboardSupervisor.targetCheckPort", "interface": "TargetCheckInterface", "description": "Check whether the train can stop at the proposed target."},
    {"name": "externalIntegrityToHandler", "source": "externalIntegritySystem.integrityOut", "target": "trainIntegrityHandler.externalIntegrityPort", "interface": "IntegrityInputInterface", "description": "Externally detected train integrity information."},
    {"name": "dmiIntegrityConfirm", "source": "dmi.integrityConfirmOut", "target": "trainIntegrityHandler.driverConfirmPort", "interface": "DriverConfirmationInterface", "description": "Driver integrity confirmation."},
    {"name": "dmiTrainDataConfirm", "source": "dmi.trainDataConfirmOut", "target": "trainDataHandler.driverConfirmPort", "interface": "DriverConfirmationInterface", "description": "Driver train data confirmation."},
    {"name": "driverToDmi", "source": "driver.driverPort", "target": "dmi.driverPort", "interface": "DriverInterface", "description": "Driver interaction."},
    {"name": "integrityToRadio", "source": "trainIntegrityHandler.integrityOutPort", "target": "radioCommunicationUnit.integrityIn", "interface": "TrackMessageInterface", "description": "Integrity report to RBC."},
    {"name": "trainDataToRadio", "source": "trainDataHandler.trainDataOutPort", "target": "radioCommunicationUnit.trainDataIn", "interface": "TrackMessageInterface", "description": "Train data to RBC."},
    {"name": "radioToRevocation", "source": "radioCommunicationUnit.revocationToOnboard", "target": "maRevocationHandler.revocationInPort", "interface": "TrackMessageInterface", "description": "RBC proposal of new target location."},
    {"name": "revocationToRadio", "source": "maRevocationHandler.revocationOutPort", "target": "radioCommunicationUnit.revocationFromOnboard", "interface": "TrackMessageInterface", "description": "Accept/reject response."},
    {"name": "handoverToRadio", "source": "rbcTransitionManager.handoverPort", "target": "radioCommunicationUnit.handoverPort", "interface": "TrackMessageInterface", "description": "RBC handover messages."},
    {"name": "radioControl", "source": "rbcTransitionManager.radioControlPort", "target": "radioCommunicationUnit.radioControlPort", "interface": "RadioControlInterface", "description": "Session establishment/termination across radios."},
    {"name": "areaEntryToTrainData", "source": "rbcTransitionManager.areaEntryPort", "target": "trainDataHandler.areaEntryPort", "interface": "AreaEntryInterface", "description": "RBC area entry triggers train data sending."},
    {"name": "radioToRbc", "source": "radioCommunicationUnit.rbcLink", "target": "rbc.rbcLink", "interface": "RadioLinkInterface", "description": "Radio link to trackside."}
  ],
  "allocations": [
    {"requirement_id": "4.9.5.1", "components": ["trainIntegrityHandler"], "rationale": "Receives externally detected integrity and forwards it to trackside."},
    {"requirement_id": "4.9.5.4", "components": ["trainIntegrityHandler"], "rationale": "Accepts manual driver confirmation only when standstill is indicated."},
    {"requirement_id": "4.9.9.1", "components": ["trainDataHandler"], "rationale": "Triggers train data sending on driver confirmation or RBC area entry."},
    {"requirement_id": "4.9.10.1", "components": ["maRevocationHandler"], "rationale": "Implements co-operative MA revocation on board."},
    {"requirement_id": "4.9.10.2", "components": ["maRevocationHandler"], "rationale": "Processes RBC-proposed new target location."},
    {"requirement_id": "4.9.10.3", "components": ["maRevocationHandler"], "rationale": "Checks the proposed target for acceptance (using supervisor stopping capability)."},
    {"requirement_id": "4.9.10.4", "components": ["maRevocationHandler"], "rationale": "Rejects and keeps the old target if the train cannot stop."},
    {"requirement_id": "4.9.12.1", "components": ["rbcTransitionManager"], "rationale": "Automatic handover without driver intervention."},
    {"requirement_id": "4.9.12.2", "components": ["rbcTransitionManager", "radioCommunicationUnit"], "rationale": "Two radios enable seamless handover without penalty."},
    {"requirement_id": "4.9.12.3", "components": ["rbcTransitionManager"], "rationale": "Single radio handover with possible penalty."},
    {"requirement_id": "5.2.1.1", "components": ["onboardSupervisor"], "rationale": "Failure detection and brake command."},
    {"requirement_id": "5.2.1.2a", "components": ["dmi"], "rationale": "DMI displays failure occurrence indicated by supervisor."},
    {"requirement_id": "5.2.1.2c", "components": ["onboardSupervisor"], "rationale": "Supervisor produces the performance restriction report; radio unit only transports it."}
  ],
  "verifications": [
    {"name": "externalIntegrityForwardingTest", "requirement_ids": ["4.9.5.1"], "method": "test", "description": "Inject external integrity info and verify the report reaches the RBC."},
    {"name": "manualIntegrityConfirmationTest", "requirement_ids": ["4.9.5.4"], "method": "test", "description": "Driver confirmation is accepted at standstill and refused when moving."},
    {"name": "trainDataTriggerTest", "requirement_ids": ["4.9.9.1"], "method": "test", "description": "Train data sent after driver confirmation and on RBC area entry."},
    {"name": "maRevocationTest", "requirement_ids": ["4.9.10.1", "4.9.10.2", "4.9.10.3", "4.9.10.4"], "method": "test", "description": "RBC proposes new targets: reachable one accepted; unreachable one rejected with old target retained."},
    {"name": "automaticHandoverTest", "requirement_ids": ["4.9.12.1"], "method": "demonstration", "description": "Run across an RBC boundary and observe no driver action."},
    {"name": "twoRadioHandoverPerformanceTest", "requirement_ids": ["4.9.12.2"], "method": "test", "description": "Measure spacing and speed impact with two radios."},
    {"name": "singleRadioHandoverTest", "requirement_ids": ["4.9.12.3"], "method": "test", "description": "Handover with a single radio completes, penalty measured."},
    {"name": "failureBrakeTest", "requirement_ids": ["5.2.1.1"], "method": "test", "description": "Inject safety-compromising failures and verify brake command and stop."},
    {"name": "failureDisplayTest", "requirement_ids": ["5.2.1.2a"], "method": "test", "description": "Inject failure and verify DMI indication."},
    {"name": "restrictionReportTest", "requirement_ids": ["5.2.1.2c"], "method": "test", "description": "Inject performance-limiting failure and verify the restriction is sent to the RBC when radio is available."}
  ],
  "assumptions": [
    "The ETCS on-board is the system of interest; the RBC is modelled as an external trackside system.",
    "Train data and integrity confirmations are separate driver inputs via the DMI.",
    "Standstill status is derived by the OnboardSupervisor from odometry/speed data (speedPort), whose source is outside the modelled boundary.",
    "The OnboardSupervisor owns stopping-distance/braking-curve computation and answers target acceptability checks from MaRevocationHandler.",
    "Radio unit handles transport only; it contains no application logic, and RBC handover logic resides in RbcTransitionManager.",
    "The number of operational radios (one or two) is a configuration parameter of the train.",
    "Performance restriction is transmitted 'if possible', i.e. only when a radio session is available.",
    "Requirement 4.9.12.2 is allocated jointly to RbcTransitionManager and RadioCommunicationUnit because performance without penalty depends on the second radio.",
    "The Driver component is external; the DMI is part of the ETCS boundary.",
    "The speedPort on OnboardSupervisor has no connected source in this model; the odometry source is left abstract."
  ]
}
```