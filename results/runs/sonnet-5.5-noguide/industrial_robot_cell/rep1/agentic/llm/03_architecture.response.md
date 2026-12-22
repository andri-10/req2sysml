```json
{
  "system_name": "PcbInsertionCell",
  "description": "A collaborative robotic cell that inserts components into circuit boards. A vision system locates each board and checks the board for missing components after insertion. A robot picks components from a feeder and inserts them into the board. A board transport positions boards, diverts rejected boards and delivers good boards to the outfeed conveyor. A cell controller sequences the process, applies the selected product variant, counts good and rejected boards and reports them to the MES after each shift. A separate safety chain, made up of a zone scanner, an emergency stop button and a safety controller, enforces the reduced speed in the collaborative zone and the emergency stop. The chain acts directly on the robot, independently of the cell controller.",
  "boundary": [
    "Inside: InsertionRobot (arm, gripper and force limiting), ComponentFeeder, BoardVisionSystem, BoardTransport (including reject diverter and reject bin), CellController, OperatorPanel, SafetyController, ZoneScanner, EmergencyStopButton",
    "Outside (external): Operator, Mes (manufacturing execution system), OutfeedConveyor",
    "Outside: upstream board supply and component replenishment of the feeder, plant power and network infrastructure"
  ],
  "components": [
    {
      "name": "InsertionRobot",
      "usage_name": "insertionRobot",
      "description": "Collaborative robot arm with gripper. It picks components from the feeder and inserts them into the board at the pose supplied by the controller. It limits speed and contact force in the collaborative zone and stops on a safety command.",
      "parent": null,
      "ports": [
        {"name": "controlPort", "port_type": "RobotControlPort", "direction": "inout", "items": ["RobotCommand", "RobotStatus"]},
        {"name": "safetyIn", "port_type": "SafetyRobotPort", "direction": "in", "items": ["SpeedLimitCommand", "SafeStopCommand"]},
        {"name": "componentIn", "port_type": "ComponentFlowPort", "direction": "in", "items": ["ElectronicComponent"]},
        {"name": "insertionPort", "port_type": "BoardAccessPort", "direction": "inout", "items": ["CircuitBoard", "ElectronicComponent"]}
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
      "name": "ComponentFeeder",
      "usage_name": "componentFeeder",
      "description": "Presents components at a defined pick position for the robot.",
      "parent": null,
      "ports": [
        {"name": "componentOut", "port_type": "ComponentFlowPort", "direction": "out", "items": ["ElectronicComponent"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BoardVisionSystem",
      "usage_name": "boardVision",
      "description": "Camera and image processing. It determines the position and orientation of each board before insertion and inspects the board for missing components after insertion.",
      "parent": null,
      "ports": [
        {"name": "boardView", "port_type": "BoardViewPort", "direction": "in", "items": ["CircuitBoard"]},
        {"name": "visionControl", "port_type": "VisionControlPort", "direction": "inout", "items": ["VisionRequest", "BoardPose", "InspectionResult"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BoardTransport",
      "usage_name": "boardTransport",
      "description": "Moves boards into the working position, holds them during insertion and inspection, diverts rejected boards to a reject bin and transfers good boards to the outfeed conveyor.",
      "parent": null,
      "ports": [
        {"name": "transportControl", "port_type": "TransportControlPort", "direction": "inout", "items": ["TransportCommand", "TransportStatus"]},
        {"name": "stationAccess", "port_type": "BoardAccessPort", "direction": "inout", "items": ["CircuitBoard", "ElectronicComponent"]},
        {"name": "stationView", "port_type": "BoardViewPort", "direction": "out", "items": ["CircuitBoard"]},
        {"name": "outfeedPort", "port_type": "BoardFlowPort", "direction": "out", "items": ["CircuitBoard"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CellController",
      "usage_name": "cellController",
      "description": "Sequences the process (transport, vision, pick and insert, inspection, reject or release). It applies the selected variant, decides on rejection, counts good and rejected boards, reports them to the MES after each shift and keeps the cycle within its time budget.",
      "parent": null,
      "ports": [
        {"name": "robotCtrl", "port_type": "RobotControlPort", "direction": "inout", "items": ["RobotCommand", "RobotStatus"]},
        {"name": "visionCtrl", "port_type": "VisionControlPort", "direction": "inout", "items": ["VisionRequest", "BoardPose", "InspectionResult"]},
        {"name": "transportCtrl", "port_type": "TransportControlPort", "direction": "inout", "items": ["TransportCommand", "TransportStatus"]},
        {"name": "panelPort", "port_type": "PanelPort", "direction": "inout", "items": ["VariantSelection", "CellStatus"]},
        {"name": "mesPort", "port_type": "MesPort", "direction": "out", "items": ["ShiftReport"]},
        {"name": "safetyStatusIn", "port_type": "SafetyStatePort", "direction": "in", "items": ["SafetyState"]}
      ],
      "attributes": [
        {"name": "maxCycleTime", "type": "DurationValue", "value": "45", "unit": "s", "source_requirement": "RC-N4"},
        {"name": "goodBoardCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "RC-F6"},
        {"name": "rejectedBoardCount", "type": "Integer", "value": null, "unit": null, "source_requirement": "RC-F6"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OperatorPanel",
      "usage_name": "operatorPanel",
      "description": "Operator interface for selecting the product variant and showing cell status.",
      "parent": null,
      "ports": [
        {"name": "userPort", "port_type": "OperatorInteractionPort", "direction": "inout", "items": ["OperatorInput", "CellStatus"]},
        {"name": "controllerPort", "port_type": "PanelPort", "direction": "inout", "items": ["VariantSelection", "CellStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ZoneScanner",
      "usage_name": "zoneScanner",
      "description": "Safety-rated sensor that detects a person entering the collaborative zone.",
      "parent": null,
      "ports": [
        {"name": "presenceOut", "port_type": "PresencePort", "direction": "out", "items": ["PresenceSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EmergencyStopButton",
      "usage_name": "emergencyStop",
      "description": "Emergency stop push button that generates the emergency stop signal.",
      "parent": null,
      "ports": [
        {"name": "stopOut", "port_type": "EmergencyStopPort", "direction": "out", "items": ["EmergencyStopSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyController",
      "usage_name": "safetyController",
      "description": "Safety logic that evaluates presence and emergency stop signals. It commands the robot speed limit in the collaborative zone and a safe stop on an emergency stop, and reports the safety state to the cell controller.",
      "parent": null,
      "ports": [
        {"name": "presenceIn", "port_type": "PresencePort", "direction": "in", "items": ["PresenceSignal"]},
        {"name": "stopIn", "port_type": "EmergencyStopPort", "direction": "in", "items": ["EmergencyStopSignal"]},
        {"name": "robotSafetyOut", "port_type": "SafetyRobotPort", "direction": "out", "items": ["SpeedLimitCommand", "SafeStopCommand"]},
        {"name": "statusOut", "port_type": "SafetyStatePort", "direction": "out", "items": ["SafetyState"]}
      ],
      "attributes": [
        {"name": "maxStopTime", "type": "DurationValue", "value": "500", "unit": "ms", "source_requirement": "RC-N2"},
        {"name": "collaborativeSpeedLimit", "type": "Real", "value": "250", "unit": "mm/s", "source_requirement": "RC-N1"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Operator",
      "usage_name": "operator",
      "description": "Person who selects the product variant at the operator panel.",
      "parent": null,
      "ports": [
        {"name": "panelInteraction", "port_type": "OperatorInteractionPort", "direction": "inout", "items": ["OperatorInput", "CellStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Mes",
      "usage_name": "mes",
      "description": "Manufacturing execution system that receives shift reports.",
      "parent": null,
      "ports": [
        {"name": "reportIn", "port_type": "MesPort", "direction": "in", "items": ["ShiftReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "OutfeedConveyor",
      "usage_name": "outfeedConveyor",
      "description": "Downstream conveyor that receives finished boards.",
      "parent": null,
      "ports": [
        {"name": "boardIn", "port_type": "BoardFlowPort", "direction": "in", "items": ["CircuitBoard"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "RobotControlPort",
    "SafetyRobotPort",
    "ComponentFlowPort",
    "BoardAccessPort",
    "BoardViewPort",
    "VisionControlPort",
    "TransportControlPort",
    "BoardFlowPort",
    "PanelPort",
    "MesPort",
    "SafetyStatePort",
    "OperatorInteractionPort",
    "PresencePort",
    "EmergencyStopPort"
  ],
  "interfaces": [
    "RobotControlInterface",
    "SafetyRobotInterface",
    "ComponentFlowInterface",
    "BoardAccessInterface",
    "BoardViewInterface",
    "VisionControlInterface",
    "TransportControlInterface",
    "BoardFlowInterface",
    "PanelInterface",
    "MesInterface",
    "SafetyStateInterface",
    "OperatorInteractionInterface",
    "PresenceInterface",
    "EmergencyStopInterface"
  ],
  "connections": [
    {"name": "robotControlLink", "source": "cellController.robotCtrl", "target": "insertionRobot.controlPort", "interface": "RobotControlInterface", "description": "Pick-and-insert commands, including the board pose, and robot status."},
    {"name": "robotSafetyLink", "source": "safetyController.robotSafetyOut", "target": "insertionRobot.safetyIn", "interface": "SafetyRobotInterface", "description": "Speed limit and safe stop commands sent directly to the robot, bypassing the cell controller."},
    {"name": "componentSupply", "source": "componentFeeder.componentOut", "target": "insertionRobot.componentIn", "interface": "ComponentFlowInterface", "description": "Components presented for picking."},
    {"name": "insertionAccess", "source": "insertionRobot.insertionPort", "target": "boardTransport.stationAccess", "interface": "BoardAccessInterface", "description": "The robot inserts components into the board held at the station."},
    {"name": "boardObservation", "source": "boardTransport.stationView", "target": "boardVision.boardView", "interface": "BoardViewInterface", "description": "The board at the station is visible to the vision system."},
    {"name": "visionControlLink", "source": "cellController.visionCtrl", "target": "boardVision.visionControl", "interface": "VisionControlInterface", "description": "Vision requests from the controller. Board pose and inspection results from the vision system."},
    {"name": "transportControlLink", "source": "cellController.transportCtrl", "target": "boardTransport.transportControl", "interface": "TransportControlInterface", "description": "Transport, release and reject commands and transport status."},
    {"name": "outfeedLink", "source": "boardTransport.outfeedPort", "target": "outfeedConveyor.boardIn", "interface": "BoardFlowInterface", "description": "Finished boards are transferred to the outfeed conveyor."},
    {"name": "panelLink", "source": "operatorPanel.controllerPort", "target": "cellController.panelPort", "interface": "PanelInterface", "description": "Variant selection to the controller. Cell status to the panel."},
    {"name": "operatorLink", "source": "operator.panelInteraction", "target": "operatorPanel.userPort", "interface": "OperatorInteractionInterface", "description": "Operator input and displayed status."},
    {"name": "mesReportLink", "source": "cellController.mesPort", "target": "mes.reportIn", "interface": "MesInterface", "description": "Shift report with the numbers of good and rejected boards."},
    {"name": "presenceLink", "source": "zoneScanner.presenceOut", "target": "safetyController.presenceIn", "interface": "PresenceInterface", "description": "Person detected in the collaborative zone."},
    {"name": "emergencyStopLink", "source": "emergencyStop.stopOut", "target": "safetyController.stopIn", "interface": "EmergencyStopInterface", "description": "Emergency stop signal."},
    {"name": "safetyStatusLink", "source": "safetyController.statusOut", "target": "cellController.safetyStatusIn", "interface": "SafetyStateInterface", "description": "Safety state reported to the cell controller."}
  ],
  "allocations": [
    {"requirement_id": "RC-F1", "components": ["insertionRobot", "componentFeeder"], "rationale": "The robot picks and inserts. The feeder presents the components."},
    {"requirement_id": "RC-F2", "components": ["boardVision"], "rationale": "The vision system determines the board position and orientation."},
    {"requirement_id": "RC-F3", "components": ["boardVision", "cellController", "boardTransport"], "rationale": "The vision system detects a missing component, the controller decides on rejection and the transport diverts the board."},
    {"requirement_id": "RC-F4", "components": ["boardTransport"], "rationale": "The transport moves finished boards to the outfeed conveyor."},
    {"requirement_id": "RC-F5", "components": ["operatorPanel"], "rationale": "The operator panel provides variant selection."},
    {"requirement_id": "RC-F6", "components": ["cellController"], "rationale": "The controller counts good and rejected boards and sends the shift report to the MES."},
    {"requirement_id": "RC-N1", "components": ["zoneScanner", "safetyController", "insertionRobot"], "rationale": "The scanner detects presence, the safety controller commands the speed limit and the robot enforces 250 mm/s."},
    {"requirement_id": "RC-N2", "components": ["emergencyStop", "safetyController"], "rationale": "The button signals the stop and the safety controller stops all robot motion within 500 ms."},
    {"requirement_id": "RC-N3", "components": ["insertionRobot"], "rationale": "Contact force limiting is a property of the robot."},
    {"requirement_id": "RC-N4", "components": ["cellController", "insertionRobot"], "rationale": "The controller sequencing and the robot motion time determine the cycle time."},
    {"requirement_id": "RC-N5", "components": ["insertionRobot", "boardVision"], "rationale": "Placement accuracy results from robot repeatability and the accuracy of the vision pose."}
  ],
  "verifications": [
    {"name": "verifyPickAndInsert", "requirement_ids": ["RC-F1"], "method": "demonstration", "description": "Run the cell with a test variant and check that components are picked from the feeder and inserted into the board."},
    {"name": "verifyBoardPoseDetection", "requirement_ids": ["RC-F2"], "method": "test", "description": "Present boards at varied positions and orientations and compare the reported pose with a reference measurement."},
    {"name": "verifyMissingComponentReject", "requirement_ids": ["RC-F3"], "method": "test", "description": "Run boards with a deliberately omitted component and check that each one is detected and diverted to the reject bin."},
    {"name": "verifyOutfeedTransport", "requirement_ids": ["RC-F4"], "method": "demonstration", "description": "Check that good boards arrive on the outfeed conveyor."},
    {"name": "verifyVariantSelection", "requirement_ids": ["RC-F5"], "method": "demonstration", "description": "Select each variant on the operator panel and check that the cell runs that variant."},
    {"name": "verifyShiftReport", "requirement_ids": ["RC-F6"], "method": "test", "description": "Run a shift with known good and rejected board counts and compare them with the report received by the MES."},
    {"name": "verifyCollaborativeSpeed", "requirement_ids": ["RC-N1"], "method": "test", "description": "Enter the collaborative zone and measure the robot tool speed, which shall be 250 mm/s."},
    {"name": "verifyEmergencyStopTime", "requirement_ids": ["RC-N2"], "method": "test", "description": "Press the emergency stop during motion and measure the time until all robot motion has stopped, which shall be at most 500 ms."},
    {"name": "verifyContactForce", "requirement_ids": ["RC-N3"], "method": "test", "description": "Measure contact force and pressure with a calibrated device on the body regions listed in ISO/TS 15066 and compare them with the limits. Support this with a risk analysis."},
    {"name": "verifyCycleTime", "requirement_ids": ["RC-N4"], "method": "test", "description": "Measure the cycle time per board over a representative production run. No cycle may exceed 45 s."},
    {"name": "verifyPlacementAccuracy", "requirement_ids": ["RC-N5"], "method": "test", "description": "Measure the placed component positions against nominal on a test series. Deviations shall be within ±0.1 mm."}
  ],
  "assumptions": [
    "Boards reach the working position on the board transport. The infeed and the replenishment of the feeder are outside the boundary because no requirement covers them.",
    "The outfeed conveyor, the MES and the operator are external. The cell only hands over boards, sends the report and receives operator input.",
    "The same vision system performs the pre-insertion pose measurement (RC-F2) and the post-insertion missing-component check (RC-F3). No separate inspection component is introduced.",
    "Rejected boards are diverted by the board transport to a reject bin that is part of the transport. The requirements do not define the reject handling.",
    "Collaborative-zone presence detection uses a single safety-rated zone scanner. The requirements do not name the sensor type.",
    "The robot has built-in contact force limiting. Force limiting is not a separate component.",
    "The safety controller is independent of the cell controller and commands the robot directly, so the 500 ms stop and the 250 mm/s limit do not depend on the cell controller. The cell controller only receives the safety state.",
    "The 'stop all robot motion' of RC-N2 is realised as a safe stop of the robot. Stopping the feeder and the transport is not required.",
    "A shift is a configured time interval. The cell controller triggers the report at shift end and holds the counters for the current shift.",
    "RC-N4 is interpreted as a 45 s limit on the cycle for one board, including transport, vision, insertion of all components of the variant and inspection.",
    "One board is processed at a time and there is one robot, one feeder and one vision station. The requirements do not state multiplicities.",
    "The ±0.1 mm accuracy (RC-N5) is a combined budget for vision pose error and robot repeatability. The split between them is not defined.",
    "The communication technology between the components (fieldbus, safety bus, network) is not defined. Interfaces are logical."
  ]
}
```