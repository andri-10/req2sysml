```json
{
  "system_name": "CircuitBoardAssemblyCell",
  "description": "The CircuitBoardAssemblyCell is a collaborative robotic cell that picks components from an external feeder, inserts them into circuit boards, verifies the result, and routes boards to an outfeed or a rejection station. A vision system measures each board's pose before insertion and inspects it afterwards for missing components. A safety controller monitors human presence and the emergency stop, and reduces robot speed or stops motion as required. An operator panel selects the product variant, and a cell controller coordinates the cycle, enforces the 45 s cycle-time budget, and reports good and rejected counts to the external MES after each shift. The cell is decomposed into a minimal set of logical components, each allocated to the requirements it realises.",
  "boundary": [
    "inside: CircuitBoardAssemblyCell, RobotManipulator, VisionSystem, SafetyController, BoardTransport, RejectionStation, OperatorPanel, CellController",
    "outside: ComponentFeeder (supplies components), OutfeedConveyor (receives good boards), ExternalMes (receives shift reports), Operator (selects variant via panel), EmergencyStopButton (physical input), PresenceSensor (human presence sensing), upstream board supply"
  ],
  "components": [
    {
      "name": "CircuitBoardAssemblyCell",
      "usage_name": "circuitBoardAssemblyCell",
      "description": "The system of interest: the complete assembly cell.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RobotManipulator",
      "usage_name": "robotManipulator",
      "description": "Collaborative robot that picks components from the feeder and inserts them into the board at the vision-determined pose, under speed and force limits.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "componentSupply", "port_type": "ComponentSupplyPort", "direction": "in", "items": ["Component"]},
        {"name": "boardPose", "port_type": "BoardPosePort", "direction": "in", "items": ["BoardPose"]},
        {"name": "motionCommand", "port_type": "MotionCommandPort", "direction": "in", "items": ["MotionCommand"]},
        {"name": "safetySignal", "port_type": "SafetySignalPort", "direction": "in", "items": ["SafetySignal"]},
        {"name": "boardHandoff", "port_type": "BoardTransferPort", "direction": "inout", "items": ["CircuitBoard"]}
      ],
      "attributes": [
        {"name": "collaborativeSpeedLimit", "type": "Real", "value": "250", "unit": "mm/s", "source_requirement": "RC-N1"},
        {"name": "placementAccuracy", "type": "Real", "value": "0.1", "unit": "mm", "source_requirement": "RC-N5"},
        {"name": "contactForceLimitStandard", "type": "String", "value": "ISO/TS 15066", "unit": null, "source_requirement": "RC-N3"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VisionSystem",
      "usage_name": "visionSystem",
      "description": "Determines the position and orientation of each board before insertion and inspects boards after insertion for missing components.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "boardPose", "port_type": "BoardPosePort", "direction": "out", "items": ["BoardPose"]},
        {"name": "inspectionResult", "port_type": "InspectionResultPort", "direction": "out", "items": ["InspectionResult"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyController",
      "usage_name": "safetyController",
      "description": "Monitors human presence in the collaborative zone and the emergency stop input, and commands speed reduction or stop of robot motion.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "emergencyStopInput", "port_type": "SafetySignalPort", "direction": "in", "items": ["SafetySignal"]},
        {"name": "personPresence", "port_type": "SafetySignalPort", "direction": "in", "items": ["SafetySignal"]},
        {"name": "safetySignal", "port_type": "SafetySignalPort", "direction": "out", "items": ["SafetySignal"]}
      ],
      "attributes": [
        {"name": "emergencyStopResponseTime", "type": "DurationValue", "value": "500", "unit": "ms", "source_requirement": "RC-N2"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BoardTransport",
      "usage_name": "boardTransport",
      "description": "Moves boards within the cell to the robot work position, to the outfeed conveyor, and to the rejection station.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "transportCommand", "port_type": "MotionCommandPort", "direction": "in", "items": ["MotionCommand"]},
        {"name": "boardHandoff", "port_type": "BoardTransferPort", "direction": "inout", "items": ["CircuitBoard"]},
        {"name": "finishedBoardOut", "port_type": "BoardTransferPort", "direction": "out", "items": ["CircuitBoard"]},
        {"name": "rejectBoardOut", "port_type": "BoardTransferPort", "direction": "out", "items": ["CircuitBoard"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RejectionStation",
      "usage_name": "rejectionStation",
      "description": "Receives boards diverted by the inspection result and holds boards with a missing component out of the good flow.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "inspectionResult", "port_type": "InspectionResultPort", "direction": "in", "items": ["InspectionResult"]},
        {"name": "rejectedBoardIn", "port_type": "BoardTransferPort", "direction": "in", "items": ["CircuitBoard"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OperatorPanel",
      "usage_name": "operatorPanel",
      "description": "Human-machine interface where the operator selects the product variant.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "variantSelection", "port_type": "VariantSelectionPort", "direction": "out", "items": ["VariantSelection"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CellController",
      "usage_name": "cellController",
      "description": "Coordinates the assembly sequence, applies the selected variant, enforces the cycle-time budget, and accumulates and reports good and rejected board counts to the MES.",
      "parent": "circuitBoardAssemblyCell",
      "ports": [
        {"name": "variantSelection", "port_type": "VariantSelectionPort", "direction": "in", "items": ["VariantSelection"]},
        {"name": "inspectionResult", "port_type": "InspectionResultPort", "direction": "in", "items": ["InspectionResult"]},
        {"name": "motionCommand", "port_type": "MotionCommandPort", "direction": "out", "items": ["MotionCommand"]},
        {"name": "transportCommand", "port_type": "MotionCommandPort", "direction": "out", "items": ["MotionCommand"]},
        {"name": "productionReport", "port_type": "ProductionReportPort", "direction": "out", "items": ["ProductionReport"]}
      ],
      "attributes": [
        {"name": "cycleTimeLimit", "type": "DurationValue", "value": "45", "unit": "s", "source_requirement": "RC-N4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ComponentFeeder",
      "usage_name": "componentFeeder",
      "description": "External source of components picked by the robot.",
      "parent": null,
      "ports": [
        {"name": "componentSupply", "port_type": "ComponentSupplyPort", "direction": "out", "items": ["Component"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "OutfeedConveyor",
      "usage_name": "outfeedConveyor",
      "description": "External conveyor that receives finished, good boards.",
      "parent": null,
      "ports": [
        {"name": "finishedBoardIn", "port_type": "BoardTransferPort", "direction": "in", "items": ["CircuitBoard"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ExternalMes",
      "usage_name": "externalMes",
      "description": "External manufacturing execution system receiving shift production reports.",
      "parent": null,
      "ports": [
        {"name": "productionReportIn", "port_type": "ProductionReportPort", "direction": "in", "items": ["ProductionReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Operator",
      "usage_name": "operator",
      "description": "Human who selects the product variant on the operator panel.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "EmergencyStopButton",
      "usage_name": "emergencyStopButton",
      "description": "Physical emergency stop input to the safety controller.",
      "parent": null,
      "ports": [
        {"name": "estopSignal", "port_type": "SafetySignalPort", "direction": "out", "items": ["SafetySignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PresenceSensor",
      "usage_name": "presenceSensor",
      "description": "External sensing device that detects a person entering the collaborative zone.",
      "parent": null,
      "ports": [
        {"name": "presenceSignal", "port_type": "SafetySignalPort", "direction": "out", "items": ["SafetySignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "BoardTransferPort",
    "ComponentSupplyPort",
    "BoardPosePort",
    "SafetySignalPort",
    "MotionCommandPort",
    "VariantSelectionPort",
    "InspectionResultPort",
    "ProductionReportPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "componentFeedToRobot", "source": "componentFeeder.componentSupply", "target": "robotManipulator.componentSupply", "interface": null, "description": "Components supplied from feeder to robot pick point."},
    {"name": "boardPoseToRobot", "source": "visionSystem.boardPose", "target": "robotManipulator.boardPose", "interface": null, "description": "Board position and orientation used to correct insertion."},
    {"name": "motionCommandToRobot", "source": "cellController.motionCommand", "target": "robotManipulator.motionCommand", "interface": null, "description": "Sequence commands for pick and insert motions."},
    {"name": "transportCommandToBoardTransport", "source": "cellController.transportCommand", "target": "boardTransport.transportCommand", "interface": null, "description": "Board movement commands."},
    {"name": "boardHandoffToRobot", "source": "boardTransport.boardHandoff", "target": "robotManipulator.boardHandoff", "interface": null, "description": "Board transfer between transport and robot work position."},
    {"name": "finishedBoardToOutfeed", "source": "boardTransport.finishedBoardOut", "target": "outfeedConveyor.finishedBoardIn", "interface": null, "description": "Good boards transported to the outfeed conveyor."},
    {"name": "rejectedBoardToStation", "source": "boardTransport.rejectBoardOut", "target": "rejectionStation.rejectedBoardIn", "interface": null, "description": "Boards with missing components routed to the rejection station."},
    {"name": "inspectionToRejection", "source": "visionSystem.inspectionResult", "target": "rejectionStation.inspectionResult", "interface": null, "description": "Post-insertion inspection result that triggers rejection."},
    {"name": "inspectionToController", "source": "visionSystem.inspectionResult", "target": "cellController.inspectionResult", "interface": null, "description": "Inspection result used for good and rejected counting."},
    {"name": "variantSelectionToController", "source": "operatorPanel.variantSelection", "target": "cellController.variantSelection", "interface": null, "description": "Operator-selected product variant."},
    {"name": "estopToSafety", "source": "emergencyStopButton.estopSignal", "target": "safetyController.emergencyStopInput", "interface": null, "description": "Emergency stop activation."},
    {"name": "presenceToSafety", "source": "presenceSensor.presenceSignal", "target": "safetyController.personPresence", "interface": null, "description": "Person detected in collaborative zone."},
    {"name": "safetySignalToRobot", "source": "safetyController.safetySignal", "target": "robotManipulator.safetySignal", "interface": null, "description": "Speed reduction and stop commands to the robot."},
    {"name": "productionReportToMes", "source": "cellController.productionReport", "target": "externalMes.productionReportIn", "interface": null, "description": "Shift good and rejected board counts sent to MES."}
  ],
  "allocations": [
    {"requirement_id": "RC-F1", "components": ["robotManipulator"], "rationale": "The robot performs pick and insert motions; feeder and insertion are its primary function."},
    {"requirement_id": "RC-F2", "components": ["visionSystem"], "rationale": "The vision system is the only element that measures board pose before insertion."},
    {"requirement_id": "RC-F3", "components": ["visionSystem", "rejectionStation"], "rationale": "Vision detects missing components after insertion; the rejection station physically separates the failed board. Genuinely shared."},
    {"requirement_id": "RC-F4", "components": ["boardTransport"], "rationale": "Board transport moves finished boards to the outfeed conveyor."},
    {"requirement_id": "RC-F5", "components": ["operatorPanel"], "rationale": "The operator panel is the operator interface for variant selection; the cell controller applies the choice."},
    {"requirement_id": "RC-F6", "components": ["cellController"], "rationale": "The cell controller accumulates good and rejected counts and sends the shift report to the MES."},
    {"requirement_id": "RC-N1", "components": ["safetyController", "robotManipulator"], "rationale": "The safety controller detects person presence and commands the reduction; the robot executes the speed limit. Genuinely shared."},
    {"requirement_id": "RC-N2", "components": ["safetyController"], "rationale": "The safety controller processes the emergency stop input and removes motion power within 500 ms."},
    {"requirement_id": "RC-N3", "components": ["robotManipulator"], "rationale": "Contact force limiting is a property of the robot's collaborative operation."},
    {"requirement_id": "RC-N4", "components": ["cellController"], "rationale": "Cycle time is a sequencing and coordination property managed by the cell controller."},
    {"requirement_id": "RC-N5", "components": ["robotManipulator"], "rationale": "Positional accuracy of component placement is a property of the robot manipulator."}
  ],
  "verifications": [
    {"name": "verifyPickAndInsert", "requirement_ids": ["RC-F1"], "method": "test", "description": "Run pick-and-insert trials from the feeder and confirm components are placed in the board."},
    {"name": "verifyBoardPoseMeasurement", "requirement_ids": ["RC-F2"], "method": "test", "description": "Present boards in known poses and confirm the vision system reports pose within tolerance before insertion."},
    {"name": "verifyMissingComponentRejection", "requirement_ids": ["RC-F3"], "method": "test", "description": "Insert test boards with deliberately omitted components and confirm each is detected and diverted to rejection."},
    {"name": "demonstrateOutfeedTransport", "requirement_ids": ["RC-F4"], "method": "demonstration", "description": "Demonstrate that good boards reach the outfeed conveyor end to end."},
    {"name": "demonstrateVariantSelection", "requirement_ids": ["RC-F5"], "method": "demonstration", "description": "Select each product variant on the operator panel and confirm the cell runs the matching program."},
    {"name": "inspectMesReport", "requirement_ids": ["RC-F6"], "method": "inspection", "description": "Inspect the shift report received by the MES and compare good and rejected counts against the cell log."},
    {"name": "testPersonSpeedReduction", "requirement_ids": ["RC-N1"], "method": "test", "description": "Trigger the presence sensor and measure robot TCP speed, confirming it does not exceed 250 mm/s."},
    {"name": "testEmergencyStopResponse", "requirement_ids": ["RC-N2"], "method": "test", "description": "Press the emergency stop during motion and measure time to zero robot motion; confirm 500 ms or less."},
    {"name": "analyseContactForce", "requirement_ids": ["RC-N3"], "method": "analysis", "description": "Analyse robot contact force per body region against ISO/TS 15066 limits, supported by force measurement trials."},
    {"name": "measureCycleTime", "requirement_ids": ["RC-N4"], "method": "test", "description": "Measure cycle time over a statistically significant number of boards and confirm 45 s or less per board."},
    {"name": "measurePlacementAccuracy", "requirement_ids": ["RC-N5"], "method": "test", "description": "Measure placed component positions against nominal and confirm deviation within ±0.1 mm."}
  ],
  "assumptions": [
    "Board infeed from an upstream source is not specified; the BoardTransport is assumed to receive boards from outside the boundary.",
    "The ComponentFeeder, OutfeedConveyor, and ExternalMes are external to the system; their internal behaviour is out of scope.",
    "Human presence is detected by an external PresenceSensor; the sensing technology (e.g., scanner or light curtain) is not specified.",
    "The EmergencyStopButton is a hardwired input to the SafetyController, and motion removal is performed by the safety controller through the robot drive.",
    "The 250 mm/s limit is assumed to apply to the robot TCP speed during person presence.",
    "ISO/TS 15066 limits are applied via the collaborative operation mode; no specific body-region force values are defined in the requirements.",
    "Good and rejected counts are assumed to be accumulated by the CellController from the inspection results per shift.",
    "The rejection station holds failed boards for manual handling; the disposition of rejected boards is not specified.",
    "Variant selection is assumed to load a corresponding robot program and vision model within the CellController.",
    "The 45 s cycle time is assumed to include board transport and inspection, measured per board in steady-state operation.",
    "Placement accuracy of ±0.1 mm is assumed to be achieved by the robot with vision-based pose correction and calibration.",
    "Vision inspection after insertion is assumed to use the same vision hardware as the pre-insertion pose measurement."
  ]
}
```