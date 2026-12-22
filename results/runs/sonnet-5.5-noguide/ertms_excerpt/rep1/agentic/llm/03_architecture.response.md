```json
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
      "name": "OnboardSupervisor", "usage_name": "onboardSupervisor",
      "description": "Core on-board logic: collects integrity and train data, builds messages for the RBC, evaluates proposed MA target locations, orchestrates RBC handover, monitors trainborne failures, commands brake and reports performance restrictions.",
      "parent": null,
      "ports": [
        {"name": "integrityIn", "port_type": "IntegrityPort", "direction": "in", "items": ["TrainIntegrityStatus"]},
        {"name": "dmiPort", "port_type": "DmiPort", "direction": "inout", "items": ["DriverInput", "DisplayInfo", "FailureIndication"]},
        {"name": "radioPort", "port_type": "RadioMessagePort", "direction": "inout", "items": ["OnboardToTracksideMessage", "TracksideToOnboardMessage"]},
        {"name": "brakePort", "port_type": "BrakeCommandPort", "direction": "out", "items": ["EmergencyBrakeCommand"]}
      ],
      "attributes": [
        {"name": "trainStationary", "type": "Boolean", "value": null, "unit": null, "source_requirement": "4.9.5.4"},
        {"name": "canStopAtProposedTarget", "type": "Boolean", "value": null, "unit": null, "source_requirement": "4.9.10.4"},
        {"name": "operationalRadioCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "4.9.12.2"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "TrainIntegrityInterface", "usage_name": "trainIntegrityInterface",
      "description": "Receives train integrity information from an external (non-ETCS) system and forwards it to the supervisor.",
      "parent": null,
      "ports": [
        {"name": "externalIntegrityIn", "port_type": "IntegrityPort", "direction": "in", "items": ["TrainIntegrityStatus"]},
        {"name": "integrityOut", "port_type": "IntegrityPort", "direction": "out", "items": ["TrainIntegrityStatus"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "OnboardRadioUnit", "usage_name": "onboardRadioUnit",
      "description": "Provides radio communication with RBCs; supports one or two operational radios to enable seamless RBC handover.",
      "parent": null,
      "ports": [
        {"name": "supervisorPort", "port_type": "RadioMessagePort", "direction": "inout", "items": ["OnboardToTracksideMessage", "TracksideToOnboardMessage"]},
        {"name": "trackPort", "port_type": "RadioLinkPort", "direction": "inout", "items": ["OnboardToTracksideMessage", "TracksideToOnboardMessage"]}
      ],
      "attributes": [
        {"name": "numberOfRadios", "type": "Integer", "value": null, "unit": null, "source_requirement": "4.9.12.3"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "DmiUnit", "usage_name": "dmiUnit",
      "description": "Driver-machine interface: captures driver confirmations (integrity, train data) and displays failure occurrences.",
      "parent": null,
      "ports": [
        {"name": "supervisorPort", "port_type": "DmiPort", "direction": "inout", "items": ["DriverInput", "DisplayInfo", "FailureIndication"]},
        {"name": "driverPort", "port_type": "DriverInterfacePort", "direction": "inout", "items": ["DriverInput", "DisplayInfo"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "BrakeInterface", "usage_name": "brakeInterface",
      "description": "Relays brake commands from the supervisor to the train brake system.",
      "parent": null,
      "ports": [
        {"name": "commandIn", "port_type": "BrakeCommandPort", "direction": "in", "items": ["EmergencyBrakeCommand"]},
        {"name": "trainBrakeOut", "port_type": "BrakeCommandPort", "direction": "out", "items": ["EmergencyBrakeCommand"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "RbcServer", "usage_name": "rbcServer",
      "description": "Trackside Radio Block Centre: receives integrity, train data and performance restrictions; issues and co-operatively revokes Movement Authorities; hands over trains to the next RBC.",
      "parent": null,
      "ports": [
        {"name": "radioLink", "port_type": "RadioLinkPort", "direction": "inout", "items": ["OnboardToTracksideMessage", "TracksideToOnboardMessage"]},
        {"name": "neighbourRbcPort", "port_type": "RbcHandoverPort", "direction": "inout", "items": ["HandoverMessage"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "Driver", "usage_name": "driver",
      "description": "Train driver (external actor).",
      "parent": null,
      "ports": [{"name": "dmiPort", "port_type": "DriverInterfacePort", "direction": "inout", "items": ["DriverInput", "DisplayInfo"]}],
      "attributes": [], "multiplicity": null, "external": true
    },
    {
      "name": "ExternalIntegritySystem", "usage_name": "externalIntegritySystem",
      "description": "Non-ETCS train integrity monitoring system (external).",
      "parent": null,
      "ports": [{"name": "integrityOut", "port_type": "IntegrityPort", "direction": "out", "items": ["TrainIntegrityStatus"]}],
      "attributes": [], "multiplicity": null, "external": true
    },
    {
      "name": "TrainBrakeSystem", "usage_name": "trainBrakeSystem",
      "description": "Train brake equipment (external).",
      "parent": null,
      "ports": [{"name": "brakeIn", "port_type": "BrakeCommandPort", "direction": "in", "items": ["EmergencyBrakeCommand"]}],
      "attributes": [], "multiplicity": null, "external": true
    },
    {
      "name": "NeighbourRbc", "usage_name": "neighbourRbc",
      "description": "Adjacent RBC involved in handover (external).",
      "parent": null,
      "ports": [{"name": "handoverPort", "port_type": "RbcHandoverPort", "direction": "inout", "items": ["HandoverMessage"]}],
      "attributes": [], "multiplicity": null, "external": true
    }
  ],
  "port_types": ["IntegrityPort", "DmiPort", "DriverInterfacePort", "RadioMessagePort", "RadioLinkPort", "BrakeCommandPort", "RbcHandoverPort"],
  "interfaces": ["IntegrityInterface", "DmiInterface", "DriverInterface", "RadioMessageInterface", "RadioLinkInterface", "BrakeInterface", "RbcHandoverInterface"],
  "connections": [
    {"name": "externalIntegrityToInterface", "source": "externalIntegritySystem.integrityOut", "target": "trainIntegrityInterface.externalIntegrityIn", "interface": "IntegrityInterface", "description": "External integrity info enters ETCS."},
    {"name": "integrityToSupervisor", "source": "trainIntegrityInterface.integrityOut", "target": "onboardSupervisor.integrityIn", "interface": "IntegrityInterface", "description": "Integrity forwarded to supervisor."},
    {"name": "supervisorToDmi", "source": "onboardSupervisor.dmiPort", "target": "dmiUnit.supervisorPort", "interface": "DmiInterface", "description": "Driver inputs and failure displays."},
    {"name": "driverToDmi", "source": "driver.dmiPort", "target": "dmiUnit.driverPort", "interface": "DriverInterface", "description": "Driver interaction."},
    {"name": "supervisorToRadio", "source": "onboardSupervisor.radioPort", "target": "onboardRadioUnit.supervisorPort", "interface": "RadioMessageInterface", "description": "Messages to/from trackside."},
    {"name": "radioToRbc", "source": "onboardRadioUnit.trackPort", "target": "rbcServer.radioLink", "interface": "RadioLinkInterface", "description": "Radio link between train and RBC."},
    {"name": "supervisorToBrakeInterface", "source": "onboardSupervisor.brakePort", "target": "brakeInterface.commandIn", "interface": "BrakeInterface", "description": "Brake command."},
    {"name": "brakeInterfaceToTrainBrake", "source": "brakeInterface.trainBrakeOut", "target": "trainBrakeSystem.brakeIn", "interface": "BrakeInterface", "description": "Brake command to train."},
    {"name": "rbcToNeighbourRbc", "source": "rbcServer.neighbourRbcPort", "target": "neighbourRbc.handoverPort", "interface": "RbcHandoverInterface", "description": "RBC-RBC handover coordination."}
  ],
  "allocations": [
    {"requirement_id": "4.9.5.1", "components": ["trainIntegrityInterface"], "rationale": "Interface receives integrity from an external system for transmission to trackside."},
    {"requirement_id": "4.9.5.4", "components": ["onboardSupervisor"], "rationale": "Supervisor handles driver confirmation, enforces standstill condition and sends to RBC."},
    {"requirement_id": "4.9.9.1", "components": ["onboardSupervisor"], "rationale": "Supervisor decides when to send train data (driver confirmation or RBC area entry)."},
    {"requirement_id": "4.9.10.1", "components": ["rbcServer"], "rationale": "RBC initiates co-operative MA revocation."},
    {"requirement_id": "4.9.10.2", "components": ["rbcServer"], "rationale": "RBC proposes a new target location."},
    {"requirement_id": "4.9.10.3", "components": ["onboardSupervisor"], "rationale": "On-board checks proposed target for acceptance."},
    {"requirement_id": "4.9.10.4", "components": ["onboardSupervisor"], "rationale": "On-board rejects request and keeps old target."},
    {"requirement_id": "4.9.12.1", "components": ["rbcServer"], "rationale": "RBC-to-RBC handover coordinated without driver action."},
    {"requirement_id": "4.9.12.2", "components": ["onboardRadioUnit"], "rationale": "Two radios enable seamless transition without penalty."},
    {"requirement_id": "4.9.12.3", "components": ["onboardRadioUnit"], "rationale": "Single radio still permits handover with possible penalty."},
    {"requirement_id": "5.2.1.1", "components": ["onboardSupervisor"], "rationale": "Supervisor detects safety-relevant failure and commands brake via BrakeInterface."},
    {"requirement_id": "5.2.1.2a", "components": ["dmiUnit"], "rationale": "DMI displays failure occurrence."},
    {"requirement_id": "5.2.1.2c", "components": ["onboardSupervisor"], "rationale": "Supervisor transmits performance restriction to RBC when possible."}
  ],
  "verifications": [
    {"name": "externalIntegrityForwardingTest", "requirement_ids": ["4.9.5.1"], "method": "test", "description": "Inject external integrity status and verify it reaches the RBC."},
    {"name": "manualIntegrityConfirmationTest", "requirement_ids": ["4.9.5.4"], "method": "test", "description": "Confirm integrity at standstill (accepted) and while moving (rejected)."},
    {"name": "trainDataSendingTest", "requirement_ids": ["4.9.9.1"], "method": "test", "description": "Verify train data sent after driver confirmation and upon RBC area entry."},
    {"name": "maRevocationTest", "requirement_ids": ["4.9.10.1", "4.9.10.2", "4.9.10.3", "4.9.10.4"], "method": "test", "description": "RBC proposes new target; verify acceptance when stoppable and rejection with old target retained otherwise."},
    {"name": "rbcHandoverTest", "requirement_ids": ["4.9.12.1"], "method": "demonstration", "description": "Cross an RBC boundary and verify no driver intervention."},
    {"name": "handoverPerformanceAnalysis", "requirement_ids": ["4.9.12.2", "4.9.12.3"], "method": "analysis", "description": "Analyse spacing/speed impact of handover with two radios versus one radio."},
    {"name": "failureBrakeTest", "requirement_ids": ["5.2.1.1"], "method": "test", "description": "Inject safety-relevant failure and verify immediate brake command and stop."},
    {"name": "failureDisplayTest", "requirement_ids": ["5.2.1.2a"], "method": "test", "description": "Inject failure and verify DMI indication."},
    {"name": "performanceRestrictionReportTest", "requirement_ids": ["5.2.1.2c"], "method": "test", "description": "Inject degraded-performance failure and verify report to the RBC."}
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
    "Radio message items are generic; specific ETCS packet/message content is not modelled."
  ]
}
```