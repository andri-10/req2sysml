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
  "id": "RC-F1",
  "original_text": "The robot shall pick components from the feeder and insert them into the circuit board.",
  "normalized_text": "The robot shall pick components from the feeder and insert them into the circuit board.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F2",
  "original_text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
  "normalized_text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F3",
  "original_text": "The cell shall reject boards on which a component is missing after insertion.",
  "normalized_text": "The cell shall reject boards on which a component is missing after insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F4",
  "original_text": "The cell shall transport finished boards to the outfeed conveyor.",
  "normalized_text": "The cell shall transport finished boards to the outfeed conveyor.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F5",
  "original_text": "The operator shall be able to select the product variant on the operator panel.",
  "normalized_text": "The operator shall be able to select the product variant on the operator panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F6",
  "original_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
  "normalized_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-N1",
  "original_text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
  "normalized_text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "robot speed (reduced, when a person enters the collaborative zone)",
    "operator": "<=",
    "value": "250",
    "unit": "mm/s",
    "source_quote": "reduce its speed to 250 mm/s when a person enters the collaborative zone",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N2",
  "original_text": "Pressing an emergency stop button shall stop all robot motion within 500 ms.",
  "normalized_text": "The system shall stop all robot motion within 500 ms of an emergency stop button being pressed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "emergency stop response time (stop all robot motion)",
    "operator": "<=",
    "value": "500",
    "unit": "ms",
    "source_quote": "stop all robot motion within 500 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N3",
  "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
  "normalized_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "RC-N4",
  "original_text": "The cycle time per board shall not exceed 45 seconds.",
  "normalized_text": "The cycle time per board shall not exceed 45 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "cycle time per board",
    "operator": "<=",
    "value": "45",
    "unit": "seconds",
    "source_quote": "The cycle time per board shall not exceed 45 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N5",
  "original_text": "Components shall be placed with a positional accuracy of \u00b10.1 mm.",
  "normalized_text": "The cell shall place components with a positional accuracy of \u00b10.1 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "positional accuracy of placed components",
    "operator": "\u00b1",
    "value": "0.1",
    "unit": "mm",
    "source_quote": "placed with a positional accuracy of \u00b10.1 mm",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ComponentInsertionCell",
 "description": "A robotic cell that takes circuit boards from an inbound flow, determines each board's pose with a vision system, inserts components picked from an external feeder with a collaborative robot, inspects the populated board for missing components, and transports good and rejected boards onward. A cell controller sequences the work, applies the operator-selected product variant, meets the cycle-time target, and reports shift counts to the MES. A safety controller enforces speed reduction on person detection and emergency stop, so the cell operates safely alongside people.",
 "boundary": [
  "Inside: CellController, OperatorPanel, SafetyController, PlacementRobot, VisionSystem, BoardTransport",
  "Outside: ComponentFeeder (supplies components), OutfeedConveyor (receives finished boards), Mes (receives production counts), Operator (selects variant, works in collaborative zone), Person entering the collaborative zone, Emergency stop button hardware (represented as input to SafetyController)",
  "Boundary crossing: component supply, board flow in and out, MES reporting, operator selection, safety sensing and emergency stop input"
 ],
 "components": [
  {
   "name": "CellController",
   "usage_name": "cellController",
   "description": "Supervisory controller that sequences board handling, pick-and-place and inspection, applies the selected product variant, enforces the cycle-time budget, and accumulates good and rejected counts for MES reporting.",
   "ports": [
    {
     "name": "operatorInput",
     "port_type": "OperatorInputPort",
     "direction": "in",
     "items": [
      "VariantSelection"
     ]
    },
    {
     "name": "taskCommand",
     "port_type": "RobotCommandPort",
     "direction": "out",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "transportCommand",
     "port_type": "TransportCommandPort",
     "direction": "out",
     "items": [
      "TransportCommand"
     ]
    },
    {
     "name": "inspectionVerdict",
     "port_type": "VisionResultPort",
     "direction": "in",
     "items": [
      "InspectionResult"
     ]
    },
    {
     "name": "mesReport",
     "port_type": "MesReportPort",
     "direction": "out",
     "items": [
      "ProductionCount"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCycleTime",
     "type": "Real",
     "value": "45",
     "unit": "s",
     "source_requirement": "RC-N4"
    }
   ],
   "external": false
  },
  {
   "name": "OperatorPanel",
   "usage_name": "operatorPanel",
   "description": "Operator interface on which the product variant is selected.",
   "ports": [
    {
     "name": "selection",
     "port_type": "OperatorInputPort",
     "direction": "out",
     "items": [
      "VariantSelection"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SafetyController",
   "usage_name": "safetyController",
   "description": "Safety function that monitors the collaborative zone and the emergency stop input, commands speed reduction when a person enters the zone, and commands stop of all robot motion within the response time.",
   "ports": [
    {
     "name": "safetyInput",
     "port_type": "SafetyInputPort",
     "direction": "in",
     "items": [
      "StopSignal"
     ]
    },
    {
     "name": "safetyCommand",
     "port_type": "SafetyStopPort",
     "direction": "out",
     "items": [
      "StopSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "reducedSpeedLimit",
     "type": "Real",
     "value": "250",
     "unit": "mm/s",
     "source_requirement": "RC-N1"
    },
    {
     "name": "stopResponseTime",
     "type": "Real",
     "value": "500",
     "unit": "ms",
     "source_requirement": "RC-N2"
    }
   ],
   "external": false
  },
  {
   "name": "PlacementRobot",
   "usage_name": "placementRobot",
   "description": "Collaborative robot with gripper that picks components from the feeder and inserts them into the board at the pose determined by vision, within the placement tolerance and ISO/TS 15066 force limits.",
   "ports": [
    {
     "name": "motionCommand",
     "port_type": "RobotCommandPort",
     "direction": "in",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "stopCommand",
     "port_type": "SafetyStopPort",
     "direction": "in",
     "items": [
      "StopSignal"
     ]
    },
    {
     "name": "componentFeed",
     "port_type": "ComponentFeedPort",
     "direction": "in",
     "items": [
      "Component"
     ]
    },
    {
     "name": "boardPose",
     "port_type": "VisionResultPort",
     "direction": "in",
     "items": [
      "PoseData"
     ]
    },
    {
     "name": "boardIn",
     "port_type": "BoardFlowPort",
     "direction": "inout",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [
    {
     "name": "placementTolerance",
     "type": "Real",
     "value": "0.1",
     "unit": "mm",
     "source_requirement": "RC-N5"
    }
   ],
   "external": false
  },
  {
   "name": "VisionSystem",
   "usage_name": "visionSystem",
   "description": "Camera-based system that determines the position and orientation of each board before insertion and inspects the populated board for missing components after insertion.",
   "ports": [
    {
     "name": "boardIn",
     "port_type": "BoardFlowPort",
     "direction": "in",
     "items": [
      "CircuitBoard"
     ]
    },
    {
     "name": "poseResult",
     "port_type": "VisionResultPort",
     "direction": "out",
     "items": [
      "PoseData"
     ]
    },
    {
     "name": "inspectionResult",
     "port_type": "VisionResultPort",
     "direction": "out",
     "items": [
      "InspectionResult"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BoardTransport",
   "usage_name": "boardTransport",
   "description": "Conveyor and transfer mechanism that moves boards through the cell, routes rejected boards away from the good flow, and delivers finished boards to the outfeed conveyor.",
   "ports": [
    {
     "name": "transportCommand",
     "port_type": "TransportCommandPort",
     "direction": "in",
     "items": [
      "TransportCommand"
     ]
    },
    {
     "name": "boardFlow",
     "port_type": "BoardFlowPort",
     "direction": "inout",
     "items": [
      "CircuitBoard"
     ]
    },
    {
     "name": "outfeed",
     "port_type": "BoardFlowPort",
     "direction": "out",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ComponentFeeder",
   "usage_name": "componentFeeder",
   "description": "External component supply from which the robot picks components.",
   "ports": [
    {
     "name": "componentOut",
     "port_type": "ComponentFeedPort",
     "direction": "out",
     "items": [
      "Component"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "OutfeedConveyor",
   "usage_name": "outfeedConveyor",
   "description": "External conveyor that receives finished boards from the cell.",
   "ports": [
    {
     "name": "boardIn",
     "port_type": "BoardFlowPort",
     "direction": "in",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Mes",
   "usage_name": "mes",
   "description": "External manufacturing execution system that receives shift production counts.",
   "ports": [
    {
     "name": "reportIn",
     "port_type": "MesReportPort",
     "direction": "in",
     "items": [
      "ProductionCount"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "OperatorInputPort",
  "RobotCommandPort",
  "TransportCommandPort",
  "VisionResultPort",
  "MesReportPort",
  "SafetyInputPort",
  "SafetyStopPort",
  "ComponentFeedPort",
  "BoardFlowPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "variantSelection",
   "source": "operatorPanel.selection",
   "target": "cellController.operatorInput",
   "description": "Operator-selected product variant sent to the cell controller"
  },
  {
   "name": "motionTasks",
   "source": "cellController.taskCommand",
   "target": "placementRobot.motionCommand",
   "description": "Pick-and-insert motion tasks for the robot"
  },
  {
   "name": "transportTasks",
   "source": "cellController.transportCommand",
   "target": "boardTransport.transportCommand",
   "description": "Board movement and reject routing commands"
  },
  {
   "name": "inspectionVerdicts",
   "source": "visionSystem.inspectionResult",
   "target": "cellController.inspectionVerdict",
   "description": "Post-insertion pass or reject verdict per board"
  },
  {
   "name": "boardPoses",
   "source": "visionSystem.poseResult",
   "target": "placementRobot.boardPose",
   "description": "Board position and orientation before insertion"
  },
  {
   "name": "safetyStop",
   "source": "safetyController.safetyCommand",
   "target": "placementRobot.stopCommand",
   "description": "Speed reduction and stop commands to the robot"
  },
  {
   "name": "componentSupply",
   "source": "componentFeeder.componentOut",
   "target": "placementRobot.componentFeed",
   "description": "Components presented for picking"
  },
  {
   "name": "finishedBoards",
   "source": "boardTransport.outfeed",
   "target": "outfeedConveyor.boardIn",
   "description": "Finished boards delivered to the outfeed conveyor"
  },
  {
   "name": "shiftCounts",
   "source": "cellController.mesReport",
   "target": "mes.reportIn",
   "description": "Good and rejected board counts reported after each shift"
  }
 ],
 "allocations": [
  {
   "requirement_id": "RC-F1",
   "components": [
    "placementRobot"
   ],
   "rationale": "The robot performs the pick from the feeder and the insertion into the board."
  },
  {
   "requirement_id": "RC-F2",
   "components": [
    "visionSystem"
   ],
   "rationale": "Vision determines board position and orientation before insertion."
  },
  {
   "requirement_id": "RC-F3",
   "components": [
    "visionSystem"
   ],
   "rationale": "Vision inspects the populated board after insertion and produces the reject verdict. Physical rejection is executed by BoardTransport on the controller's command."
  },
  {
   "requirement_id": "RC-F4",
   "components": [
    "boardTransport"
   ],
   "rationale": "The transport mechanism moves finished boards to the outfeed conveyor."
  },
  {
   "requirement_id": "RC-F5",
   "components": [
    "operatorPanel"
   ],
   "rationale": "The operator panel is the operator interface through which the variant is selected."
  },
  {
   "requirement_id": "RC-F6",
   "components": [
    "cellController"
   ],
   "rationale": "The cell controller maintains shift good and reject counts and reports them to the MES."
  },
  {
   "requirement_id": "RC-N1",
   "components": [
    "safetyController"
   ],
   "rationale": "The safety controller detects entry into the collaborative zone and commands the reduced speed."
  },
  {
   "requirement_id": "RC-N2",
   "components": [
    "safetyController"
   ],
   "rationale": "The safety controller processes the emergency stop input and commands stop of all robot motion within 500 ms."
  },
  {
   "requirement_id": "RC-N3",
   "components": [
    "placementRobot"
   ],
   "rationale": "Contact force limits are a property of the robot's design and control, so the robot is the component that must comply with ISO/TS 15066."
  },
  {
   "requirement_id": "RC-N4",
   "components": [
    "cellController"
   ],
   "rationale": "The cell controller sequences the cycle and owns the per-board time budget."
  },
  {
   "requirement_id": "RC-N5",
   "components": [
    "placementRobot"
   ],
   "rationale": "The robot's motion accuracy determines the placement accuracy of components."
  }
 ],
 "verifications": [
  {
   "name": "verifyPickAndInsert",
   "requirement_ids": [
    "RC-F1"
   ],
   "method": "demonstration",
   "description": "Run the cell with a full feeder and confirm components are picked and inserted into the board."
  },
  {
   "name": "verifyBoardPoseDetection",
   "requirement_ids": [
    "RC-F2"
   ],
   "method": "test",
   "description": "Present boards at known offsets and rotations and compare vision-reported pose against reference measurements."
  },
  {
   "name": "verifyMissingComponentReject",
   "requirement_ids": [
    "RC-F3"
   ],
   "method": "test",
   "description": "Insert boards with deliberately omitted components and confirm each is rejected and routed to the reject path."
  },
  {
   "name": "verifyOutfeedTransport",
   "requirement_ids": [
    "RC-F4"
   ],
   "method": "demonstration",
   "description": "Confirm finished boards arrive at the outfeed conveyor without damage or jams."
  },
  {
   "name": "verifyVariantSelection",
   "requirement_ids": [
    "RC-F5"
   ],
   "method": "test",
   "description": "Select each product variant on the operator panel and confirm the cell runs the matching program."
  },
  {
   "name": "verifyShiftReport",
   "requirement_ids": [
    "RC-F6"
   ],
   "method": "inspection",
   "description": "Compare good and reject counts received by the MES after a shift against the cell's counted totals."
  },
  {
   "name": "verifySpeedReduction",
   "requirement_ids": [
    "RC-N1"
   ],
   "method": "test",
   "description": "Enter the collaborative zone during operation and measure robot TCP speed, confirming it does not exceed 250 mm/s."
  },
  {
   "name": "verifyEmergencyStopTime",
   "requirement_ids": [
    "RC-N2"
   ],
   "method": "test",
   "description": "Press the emergency stop during motion and measure the time to zero robot motion, confirming it is within 500 ms."
  },
  {
   "name": "verifyContactForceCompliance",
   "requirement_ids": [
    "RC-N3"
   ],
   "method": "analysis",
   "description": "Perform a collaborative-operation risk assessment with measured contact forces and pressures per body region against ISO/TS 15066 limits, supplemented by force measurement tests."
  },
  {
   "name": "verifyCycleTime",
   "requirement_ids": [
    "RC-N4"
   ],
   "method": "test",
   "description": "Measure the time per board over a production run and confirm the mean and maximum do not exceed 45 seconds."
  },
  {
   "name": "verifyPlacementAccuracy",
   "requirement_ids": [
    "RC-N5"
   ],
   "method": "test",
   "description": "Measure the positional offset of placed components on sample boards and confirm all lie within ±0.1 mm."
  }
 ],
 "assumptions": [
  "The collaborative zone is monitored by a sensor (e.g., laser scanner or light curtain) whose signal is processed by SafetyController; the sensor hardware is not separately modelled.",
  "Emergency stop button hardware is a safety input to SafetyController, and its wiring is not modelled as a separate component.",
  "The reduced speed in RC-N1 is applied to the robot's TCP speed, and the robot is the component that enforces it on receipt of a safety command.",
  "Rejected boards are physically diverted by BoardTransport on command from CellController. The reject path is assumed to exist in the transport mechanism.",
  "The feeder is an external supply that presents components to the robot. Feeder design and component presentation are out of scope.",
  "The outfeed conveyor is an external system. The cell is responsible only for delivering boards to its interface.",
  "Product variants are represented as recipes or programs held by CellController. The variant data model is not specified.",
  "Shift boundaries are defined by the MES or the cell clock. Count reset and reporting timing are assumed to be handled by CellController.",
  "Board inflow to the cell is assumed to be handled by BoardTransport, which is not separately specified in the requirements.",
  "Vision inspection after insertion uses the same camera system as pre-insertion pose determination. Separate hardware is not assumed.",
  "Cycle time (RC-N4) is assumed to be measured per board from entry to outfeed delivery.",
  "ISO/TS 15066 compliance is assumed to be demonstrated through the robot's collaborative operation features and a risk assessment, without a separate safety controller for force limiting.",
  "Positional accuracy (RC-N5) is assumed to be the total placement error, which combines robot repeatability and vision pose error. The allocation to PlacementRobot is the primary contributor, and vision error is assumed to be within the budget."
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

