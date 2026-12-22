# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "4.9.5.1",
  "original_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS",
  "normalized_text": "The ETCS on-board equipment shall be capable of sending train integrity information, detected by a system outside ETCS, to the trackside.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.5.4",
  "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
  "normalized_text": "The driver shall be able to manually confirm train integrity to the RBC, and this confirmation shall only be possible while the train is stationary.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.9.1",
  "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
  "normalized_text": "The ETCS on-board equipment shall be capable of sending train data to the trackside after the driver confirms it, or when the train enters the RBC area.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.1",
  "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
  "normalized_text": "The system shall support revoking a Movement Authority already issued to a train, performed co-operatively between the RBC and the train.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.2",
  "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
  "normalized_text": "The co-operative revocation of a Movement Authority shall be possible to a new target location proposed by the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.3",
  "original_text": "The new target location shall be checked for acceptance by the on board.",
  "normalized_text": "The ETCS on-board equipment shall check the proposed new target location for acceptance.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.4",
  "original_text": "If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.",
  "normalized_text": "If the train cannot stop at the proposed new target location, the train shall reject the request and keep the old target location.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.1",
  "original_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
  "normalized_text": "The train shall be able to automatically transition from one RBC area to another without driver intervention.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.2",
  "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
  "normalized_text": "If the train is equipped with two operational radios, a transition from one RBC to another shall result in no performance penalty to train spacing or train speed.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "4.9.12.3",
  "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
  "normalized_text": "If the train is equipped with only one operational radio, the train shall still be able to pass from one RBC to another, although this may result in a performance penalty.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "5.2.1.1",
  "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "normalized_text": "If trainborne equipment failures compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "5.2.1.2a",
  "original_text": "The occurrence of a failure shall be displayed on the DMI.",
  "normalized_text": "The occurrence of a failure shall be displayed on the Driver Machine Interface (DMI).",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.2c",
  "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
  "normalized_text": "In an ETCS configuration with RBC, the ETCS trainborne equipment shall, where possible, transmit the performance restriction to the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "EtcsOnboardEquipment",
 "description": "The ETCS on-board equipment supervises a train operating under an RBC-controlled Movement Authority. It reports train integrity, driver confirmations and train data to the RBC, performs co-operative Movement Authority revocation with on-board stop-feasibility checking, manages automatic RBC-to-RBC handover with radio-count-dependent performance, and responds to trainborne equipment failures by commanding the brake, displaying the failure to the driver, and transmitting any performance restriction to the RBC. Train integrity detection, braking, speed measurement, the driver, and the RBC are outside the system boundary.",
 "boundary": [
  "Inside: TrainIntegrityManager, TrainDataReporter, MovementAuthorityManager, RbcHandoverController, RadioChannelManager, TrainSupervisionFailureMonitor, DriverMachineInterface",
  "Outside: TrainIntegrityDetectionSystem (external system providing train integrity), SpeedSensor (provides train speed), BrakeSystem (executes brake commands and provides braking estimates), Driver (actor), RbcTrackside (RBC on the trackside)"
 ],
 "components": [
  {
   "name": "TrainIntegrityManager",
   "usage_name": "trainIntegrityManager",
   "description": "Receives train integrity status from the external integrity detection system, accepts the driver's manual confirmation only while the train is stationary, and sends integrity information to the RBC.",
   "ports": [
    {
     "name": "integrityIn",
     "port_type": "TrainIntegrityPort",
     "direction": "in",
     "items": [
      "TrainIntegrityStatus"
     ]
    },
    {
     "name": "driverConfirmIn",
     "port_type": "DmiPort",
     "direction": "in",
     "items": [
      "DriverConfirmation"
     ]
    },
    {
     "name": "speedIn",
     "port_type": "SpeedPort",
     "direction": "in",
     "items": [
      "TrainSpeed"
     ]
    },
    {
     "name": "integrityOut",
     "port_type": "RadioLinkPort",
     "direction": "out",
     "items": [
      "TrainIntegrityStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "integrityConfirmed",
     "type": "Boolean",
     "source_requirement": "4.9.5.4"
    },
    {
     "name": "stationarySpeedThreshold",
     "type": "Real",
     "value": "0",
     "unit": "km/h",
     "source_requirement": "4.9.5.4"
    }
   ],
   "external": false
  },
  {
   "name": "TrainDataReporter",
   "usage_name": "trainDataReporter",
   "description": "Sends train data to the RBC after driver confirmation or when the train enters an RBC area.",
   "ports": [
    {
     "name": "driverConfirmIn",
     "port_type": "DmiPort",
     "direction": "in",
     "items": [
      "DriverConfirmation"
     ]
    },
    {
     "name": "handoverEventIn",
     "port_type": "HandoverEventPort",
     "direction": "in",
     "items": [
      "HandoverEvent"
     ]
    },
    {
     "name": "trainDataOut",
     "port_type": "RadioLinkPort",
     "direction": "out",
     "items": [
      "TrainData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "MovementAuthorityManager",
   "usage_name": "movementAuthorityManager",
   "description": "Handles co-operative revocation of a Movement Authority: receives an RBC-proposed new target location, checks on-board that the train can stop there using the braking estimate and current speed, accepts or rejects the proposal, and keeps the old target on rejection.",
   "ports": [
    {
     "name": "maIn",
     "port_type": "RadioLinkPort",
     "direction": "in",
     "items": [
      "MovementAuthority",
      "TargetLocation"
     ]
    },
    {
     "name": "maOut",
     "port_type": "RadioLinkPort",
     "direction": "out",
     "items": [
      "MovementAuthority"
     ]
    },
    {
     "name": "brakingEstimateIn",
     "port_type": "BrakeCommandPort",
     "direction": "in",
     "items": [
      "BrakingEstimate"
     ]
    },
    {
     "name": "speedIn",
     "port_type": "SpeedPort",
     "direction": "in",
     "items": [
      "TrainSpeed"
     ]
    }
   ],
   "attributes": [
    {
     "name": "targetLocationAccepted",
     "type": "Boolean",
     "source_requirement": "4.9.10.3"
    },
    {
     "name": "activeTargetLocation",
     "type": "TargetLocation",
     "source_requirement": "4.9.10.4"
    }
   ],
   "external": false
  },
  {
   "name": "RbcHandoverController",
   "usage_name": "rbcHandoverController",
   "description": "Performs automatic transition from one RBC area to another without driver intervention, selecting the radio channel and signalling the area-entry event.",
   "ports": [
    {
     "name": "handoverCommandIn",
     "port_type": "RadioLinkPort",
     "direction": "in",
     "items": [
      "HandoverCommand"
     ]
    },
    {
     "name": "handoverEventOut",
     "port_type": "HandoverEventPort",
     "direction": "out",
     "items": [
      "HandoverEvent"
     ]
    },
    {
     "name": "radioSelectOut",
     "port_type": "RadioControlPort",
     "direction": "out",
     "items": [
      "RadioChannelState"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RadioChannelManager",
   "usage_name": "radioChannelManager",
   "description": "Manages the on-board radio channels toward the RBC, including the count of operational radios, which determines whether a handover incurs a performance penalty.",
   "ports": [
    {
     "name": "uplinkIn",
     "port_type": "RadioLinkPort",
     "direction": "in",
     "items": [
      "TrainIntegrityStatus",
      "TrainData",
      "PerformanceRestriction",
      "MovementAuthority"
     ]
    },
    {
     "name": "downlinkOut",
     "port_type": "RadioLinkPort",
     "direction": "out",
     "items": [
      "MovementAuthority",
      "HandoverCommand"
     ]
    },
    {
     "name": "radioControl",
     "port_type": "RadioControlPort",
     "direction": "in",
     "items": [
      "RadioChannelState"
     ]
    },
    {
     "name": "rbcLink",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "TrainIntegrityStatus",
      "TrainData",
      "PerformanceRestriction",
      "MovementAuthority",
      "HandoverCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "operationalRadioCount",
     "type": "Integer",
     "source_requirement": "4.9.12.2"
    }
   ],
   "external": false
  },
  {
   "name": "TrainSupervisionFailureMonitor",
   "usage_name": "trainSupervisionFailureMonitor",
   "description": "Detects trainborne equipment failures that compromise train supervision, commands an immediate brake application, triggers the driver failure display, and transmits the resulting performance restriction to the RBC where possible.",
   "ports": [
    {
     "name": "brakeCmdOut",
     "port_type": "BrakeCommandPort",
     "direction": "out",
     "items": [
      "BrakeCommand"
     ]
    },
    {
     "name": "failureDisplayOut",
     "port_type": "DmiPort",
     "direction": "out",
     "items": [
      "DisplayMessage"
     ]
    },
    {
     "name": "restrictionOut",
     "port_type": "RadioLinkPort",
     "direction": "out",
     "items": [
      "PerformanceRestriction"
     ]
    }
   ],
   "attributes": [
    {
     "name": "emergencyBrakeCommanded",
     "type": "Boolean",
     "source_requirement": "5.2.1.1"
    }
   ],
   "external": false
  },
  {
   "name": "DriverMachineInterface",
   "usage_name": "driverMachineInterface",
   "description": "Provides the driver interface: displays equipment failures and captures the driver's manual train-integrity confirmation.",
   "ports": [
    {
     "name": "driverIo",
     "port_type": "DmiPort",
     "direction": "inout",
     "items": [
      "DriverConfirmation",
      "DisplayMessage"
     ]
    },
    {
     "name": "displayIn",
     "port_type": "DmiPort",
     "direction": "in",
     "items": [
      "DisplayMessage"
     ]
    },
    {
     "name": "confirmOut",
     "port_type": "DmiPort",
     "direction": "out",
     "items": [
      "DriverConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TrainIntegrityDetectionSystem",
   "usage_name": "trainIntegrityDetectionSystem",
   "description": "External system outside ETCS that detects train integrity and provides the status to the ETCS on-board equipment.",
   "ports": [
    {
     "name": "integrityOut",
     "port_type": "TrainIntegrityPort",
     "direction": "out",
     "items": [
      "TrainIntegrityStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SpeedSensor",
   "usage_name": "speedSensor",
   "description": "External train speed measurement source providing speed to the ETCS on-board equipment.",
   "ports": [
    {
     "name": "speedOut",
     "port_type": "SpeedPort",
     "direction": "out",
     "items": [
      "TrainSpeed"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "BrakeSystem",
   "usage_name": "brakeSystem",
   "description": "External train brake system that executes brake commands and provides braking estimates for stop-feasibility checks.",
   "ports": [
    {
     "name": "brakeLink",
     "port_type": "BrakeCommandPort",
     "direction": "inout",
     "items": [
      "BrakeCommand",
      "BrakingEstimate"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Train driver who confirms train integrity and reads failure indications.",
   "ports": [
    {
     "name": "cabIo",
     "port_type": "DmiPort",
     "direction": "inout",
     "items": [
      "DriverConfirmation",
      "DisplayMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "RbcTrackside",
   "usage_name": "rbcTrackside",
   "description": "Radio Block Centre on the trackside, exchanging train data, Movement Authorities, and handover commands with the train.",
   "ports": [
    {
     "name": "rbcLink",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "TrainIntegrityStatus",
      "TrainData",
      "PerformanceRestriction",
      "MovementAuthority",
      "HandoverCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "TrainIntegrityPort",
  "DmiPort",
  "HandoverEventPort",
  "RadioLinkPort",
  "RadioControlPort",
  "SpeedPort",
  "BrakeCommandPort"
 ],
 "interfaces": [
  "RbcRadioInterface"
 ],
 "connections": [
  {
   "name": "integrityFeed",
   "source": "trainIntegrityDetectionSystem.integrityOut",
   "target": "trainIntegrityManager.integrityIn",
   "description": "External train integrity status to the on-board integrity manager."
  },
  {
   "name": "driverCabLink",
   "source": "driver.cabIo",
   "target": "driverMachineInterface.driverIo",
   "description": "Driver interaction with the DMI."
  },
  {
   "name": "confirmToIntegrity",
   "source": "driverMachineInterface.confirmOut",
   "target": "trainIntegrityManager.driverConfirmIn",
   "description": "Driver manual integrity confirmation to the integrity manager."
  },
  {
   "name": "confirmToDataReporter",
   "source": "driverMachineInterface.confirmOut",
   "target": "trainDataReporter.driverConfirmIn",
   "description": "Driver confirmation triggers train data transmission."
  },
  {
   "name": "integrityUplink",
   "source": "trainIntegrityManager.integrityOut",
   "target": "radioChannelManager.uplinkIn",
   "description": "Integrity status to the radio for transmission to the RBC."
  },
  {
   "name": "trainDataUplink",
   "source": "trainDataReporter.trainDataOut",
   "target": "radioChannelManager.uplinkIn",
   "description": "Train data to the radio for transmission to the RBC."
  },
  {
   "name": "restrictionUplink",
   "source": "trainSupervisionFailureMonitor.restrictionOut",
   "target": "radioChannelManager.uplinkIn",
   "description": "Performance restriction to the radio for transmission to the RBC."
  },
  {
   "name": "maAcceptanceUplink",
   "source": "movementAuthorityManager.maOut",
   "target": "radioChannelManager.uplinkIn",
   "description": "Acceptance or rejection of a proposed new target location to the RBC."
  },
  {
   "name": "maDownlink",
   "source": "radioChannelManager.downlinkOut",
   "target": "movementAuthorityManager.maIn",
   "description": "RBC Movement Authority and proposed new target location to the on-board MA manager."
  },
  {
   "name": "handoverCommandDownlink",
   "source": "radioChannelManager.downlinkOut",
   "target": "rbcHandoverController.handoverCommandIn",
   "description": "RBC handover command to the handover controller."
  },
  {
   "name": "radioSelect",
   "source": "rbcHandoverController.radioSelectOut",
   "target": "radioChannelManager.radioControl",
   "description": "Radio channel selection during RBC handover."
  },
  {
   "name": "handoverEvent",
   "source": "rbcHandoverController.handoverEventOut",
   "target": "trainDataReporter.handoverEventIn",
   "description": "RBC area entry event triggers train data transmission."
  },
  {
   "name": "rbcRadioLink",
   "source": "radioChannelManager.rbcLink",
   "target": "rbcTrackside.rbcLink",
   "interface": "RbcRadioInterface",
   "description": "Air interface between on-board radio and trackside RBC."
  },
  {
   "name": "brakeCommand",
   "source": "trainSupervisionFailureMonitor.brakeCmdOut",
   "target": "brakeSystem.brakeLink",
   "description": "Immediate brake command on trainborne failure."
  },
  {
   "name": "brakingEstimate",
   "source": "brakeSystem.brakeLink",
   "target": "movementAuthorityManager.brakingEstimateIn",
   "description": "Braking estimate used for the stop-feasibility check of a proposed target."
  },
  {
   "name": "speedToIntegrity",
   "source": "speedSensor.speedOut",
   "target": "trainIntegrityManager.speedIn",
   "description": "Train speed used to determine the stationary condition."
  },
  {
   "name": "speedToMa",
   "source": "speedSensor.speedOut",
   "target": "movementAuthorityManager.speedIn",
   "description": "Train speed used for the stop-feasibility check."
  },
  {
   "name": "failureDisplay",
   "source": "trainSupervisionFailureMonitor.failureDisplayOut",
   "target": "driverMachineInterface.displayIn",
   "description": "Failure occurrence displayed to the driver."
  }
 ],
 "allocations": [
  {
   "requirement_id": "4.9.5.1",
   "components": [
    "trainIntegrityManager"
   ],
   "rationale": "Integrity status from the external detection system is forwarded to the RBC by the integrity manager."
  },
  {
   "requirement_id": "4.9.5.4",
   "components": [
    "trainIntegrityManager"
   ],
   "rationale": "Manual confirmation is accepted and gated by the stationary-speed condition within the integrity manager."
  },
  {
   "requirement_id": "4.9.9.1",
   "components": [
    "trainDataReporter"
   ],
   "rationale": "Train data is sent after driver confirmation or on RBC area entry, both events being inputs to the data reporter."
  },
  {
   "requirement_id": "4.9.10.1",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "Co-operative revocation of an issued Movement Authority is handled by the MA manager in dialogue with the RBC."
  },
  {
   "requirement_id": "4.9.10.2",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "The MA manager receives the RBC-proposed new target location as the revocation target."
  },
  {
   "requirement_id": "4.9.10.3",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "The on-board check of the proposed target is performed by the MA manager using speed and braking estimate."
  },
  {
   "requirement_id": "4.9.10.4",
   "components": [
    "movementAuthorityManager"
   ],
   "rationale": "On infeasibility the MA manager rejects the request and retains the active target location."
  },
  {
   "requirement_id": "4.9.12.1",
   "components": [
    "rbcHandoverController"
   ],
   "rationale": "Automatic RBC-to-RBC transition without driver intervention is the responsibility of the handover controller."
  },
  {
   "requirement_id": "4.9.12.2",
   "components": [
    "radioChannelManager"
   ],
   "rationale": "Spacing and speed performance during handover with two radios depends on radio channel management."
  },
  {
   "requirement_id": "4.9.12.3",
   "components": [
    "radioChannelManager"
   ],
   "rationale": "Single-radio handover operation, with possible penalty, is governed by radio channel management."
  },
  {
   "requirement_id": "5.2.1.1",
   "components": [
    "trainSupervisionFailureMonitor"
   ],
   "rationale": "The failure monitor detects supervision-compromising failures and commands immediate braking."
  },
  {
   "requirement_id": "5.2.1.2a",
   "components": [
    "driverMachineInterface"
   ],
   "rationale": "The failure occurrence is displayed by the DMI, receiving the display message from the failure monitor."
  },
  {
   "requirement_id": "5.2.1.2c",
   "components": [
    "trainSupervisionFailureMonitor"
   ],
   "rationale": "The failure monitor determines the performance restriction and passes it to the radio for transmission to the RBC."
  }
 ],
 "verifications": [
  {
   "name": "integrityReportingTest",
   "requirement_ids": [
    "4.9.5.1"
   ],
   "method": "test",
   "description": "Inject an integrity status from the external detection system and verify it is transmitted to the RBC."
  },
  {
   "name": "stationaryConfirmationTest",
   "requirement_ids": [
    "4.9.5.4"
   ],
   "method": "test",
   "description": "Attempt driver integrity confirmation at speeds above and at zero; verify it is accepted only when stationary."
  },
  {
   "name": "trainDataTriggerDemonstration",
   "requirement_ids": [
    "4.9.9.1"
   ],
   "method": "demonstration",
   "description": "Demonstrate train data transmission after driver confirmation and on RBC area entry."
  },
  {
   "name": "revocationCooperativeTest",
   "requirement_ids": [
    "4.9.10.1"
   ],
   "method": "test",
   "description": "Verify a previously issued Movement Authority is revoked through RBC-train exchange."
  },
  {
   "name": "revocationNewTargetTest",
   "requirement_ids": [
    "4.9.10.2"
   ],
   "method": "test",
   "description": "Verify the revocation proceeds to a new target location proposed by the RBC."
  },
  {
   "name": "targetAcceptanceAnalysis",
   "requirement_ids": [
    "4.9.10.3"
   ],
   "method": "analysis",
   "description": "Analyse the stop-feasibility check logic against braking model and speed inputs."
  },
  {
   "name": "targetRejectionTest",
   "requirement_ids": [
    "4.9.10.4"
   ],
   "method": "test",
   "description": "Propose an infeasible target and verify rejection with the old target retained."
  },
  {
   "name": "automaticHandoverDemonstration",
   "requirement_ids": [
    "4.9.12.1"
   ],
   "method": "demonstration",
   "description": "Demonstrate RBC-to-RBC transition across area boundaries with no driver action."
  },
  {
   "name": "twoRadioPerformanceAnalysis",
   "requirement_ids": [
    "4.9.12.2"
   ],
   "method": "analysis",
   "description": "Verify with two operational radios that handover causes no change in spacing or speed."
  },
  {
   "name": "singleRadioHandoverTest",
   "requirement_ids": [
    "4.9.12.3"
   ],
   "method": "test",
   "description": "Verify with one operational radio that handover completes successfully, accepting any penalty."
  },
  {
   "name": "failureBrakeAnalysis",
   "requirement_ids": [
    "5.2.1.1"
   ],
   "method": "analysis",
   "description": "FMEA-based analysis that supervision-compromising failures lead to immediate brake command."
  },
  {
   "name": "failureDisplayInspection",
   "requirement_ids": [
    "5.2.1.2a"
   ],
   "method": "inspection",
   "description": "Inspect the DMI to confirm failure occurrences are displayed."
  },
  {
   "name": "restrictionTransmissionTest",
   "requirement_ids": [
    "5.2.1.2c"
   ],
   "method": "test",
   "description": "Inject a failure and verify the performance restriction is transmitted to the RBC where communication is available."
  }
 ],
 "assumptions": [
  "Train integrity detection is performed by an external system whose output is a discrete integrity status; the system does not detect integrity itself.",
  "Stationary is defined as train speed at or below a threshold of 0 km/h, read from an external speed sensor.",
  "The external braking estimate supplied by the BrakeSystem is sufficient for the on-board stop-feasibility check.",
  "Trainborne failure detection is internal to TrainSupervisionFailureMonitor (self-diagnosis) and is not modelled as a separate component or external input.",
  "The RBC-to-train radio link is a single logical RbcRadioInterface; radio hardware and protocol details are outside this logical architecture.",
  "Operational radio count is provided by the radio channel manager's own health status.",
  "Performance restriction transmission is best-effort and is conditional on radio availability, consistent with 'where possible'.",
  "DriverConfirmation fans out from the DMI to both the integrity manager and the train data reporter; this is a logical data flow, not a sequencing commitment.",
  "Handover-triggered train data transmission uses the same radio uplink as other RBC-bound messages; prioritisation is not specified.",
  "No separate component is introduced for the ETCS root; all components are parts of the on-board equipment as described in the system description."
 ]
}

Model requirements:
- One `requirement <'ID'> name { doc /* original text */ ... }` usage per requirement listed above, using
  exactly these IDs (no additions, no omissions).
- Part definitions, part usages, ports, items, connections/interfaces and attributes from the architecture.
- One `satisfy <requirement> by <system>.<part>;` statement for every allocation in the architecture.
- Verification cases (`verification ... { subject ...; objective { verify <requirement>; } }`) covering
  every requirement according to the architecture's verification entries.
- Measurable constraints from the requirements as attributes / `require constraint` where the subject
  attribute exists. Do not invent values that are not in the requirements.

Return ONLY the SysML v2 model in a single ```sysml code block.

