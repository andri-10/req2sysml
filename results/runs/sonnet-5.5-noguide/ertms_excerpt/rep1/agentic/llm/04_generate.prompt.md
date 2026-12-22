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
  "normalized_text": "The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.5.4",
  "original_text": "The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.",
  "normalized_text": "The ETCS shall allow the driver to manually confirm the train integrity to the RBC, and the confirmation shall require the train to be stationary.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.9.1",
  "original_text": "The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area",
  "normalized_text": "The on-board equipment shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.1",
  "original_text": "It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.",
  "normalized_text": "The ETCS shall allow a Movement Authority that has already been issued to a train to be revoked in a co-operative way between the RBC and the train.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.2",
  "original_text": "The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.",
  "normalized_text": "The ETCS shall allow the co-operative revocation of the Movement Authority to a new target location proposed by the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.10.3",
  "original_text": "The new target location shall be checked for acceptance by the on board.",
  "normalized_text": "The on-board equipment shall check the new target location for acceptance.",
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
  "normalized_text": "The train shall be able to automatically pass from one RBC area to another without driver intervention.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "4.9.12.2",
  "original_text": "If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).",
  "normalized_text": "If the train is equipped with two operational radios, the system shall incur no performance penalty in train spacing and train speed as a result of a transition from one RBC to another.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "4.9.12.3",
  "original_text": "If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.",
  "normalized_text": "If the train is equipped with only one operational radio, the system shall still allow the train to pass from one RBC to another, although a performance penalty may result.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "5.2.1.1",
  "original_text": "If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "normalized_text": "If failures of the trainborne equipment compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "5.2.1.2a",
  "original_text": "The occurrence of a failure shall be displayed on the DMI.",
  "normalized_text": "The ETCS shall display the occurrence of a failure on the DMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "5.2.1.2c",
  "original_text": "In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.",
  "normalized_text": "In ETCS with RBC, the ETCS trainborne equipment shall, if possible, transmit the restriction on performance to the RBC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "EtcsRbcSupervisionSystem",
 "description": "Logical architecture of the ETCS on-board and trackside (RBC) functions covering train integrity reporting, train data transmission, co-operative Movement Authority revocation, RBC-to-RBC handover, and trainborne failure reaction. The on-board side comprises an on-board supervisor (safety logic, MA handling, failure reaction), a train integrity interface, a DMI, a radio communication unit and a brake interface. The trackside side comprises the RBC, which exchanges messages with the on-board over the radio link. The architecture is minimal and includes only components needed by the requirements.",
 "boundary": [
  "Inside: OnboardSupervisor (EVC logic), TrainIntegrityInterface, OnboardRadioUnit, DmiUnit, BrakeInterface, RbcServer",
  "Outside (external): Driver, external train integrity monitoring system (non-ETCS), train brake system, neighbouring (next) RBC",
  "Radio network is treated as part of the communication channel between OnboardRadioUnit and RbcServer, not modelled in detail"
 ],
 "components": [
  {
   "name": "OnboardSupervisor",
   "usage_name": "onboardSupervisor",
   "description": "Core on-board logic: collects integrity and train data, builds messages for the RBC, evaluates proposed MA target locations, orchestrates RBC handover, monitors trainborne failures, commands brake and reports performance restrictions.",
   "ports": [
    {
     "name": "integrityIn",
     "port_type": "IntegrityPort",
     "direction": "in",
     "items": [
      "TrainIntegrityStatus"
     ]
    },
    {
     "name": "dmiPort",
     "port_type": "DmiPort",
     "direction": "inout",
     "items": [
      "DriverInput",
      "DisplayInfo",
      "FailureIndication"
     ]
    },
    {
     "name": "radioPort",
     "port_type": "RadioMessagePort",
     "direction": "inout",
     "items": [
      "OnboardToTracksideMessage",
      "TracksideToOnboardMessage"
     ]
    },
    {
     "name": "brakePort",
     "port_type": "BrakeCommandPort",
     "direction": "out",
     "items": [
      "EmergencyBrakeCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "trainStationary",
     "type": "Boolean",
     "source_requirement": "4.9.5.4"
    },
    {
     "name": "canStopAtProposedTarget",
     "type": "Boolean",
     "source_requirement": "4.9.10.4"
    },
    {
     "name": "operationalRadioCount",
     "type": "Integer",
     "source_requirement": "4.9.12.2"
    }
   ],
   "external": false
  },
  {
   "name": "TrainIntegrityInterface",
   "usage_name": "trainIntegrityInterface",
   "description": "Receives train integrity information from an external (non-ETCS) system and forwards it to the supervisor.",
   "ports": [
    {
     "name": "externalIntegrityIn",
     "port_type": "IntegrityPort",
     "direction": "in",
     "items": [
      "TrainIntegrityStatus"
     ]
    },
    {
     "name": "integrityOut",
     "port_type": "IntegrityPort",
     "direction": "out",
     "items": [
      "TrainIntegrityStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "OnboardRadioUnit",
   "usage_name": "onboardRadioUnit",
   "description": "Provides radio communication with RBCs; supports one or two operational radios to enable seamless RBC handover.",
   "ports": [
    {
     "name": "supervisorPort",
     "port_type": "RadioMessagePort",
     "direction": "inout",
     "items": [
      "OnboardToTracksideMessage",
      "TracksideToOnboardMessage"
     ]
    },
    {
     "name": "trackPort",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "OnboardToTracksideMessage",
      "TracksideToOnboardMessage"
     ]
    }
   ],
   "attributes": [
    {
     "name": "numberOfRadios",
     "type": "Integer",
     "source_requirement": "4.9.12.3"
    }
   ],
   "external": false
  },
  {
   "name": "DmiUnit",
   "usage_name": "dmiUnit",
   "description": "Driver-machine interface: captures driver confirmations (integrity, train data) and displays failure occurrences.",
   "ports": [
    {
     "name": "supervisorPort",
     "port_type": "DmiPort",
     "direction": "inout",
     "items": [
      "DriverInput",
      "DisplayInfo",
      "FailureIndication"
     ]
    },
    {
     "name": "driverPort",
     "port_type": "DriverInterfacePort",
     "direction": "inout",
     "items": [
      "DriverInput",
      "DisplayInfo"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BrakeInterface",
   "usage_name": "brakeInterface",
   "description": "Relays brake commands from the supervisor to the train brake system.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "BrakeCommandPort",
     "direction": "in",
     "items": [
      "EmergencyBrakeCommand"
     ]
    },
    {
     "name": "trainBrakeOut",
     "port_type": "BrakeCommandPort",
     "direction": "out",
     "items": [
      "EmergencyBrakeCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RbcServer",
   "usage_name": "rbcServer",
   "description": "Trackside Radio Block Centre: receives integrity, train data and performance restrictions; issues and co-operatively revokes Movement Authorities; hands over trains to the next RBC.",
   "ports": [
    {
     "name": "radioLink",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "OnboardToTracksideMessage",
      "TracksideToOnboardMessage"
     ]
    },
    {
     "name": "neighbourRbcPort",
     "port_type": "RbcHandoverPort",
     "direction": "inout",
     "items": [
      "HandoverMessage"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Train driver (external actor).",
   "ports": [
    {
     "name": "dmiPort",
     "port_type": "DriverInterfacePort",
     "direction": "inout",
     "items": [
      "DriverInput",
      "DisplayInfo"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ExternalIntegritySystem",
   "usage_name": "externalIntegritySystem",
   "description": "Non-ETCS train integrity monitoring system (external).",
   "ports": [
    {
     "name": "integrityOut",
     "port_type": "IntegrityPort",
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
   "name": "TrainBrakeSystem",
   "usage_name": "trainBrakeSystem",
   "description": "Train brake equipment (external).",
   "ports": [
    {
     "name": "brakeIn",
     "port_type": "BrakeCommandPort",
     "direction": "in",
     "items": [
      "EmergencyBrakeCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "NeighbourRbc",
   "usage_name": "neighbourRbc",
   "description": "Adjacent RBC involved in handover (external).",
   "ports": [
    {
     "name": "handoverPort",
     "port_type": "RbcHandoverPort",
     "direction": "inout",
     "items": [
      "HandoverMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "IntegrityPort",
  "DmiPort",
  "DriverInterfacePort",
  "RadioMessagePort",
  "RadioLinkPort",
  "BrakeCommandPort",
  "RbcHandoverPort"
 ],
 "interfaces": [
  "IntegrityInterface",
  "DmiInterface",
  "DriverInterface",
  "RadioMessageInterface",
  "RadioLinkInterface",
  "BrakeInterface",
  "RbcHandoverInterface"
 ],
 "connections": [
  {
   "name": "externalIntegrityToInterface",
   "source": "externalIntegritySystem.integrityOut",
   "target": "trainIntegrityInterface.externalIntegrityIn",
   "interface": "IntegrityInterface",
   "description": "External integrity info enters ETCS."
  },
  {
   "name": "integrityToSupervisor",
   "source": "trainIntegrityInterface.integrityOut",
   "target": "onboardSupervisor.integrityIn",
   "interface": "IntegrityInterface",
   "description": "Integrity forwarded to supervisor."
  },
  {
   "name": "supervisorToDmi",
   "source": "onboardSupervisor.dmiPort",
   "target": "dmiUnit.supervisorPort",
   "interface": "DmiInterface",
   "description": "Driver inputs and failure displays."
  },
  {
   "name": "driverToDmi",
   "source": "driver.dmiPort",
   "target": "dmiUnit.driverPort",
   "interface": "DriverInterface",
   "description": "Driver interaction."
  },
  {
   "name": "supervisorToRadio",
   "source": "onboardSupervisor.radioPort",
   "target": "onboardRadioUnit.supervisorPort",
   "interface": "RadioMessageInterface",
   "description": "Messages to/from trackside."
  },
  {
   "name": "radioToRbc",
   "source": "onboardRadioUnit.trackPort",
   "target": "rbcServer.radioLink",
   "interface": "RadioLinkInterface",
   "description": "Radio link between train and RBC."
  },
  {
   "name": "supervisorToBrakeInterface",
   "source": "onboardSupervisor.brakePort",
   "target": "brakeInterface.commandIn",
   "interface": "BrakeInterface",
   "description": "Brake command."
  },
  {
   "name": "brakeInterfaceToTrainBrake",
   "source": "brakeInterface.trainBrakeOut",
   "target": "trainBrakeSystem.brakeIn",
   "interface": "BrakeInterface",
   "description": "Brake command to train."
  },
  {
   "name": "rbcToNeighbourRbc",
   "source": "rbcServer.neighbourRbcPort",
   "target": "neighbourRbc.handoverPort",
   "interface": "RbcHandoverInterface",
   "description": "RBC-RBC handover coordination."
  }
 ],
 "allocations": [
  {
   "requirement_id": "4.9.5.1",
   "components": [
    "trainIntegrityInterface"
   ],
   "rationale": "Interface receives integrity from an external system for transmission to trackside."
  },
  {
   "requirement_id": "4.9.5.4",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "Supervisor handles driver confirmation, enforces standstill condition and sends to RBC."
  },
  {
   "requirement_id": "4.9.9.1",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "Supervisor decides when to send train data (driver confirmation or RBC area entry)."
  },
  {
   "requirement_id": "4.9.10.1",
   "components": [
    "rbcServer"
   ],
   "rationale": "RBC initiates co-operative MA revocation."
  },
  {
   "requirement_id": "4.9.10.2",
   "components": [
    "rbcServer"
   ],
   "rationale": "RBC proposes a new target location."
  },
  {
   "requirement_id": "4.9.10.3",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "On-board checks proposed target for acceptance."
  },
  {
   "requirement_id": "4.9.10.4",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "On-board rejects request and keeps old target."
  },
  {
   "requirement_id": "4.9.12.1",
   "components": [
    "rbcServer"
   ],
   "rationale": "RBC-to-RBC handover coordinated without driver action."
  },
  {
   "requirement_id": "4.9.12.2",
   "components": [
    "onboardRadioUnit"
   ],
   "rationale": "Two radios enable seamless transition without penalty."
  },
  {
   "requirement_id": "4.9.12.3",
   "components": [
    "onboardRadioUnit"
   ],
   "rationale": "Single radio still permits handover with possible penalty."
  },
  {
   "requirement_id": "5.2.1.1",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "Supervisor detects safety-relevant failure and commands brake via BrakeInterface."
  },
  {
   "requirement_id": "5.2.1.2a",
   "components": [
    "dmiUnit"
   ],
   "rationale": "DMI displays failure occurrence."
  },
  {
   "requirement_id": "5.2.1.2c",
   "components": [
    "onboardSupervisor"
   ],
   "rationale": "Supervisor transmits performance restriction to RBC when possible."
  }
 ],
 "verifications": [
  {
   "name": "externalIntegrityForwardingTest",
   "requirement_ids": [
    "4.9.5.1"
   ],
   "method": "test",
   "description": "Inject external integrity status and verify it reaches the RBC."
  },
  {
   "name": "manualIntegrityConfirmationTest",
   "requirement_ids": [
    "4.9.5.4"
   ],
   "method": "test",
   "description": "Confirm integrity at standstill (accepted) and while moving (rejected)."
  },
  {
   "name": "trainDataSendingTest",
   "requirement_ids": [
    "4.9.9.1"
   ],
   "method": "test",
   "description": "Verify train data sent after driver confirmation and upon RBC area entry."
  },
  {
   "name": "maRevocationTest",
   "requirement_ids": [
    "4.9.10.1",
    "4.9.10.2",
    "4.9.10.3",
    "4.9.10.4"
   ],
   "method": "test",
   "description": "RBC proposes new target; verify acceptance when stoppable and rejection with old target retained otherwise."
  },
  {
   "name": "rbcHandoverTest",
   "requirement_ids": [
    "4.9.12.1"
   ],
   "method": "demonstration",
   "description": "Cross an RBC boundary and verify no driver intervention."
  },
  {
   "name": "handoverPerformanceAnalysis",
   "requirement_ids": [
    "4.9.12.2",
    "4.9.12.3"
   ],
   "method": "analysis",
   "description": "Analyse spacing/speed impact of handover with two radios versus one radio."
  },
  {
   "name": "failureBrakeTest",
   "requirement_ids": [
    "5.2.1.1"
   ],
   "method": "test",
   "description": "Inject safety-relevant failure and verify immediate brake command and stop."
  },
  {
   "name": "failureDisplayTest",
   "requirement_ids": [
    "5.2.1.2a"
   ],
   "method": "test",
   "description": "Inject failure and verify DMI indication."
  },
  {
   "name": "performanceRestrictionReportTest",
   "requirement_ids": [
    "5.2.1.2c"
   ],
   "method": "test",
   "description": "Inject degraded-performance failure and verify report to the RBC."
  }
 ],
 "assumptions": [
  "The RBC is included in the system boundary because requirements address RBC behaviour (MA revocation, handover).",
  "OnboardSupervisor represents the European Vital Computer logic; no further decomposition is made.",
  "Radio network is abstracted as a direct link between OnboardRadioUnit and RbcServer.",
  "Requirement 4.9.12.1 is allocated to RbcServer, assuming handover is coordinated trackside and the on-board participates via the supervisor and radio unit.",
  "Performance requirements 4.9.12.2 and 4.9.12.3 are realised by the radio unit's capability of one or two radios.",
  "Failure detection is performed inside OnboardSupervisor, with no separate diagnostics component.",
  "Emergency brake is the brake command used to bring the train to a stop under 5.2.1.1.",
  "The interface name BrakeInterface is used for the interface def and the component BrakeInterface shares it; implementers should rename one to avoid clashes (e.g., BrakeCommandInterface).",
  "Radio message items are generic; specific ETCS packet/message content is not modelled.",
  "[consistency] component brakeInterface satisfies no requirement (possibly unnecessary)"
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

