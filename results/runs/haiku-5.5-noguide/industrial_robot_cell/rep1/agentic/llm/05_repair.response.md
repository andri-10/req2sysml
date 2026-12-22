```sysml
package ComponentInsertionCellModel {

    // ============================================================
    // Requirements
    // ============================================================

    requirement <'RC-F1'> pickAndInsert {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
    }

    requirement <'RC-F2'> boardPoseDetermination {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
    }

    requirement <'RC-F3'> missingComponentRejection {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
    }

    requirement <'RC-F4'> finishedBoardTransport {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
    }

    requirement <'RC-F5'> operatorVariantSelection {
        doc /* The operator shall be able to select the product variant on the operator panel. */
    }

    requirement <'RC-F6'> shiftReporting {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
    }

    requirement <'RC-N1'> speedReductionOnPersonEntry {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        attribute robotTcpSpeed : ScalarValues::Real;   // mm/s
        require constraint { robotTcpSpeed <= 250 }
    }

    requirement <'RC-N2'> emergencyStopResponse {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        attribute stopTime : ScalarValues::Real;   // ms
        require constraint { stopTime <= 500 }
    }

    requirement <'RC-N3'> contactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
    }

    requirement <'RC-N4'> cycleTimeLimit {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        attribute cycleTime : ScalarValues::Real;   // seconds
        require constraint { cycleTime <= 45 }
    }

    requirement <'RC-N5'> placementAccuracy {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        attribute placementError : ScalarValues::Real;   // mm
        require constraint { placementError <= 0.1 and placementError >= -0.1 }
    }

    // ============================================================
    // Items
    // ============================================================

    item def VariantSelection;
    item def MotionCommand;
    item def TransportCommand;
    item def InspectionResult;
    item def ProductionCount;
    item def StopSignal;
    item def Component;
    item def PoseData;
    item def CircuitBoard;

    // ============================================================
    // Port definitions
    // Convention: the defining side provides items (out / inout);
    // receiving ports are typed with the conjugate (~PortDef).
    // ============================================================

    port def OperatorInputPort {
        out item variantSelection : VariantSelection;
    }

    port def RobotCommandPort {
        out item motionCommand : MotionCommand;
    }

    port def TransportCommandPort {
        out item transportCommand : TransportCommand;
    }

    // Vision outputs both pose data and inspection results.
    port def VisionResultPort {
        out item poseData : PoseData;
        out item inspectionResult : InspectionResult;
    }

    port def MesReportPort {
        out item productionCount : ProductionCount;
    }

    port def SafetyInputPort {
        out item stopSignal : StopSignal;
    }

    port def SafetyStopPort {
        out item stopSignal : StopSignal;
    }

    port def ComponentFeedPort {
        out item component : Component;
    }

    port def BoardFlowPort {
        inout item circuitBoard : CircuitBoard;
    }

    // ============================================================
    // Internal part definitions
    // ============================================================

    part def CellController {
        doc /* Supervisory controller that sequences board handling, pick-and-place and inspection,
               applies the selected product variant, enforces the cycle-time budget, and accumulates
               good and rejected counts for MES reporting. */
        attribute maxCycleTime : ScalarValues::Real = 45;   // s, from RC-N4

        port operatorInput : ~OperatorInputPort;
        port taskCommand : RobotCommandPort;
        port transportCommand : TransportCommandPort;
        port inspectionVerdict : ~VisionResultPort;
        port mesReport : MesReportPort;
    }

    part def OperatorPanel {
        doc /* Operator interface on which the product variant is selected. */
        port selection : OperatorInputPort;
    }

    part def SafetyController {
        doc /* Safety function that monitors the collaborative zone and the emergency stop input,
               commands speed reduction when a person enters the zone, and commands stop of all
               robot motion within the response time. */
        attribute reducedSpeedLimit : ScalarValues::Real = 250;   // mm/s, from RC-N1
        attribute stopResponseTime : ScalarValues::Real = 500;    // ms, from RC-N2

        port safetyInput : ~SafetyInputPort;
        port safetyCommand : SafetyStopPort;
    }

    part def PlacementRobot {
        doc /* Collaborative robot with gripper that picks components from the feeder and inserts them
               into the board at the pose determined by vision, within the placement tolerance and
               ISO/TS 15066 force limits. */
        attribute placementTolerance : ScalarValues::Real = 0.1;   // mm, from RC-N5

        port motionCommand : ~RobotCommandPort;
        port stopCommand : ~SafetyStopPort;
        port componentFeed : ~ComponentFeedPort;
        port boardPose : ~VisionResultPort;
        port boardIn : BoardFlowPort;
    }

    part def VisionSystem {
        doc /* Camera-based system that determines the position and orientation of each board before
               insertion and inspects the populated board for missing components after insertion. */
        port boardIn : BoardFlowPort;
        port poseResult : VisionResultPort;
        port inspectionResult : VisionResultPort;
    }

    part def BoardTransport {
        doc /* Conveyor and transfer mechanism that moves boards through the cell, routes rejected boards
               away from the good flow, and delivers finished boards to the outfeed conveyor. */
        port transportCommand : ~TransportCommandPort;
        port boardFlow : BoardFlowPort;
        port outfeed : BoardFlowPort;
    }

    // ============================================================
    // Cell system (internal structure)
    // ============================================================

    part def ComponentInsertionCell {
        doc /* A robotic cell that takes circuit boards from an inbound flow, determines each board's pose
               with a vision system, inserts components picked from an external feeder with a collaborative
               robot, inspects the populated board, and transports good and rejected boards onward. */

        part cellController : CellController;
        part operatorPanel : OperatorPanel;
        part safetyController : SafetyController;
        part placementRobot : PlacementRobot;
        part visionSystem : VisionSystem;
        part boardTransport : BoardTransport;

        connect operatorPanel.selection to cellController.operatorInput;
        connect cellController.taskCommand to placementRobot.motionCommand;
        connect cellController.transportCommand to boardTransport.transportCommand;
        connect visionSystem.inspectionResult to cellController.inspectionVerdict;
        connect visionSystem.poseResult to placementRobot.boardPose;
        connect safetyController.safetyCommand to placementRobot.stopCommand;
    }

    // ============================================================
    // External parts and system context (boundary)
    // ============================================================

    part def ComponentFeeder {
        doc /* External component supply from which the robot picks components. */
        port componentOut : ComponentFeedPort;
    }

    part def OutfeedConveyor {
        doc /* External conveyor that receives finished boards from the cell. */
        port boardIn : ~BoardFlowPort;
    }

    part def Mes {
        doc /* External manufacturing execution system that receives shift production counts. */
        port reportIn : ~MesReportPort;
    }

    part def ComponentInsertionCellContext {
        doc /* Context of the cell: internal system plus external supply, outfeed and MES. */

        part cell : ComponentInsertionCell;
        part componentFeeder : ComponentFeeder;
        part outfeedConveyor : OutfeedConveyor;
        part mes : Mes;

        connect componentFeeder.componentOut to cell.placementRobot.componentFeed;
        connect cell.boardTransport.outfeed to outfeedConveyor.boardIn;
        connect cell.cellController.mesReport to mes.reportIn;

        // Allocations (satisfy requirement by system.part)
        satisfy pickAndInsert by cell.placementRobot;
        satisfy boardPoseDetermination by cell.visionSystem;
        satisfy missingComponentRejection by cell.visionSystem;
        satisfy finishedBoardTransport by cell.boardTransport;
        satisfy operatorVariantSelection by cell.operatorPanel;
        satisfy shiftReporting by cell.cellController;
        satisfy speedReductionOnPersonEntry by cell.safetyController;
        satisfy emergencyStopResponse by cell.safetyController;
        satisfy contactForceLimit by cell.placementRobot;
        satisfy cycleTimeLimit by cell.cellController;
        satisfy placementAccuracy by cell.placementRobot;
    }

    // ============================================================
    // Verification cases
    // ============================================================

    verification verifyPickAndInsert {
        doc /* Method: demonstration. Run the cell with a full feeder and confirm components are picked and inserted into the board. */
        subject system : ComponentInsertionCell;
        objective {
            verify pickAndInsert;
        }
    }

    verification verifyBoardPoseDetection {
        doc /* Method: test. Present boards at known offsets and rotations and compare vision-reported pose against reference measurements. */
        subject system : ComponentInsertionCell;
        objective {
            verify boardPoseDetermination;
        }
    }

    verification verifyMissingComponentReject {
        doc /* Method: test. Insert boards with deliberately omitted components and confirm each is rejected and routed to the reject path. */
        subject system : ComponentInsertionCell;
        objective {
            verify missingComponentRejection;
        }
    }

    verification verifyOutfeedTransport {
        doc /* Method: demonstration. Confirm finished boards arrive at the outfeed conveyor without damage or jams. */
        subject system : ComponentInsertionCell;
        objective {
            verify finishedBoardTransport;
        }
    }

    verification verifyVariantSelection {
        doc /* Method: test. Select each product variant on the operator panel and confirm the cell runs the matching program. */
        subject system : ComponentInsertionCell;
        objective {
            verify operatorVariantSelection;
        }
    }

    verification verifyShiftReport {
        doc /* Method: inspection. Compare good and reject counts received by the MES after a shift against the cell's counted totals. */
        subject system : ComponentInsertionCell;
        objective {
            verify shiftReporting;
        }
    }

    verification verifySpeedReduction {
        doc /* Method: test. Enter the collaborative zone during operation and measure robot TCP speed, confirming it does not exceed 250 mm/s. */
        subject system : ComponentInsertionCell;
        objective {
            verify speedReductionOnPersonEntry;
        }
    }

    verification verifyEmergencyStopTime {
        doc /* Method: test. Press the emergency stop during motion and measure the time to zero robot motion, confirming it is within 500 ms. */
        subject system : ComponentInsertionCell;
        objective {
            verify emergencyStopResponse;
        }
    }

    verification verifyContactForceCompliance {
        doc /* Method: analysis. Perform a collaborative-operation risk assessment with measured contact forces and pressures per body region against ISO/TS 15066 limits, supplemented by force measurement tests. */
        subject system : ComponentInsertionCell;
        objective {
            verify contactForceLimit;
        }
    }

    verification verifyCycleTime {
        doc /* Method: test. Measure the time per board over a production run and confirm the mean and maximum do not exceed 45 seconds. */
        subject system : ComponentInsertionCell;
        objective {
            verify cycleTimeLimit;
        }
    }

    verification verifyPlacementAccuracy {
        doc /* Method: test. Measure the positional offset of placed components on sample boards and confirm all lie within ±0.1 mm. */
        subject system : ComponentInsertionCell;
        objective {
            verify placementAccuracy;
        }
    }
}
```