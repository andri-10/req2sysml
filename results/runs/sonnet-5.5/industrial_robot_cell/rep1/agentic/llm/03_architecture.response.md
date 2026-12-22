```json
{
  "system_name": "CircuitBoardAssemblyCell",
  "description": "A collaborative robotic cell that picks electronic components from a feeder and inserts them into circuit boards. A vision system locates each board before insertion, an inspection function detects missing components after insertion and rejects defective boards, and good boards are transported to the outfeed conveyor. A cell controller sequences operation, handles variant selection from an operator panel, counts good and rejected boards and reports them to the MES per shift. A safety controller supervises the collaborative zone, limits robot speed when a person is present and stops motion on emergency stop. Force limits per ISO/TS 15066 are realised by the robot's collaborative configuration.",
  "boundary": [
    "Inside: Robot arm with end effector, component feeder, vision system, missing-component inspection, board handling to outfeed, cell controller, safety controller, operator panel, emergency stop button, collaborative zone sensor.",
    "Outside (external): Operator (person), MES, infeed of boards (upstream), outfeed conveyor, power supply.",
    "Assumption: the outfeed conveyor is treated as an external receiving system; the cell transports boards to it."
  ],
  "components": [
    {
      "name": "CellController", "usage_name": "cellController",
      "description": "Sequences the pick-and-place cycle, coordinates vision, robot, inspection and board transport, manages the selected product variant, counts good and rejected boards and generates the shift report.",
      "parent": null,
      "ports": [
        {"name": "variantIn", "port_type": "VariantPort", "direction": "in", "items": ["ProductVariant"]},
        {"name": "statusOut", "port_type": "StatusPort", "direction": "out", "items": ["CellStatus"]},
        {"name": "visionIf", "port_type": "VisionDataPort", "direction": "in", "items": ["BoardPose"]},
        {"name": "triggerOut", "port_type": "VisionTriggerPort", "direction": "out", "items": ["CaptureRequest"]},
        {"name": "robotCmd", "port_type": "RobotCommandPort", "direction": "out", "items": ["PickPlaceCommand"]},
        {"name": "inspectionIn", "port_type": "InspectionResultPort", "direction": "in", "items": ["InspectionResult"]},
        {"name": "handlingCmd", "port_type": "HandlingCommandPort", "direction": "out", "items": ["BoardRouteCommand"]},
        {"name": "reportOut", "port_type": "ShiftReportPort", "direction": "out", "items": ["ShiftReport"]}
      ],
      "attributes": [
        {"name": "maxCycleTime", "type": "DurationValue", "value": "45", "unit": "s", "source_requirement": "RC-N4"},
        {"name": "goodBoardCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "RC-F6"},
        {"name": "rejectedBoardCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "RC-F6"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "OperatorPanel", "usage_name": "operatorPanel",
      "description": "Human-machine interface on which the operator selects the product variant and sees cell status.",
      "parent": null,
      "ports": [
        {"name": "variantOut", "port_type": "VariantPort", "direction": "out", "items": ["ProductVariant"]},
        {"name": "statusIn", "port_type": "StatusPort", "direction": "in", "items": ["CellStatus"]},
        {"name": "operatorIf", "port_type": "OperatorInteractionPort", "direction": "inout", "items": ["OperatorInput"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "RobotArm", "usage_name": "robotArm",
      "description": "Collaborative robot with gripper that picks components from the feeder and inserts them into the board; its power-and-force-limited configuration keeps contact forces within ISO/TS 15066 limits and it reduces speed or stops on safety command.",
      "parent": null,
      "ports": [
        {"name": "cmdIn", "port_type": "RobotCommandPort", "direction": "in", "items": ["PickPlaceCommand"]},
        {"name": "safetyIn", "port_type": "SafetyCommandPort", "direction": "in", "items": ["SafetyCommand"]},
        {"name": "componentIn", "port_type": "ComponentFlowPort", "direction": "in", "items": ["Component"]},
        {"name": "boardIo", "port_type": "BoardFlowPort", "direction": "inout", "items": ["CircuitBoard"]}
      ],
      "attributes": [
        {"name": "collaborativeSpeedLimit", "type": "Real", "value": "250", "unit": "mm/s", "source_requirement": "RC-N1"},
        {"name": "stopResponseTime", "type": "DurationValue", "value": "500", "unit": "ms", "source_requirement": "RC-N2"},
        {"name": "placementAccuracy", "type": "Real", "value": "0.1", "unit": "mm", "source_requirement": "RC-N5"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "ComponentFeeder", "usage_name": "componentFeeder",
      "description": "Presents components at a defined pick position for the robot.",
      "parent": null,
      "ports": [
        {"name": "componentOut", "port_type": "ComponentFlowPort", "direction": "out", "items": ["Component"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "VisionSystem", "usage_name": "visionSystem",
      "description": "Camera and image processing determining position and orientation of each board before insertion.",
      "parent": null,
      "ports": [
        {"name": "triggerIn", "port_type": "VisionTriggerPort", "direction": "in", "items": ["CaptureRequest"]},
        {"name": "poseOut", "port_type": "VisionDataPort", "direction": "out", "items": ["BoardPose"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "InsertionInspector", "usage_name": "insertionInspector",
      "description": "Checks each board after insertion for missing components and reports the result.",
      "parent": null,
      "ports": [
        {"name": "resultOut", "port_type": "InspectionResultPort", "direction": "out", "items": ["InspectionResult"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "BoardHandler", "usage_name": "boardHandler",
      "description": "Transports finished boards to the outfeed conveyor and diverts rejected boards to a reject location.",
      "parent": null,
      "ports": [
        {"name": "routeIn", "port_type": "HandlingCommandPort", "direction": "in", "items": ["BoardRouteCommand"]},
        {"name": "goodBoardOut", "port_type": "OutfeedPort", "direction": "out", "items": ["CircuitBoard"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "SafetyController", "usage_name": "safetyController",
      "description": "Safety-rated controller that evaluates the zone sensor and emergency stop button and commands the robot to reduce speed or stop.",
      "parent": null,
      "ports": [
        {"name": "zoneIn", "port_type": "PresenceSignalPort", "direction": "in", "items": ["PresenceSignal"]},
        {"name": "estopIn", "port_type": "EmergencyStopPort", "direction": "in", "items": ["EmergencyStopSignal"]},
        {"name": "safetyOut", "port_type": "SafetyCommandPort", "direction": "out", "items": ["SafetyCommand"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "ZoneSensor", "usage_name": "zoneSensor",
      "description": "Detects presence of a person in the collaborative zone.",
      "parent": null,
      "ports": [
        {"name": "presenceOut", "port_type": "PresenceSignalPort", "direction": "out", "items": ["PresenceSignal"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "EmergencyStopButton", "usage_name": "emergencyStopButton",
      "description": "Operator-actuated emergency stop device.",
      "parent": null,
      "ports": [
        {"name": "estopOut", "port_type": "EmergencyStopPort", "direction": "out", "items": ["EmergencyStopSignal"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "Operator", "usage_name": "operator",
      "description": "Person who selects the product variant and works near the cell.",
      "parent": null,
      "ports": [
        {"name": "panelIf", "port_type": "OperatorInteractionPort", "direction": "inout", "items": ["OperatorInput"]}
      ],
      "attributes": [], "multiplicity": null, "external": true
    },
    {
      "name": "Mes", "usage_name": "mes",
      "description": "Manufacturing execution system receiving shift production counts.",
      "parent": null,
      "ports": [
        {"name": "reportIn", "port_type": "ShiftReportPort", "direction": "in", "items": ["ShiftReport"]}
      ],
      "attributes": [], "multiplicity": null, "external": true
    },
    {
      "name": "OutfeedConveyor", "usage_name": "outfeedConveyor",
      "description": "Downstream conveyor receiving finished boards.",
      "parent": null,
      "ports": [
        {"name": "boardIn", "port_type": "OutfeedPort", "direction": "in", "items": ["CircuitBoard"]}
      ],
      "attributes": [], "multiplicity": null, "external": true
    }
  ],
  "port_types": [
    "VariantPort", "StatusPort", "VisionDataPort", "VisionTriggerPort", "RobotCommandPort",
    "InspectionResultPort", "HandlingCommandPort", "ShiftReportPort", "OperatorInteractionPort",
    "SafetyCommandPort", "ComponentFlowPort", "BoardFlowPort", "PresenceSignalPort",
    "EmergencyStopPort", "OutfeedPort"
  ],
  "interfaces": [
    "VariantInterface", "StatusInterface", "VisionDataInterface", "VisionTriggerInterface",
    "RobotCommandInterface", "InspectionResultInterface", "HandlingCommandInterface",
    "ShiftReportInterface", "OperatorInterface", "SafetyCommandInterface",
    "ComponentFlowInterface", "PresenceInterface", "EmergencyStopInterface", "OutfeedInterface"
  ],
  "connections": [
    {"name": "operatorToPanel", "source": "operator.panelIf", "target": "operatorPanel.operatorIf", "interface": "OperatorInterface", "description": "Operator selects the product variant on the panel."},
    {"name": "variantSelection", "source": "operatorPanel.variantOut", "target": "cellController.variantIn", "interface": "VariantInterface", "description": "Selected product variant passed to the controller."},
    {"name": "statusToPanel", "source": "cellController.statusOut", "target": "operatorPanel.statusIn", "interface": "StatusInterface", "description": "Cell status shown to the operator."},
    {"name": "visionTrigger", "source": "cellController.triggerOut", "target": "visionSystem.triggerIn", "interface": "VisionTriggerInterface", "description": "Controller requests board image capture before insertion."},
    {"name": "boardPoseFlow", "source": "visionSystem.poseOut", "target": "cellController.visionIf", "interface": "VisionDataInterface", "description": "Board position and orientation sent to the controller."},
    {"name": "robotCommands", "source": "cellController.robotCmd", "target": "robotArm.cmdIn", "interface": "RobotCommandInterface", "description": "Pick-and-place commands incl. corrected board pose."},
    {"name": "componentSupply", "source": "componentFeeder.componentOut", "target": "robotArm.componentIn", "interface": "ComponentFlowInterface", "description": "Robot picks components from the feeder."},
    {"name": "inspectionResult", "source": "insertionInspector.resultOut", "target": "cellController.inspectionIn", "interface": "InspectionResultInterface", "description": "Missing-component check result."},
    {"name": "routeCommands", "source": "cellController.handlingCmd", "target": "boardHandler.routeIn", "interface": "HandlingCommandInterface", "description": "Route good boards to outfeed and reject defective boards."},
    {"name": "goodBoardTransport", "source": "boardHandler.goodBoardOut", "target": "outfeedConveyor.boardIn", "interface": "OutfeedInterface", "description": "Finished boards delivered to the outfeed conveyor."},
    {"name": "shiftReport", "source": "cellController.reportOut", "target": "mes.reportIn", "interface": "ShiftReportInterface", "description": "Good and rejected counts reported to MES after each shift."},
    {"name": "presenceDetection", "source": "zoneSensor.presenceOut", "target": "safetyController.zoneIn", "interface": "PresenceInterface", "description": "Person presence in collaborative zone."},
    {"name": "emergencyStopSignal", "source": "emergencyStopButton.estopOut", "target": "safetyController.estopIn", "interface": "EmergencyStopInterface", "description": "Emergency stop activation."},
    {"name": "safetyCommands", "source": "safetyController.safetyOut", "target": "robotArm.safetyIn", "interface": "SafetyCommandInterface", "description": "Speed-limit and stop commands to the robot."}
  ],
  "allocations": [
    {"requirement_id": "RC-F1", "components": ["robotArm", "componentFeeder"], "rationale": "Robot picks from the feeder, which presents components, and inserts them into the board."},
    {"requirement_id": "RC-F2", "components": ["visionSystem"], "rationale": "The vision system determines board pose."},
    {"requirement_id": "RC-F3", "components": ["insertionInspector", "boardHandler"], "rationale": "Inspector detects missing components; board handler physically rejects the board."},
    {"requirement_id": "RC-F4", "components": ["boardHandler"], "rationale": "Board handler transports finished boards to the outfeed conveyor."},
    {"requirement_id": "RC-F5", "components": ["operatorPanel"], "rationale": "Variant selection is done on the operator panel."},
    {"requirement_id": "RC-F6", "components": ["cellController"], "rationale": "Controller counts boards and reports to MES."},
    {"requirement_id": "RC-N1", "components": ["safetyController", "zoneSensor", "robotArm"], "rationale": "Sensor detects presence, safety controller commands, robot limits speed to 250 mm/s."},
    {"requirement_id": "RC-N2", "components": ["emergencyStopButton", "safetyController", "robotArm"], "rationale": "E-stop chain from button through safety controller to robot stop within 500 ms."},
    {"requirement_id": "RC-N3", "components": ["robotArm"], "rationale": "Contact force is a property of the collaborative robot configuration (force/power limiting)."},
    {"requirement_id": "RC-N4", "components": ["cellController"], "rationale": "The controller sequences the cycle and owns the 45 s cycle time budget."},
    {"requirement_id": "RC-N5", "components": ["robotArm"], "rationale": "Placement accuracy is a robot performance characteristic, supported by vision pose input."}
  ],
  "verifications": [
    {"name": "pickAndInsertTest", "requirement_ids": ["RC-F1"], "method": "test", "description": "Run pick-and-insert cycles and confirm components are picked from the feeder and inserted into boards."},
    {"name": "boardPoseTest", "requirement_ids": ["RC-F2"], "method": "test", "description": "Present boards at varied positions and orientations and compare vision output with reference."},
    {"name": "missingComponentRejectTest", "requirement_ids": ["RC-F3"], "method": "test", "description": "Run boards with deliberately omitted components and verify they are rejected."},
    {"name": "outfeedTransportDemo", "requirement_ids": ["RC-F4"], "method": "demonstration", "description": "Demonstrate finished boards arriving at the outfeed conveyor."},
    {"name": "variantSelectionDemo", "requirement_ids": ["RC-F5"], "method": "demonstration", "description": "Select each variant on the panel and confirm the controller applies it."},
    {"name": "shiftReportTest", "requirement_ids": ["RC-F6"], "method": "test", "description": "Run a shift with known good and rejected counts and verify the MES report."},
    {"name": "collaborativeSpeedTest", "requirement_ids": ["RC-N1"], "method": "test", "description": "Enter the collaborative zone and measure the robot speed to confirm it is limited to 250 mm/s."},
    {"name": "emergencyStopTimingTest", "requirement_ids": ["RC-N2"], "method": "test", "description": "Press the emergency stop during motion and measure time to standstill is at most 500 ms."},
    {"name": "contactForceAnalysisAndTest", "requirement_ids": ["RC-N3"], "method": "analysis", "description": "Risk assessment and measurement of contact force and pressure per body region against ISO/TS 15066 limits."},
    {"name": "cycleTimeTest", "requirement_ids": ["RC-N4"], "method": "test", "description": "Measure cycle time per board over a representative run and confirm at most 45 s."},
    {"name": "placementAccuracyTest", "requirement_ids": ["RC-N5"], "method": "test", "description": "Measure placed component positions against nominal and confirm within ±0.1 mm."}
  ],
  "assumptions": [
    "The robot's collaborative (power-and-force-limiting) configuration is what satisfies the ISO/TS 15066 contact force limits; no separate force-sensing component is added.",
    "A dedicated SafetyController, ZoneSensor and EmergencyStopButton are separated from the CellController so safety functions are independent of production logic.",
    "Missing-component detection is performed by a separate InsertionInspector; whether it reuses the vision hardware is left open.",
    "BoardHandler both transports good boards to the outfeed and diverts rejected boards to a reject location; the reject location is part of the handler.",
    "Board infeed is outside the boundary and boards are assumed to be presented in the robot work area.",
    "The CellController owns the cycle time budget, but achieving 45 s is shared with robot motion performance.",
    "Shift end is known to the CellController (e.g. from a shift schedule or MES signal); the mechanism is not specified.",
    "The cell controller passes the board pose from the vision system to the robot as part of pick-and-place commands.",
    "The 250 mm/s speed limit and 500 ms stop time are implemented in the robot/safety chain; stop response time covers detection, safety logic and robot stopping.",
    "Interface definitions are named one per connection type; port types carry the item flows."
  ]
}
```