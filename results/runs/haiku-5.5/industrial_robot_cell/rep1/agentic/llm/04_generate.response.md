```sysml
package CircuitBoardAssemblyCellModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def Component;
    item def BoardPose;
    item def MotionCommand;
    item def SafetySignal;
    item def CircuitBoard;
    item def InspectionResult;
    item def VariantSelection;
    item def ProductionReport;

    // ---------------- Port definitions ----------------
    port def ComponentSupplyPort {
        out item component : Component;
    }
    port def BoardPosePort {
        out item pose : BoardPose;
    }
    port def MotionCommandPort {
        out item command : MotionCommand;
    }
    port def SafetySignalPort {
        out item signal : SafetySignal;
    }
    port def BoardTransferPort {
        inout item board : CircuitBoard;
    }
    port def InspectionResultPort {
        out item result : InspectionResult;
    }
    port def VariantSelectionPort {
        out item selection : VariantSelection;
    }
    port def ProductionReportPort {
        out item report : ProductionReport;
    }

    // ---------------- Internal part definitions ----------------
    part def RobotManipulator {
        // Collaborative robot: picks components and inserts them at the vision-determined pose
        port componentSupply : ~ComponentSupplyPort;
        port boardPose : ~BoardPosePort;
        port motionCommand : ~MotionCommandPort;
        port safetySignal : ~SafetySignalPort;
        port boardHandoff : ~BoardTransferPort;

        // RC-N1: 250 mm/s expressed as 0.25 m/s
        attribute collaborativeSpeedLimit : SpeedValue = 0.25 [m/s];
        // RC-N5: +/-0.1 mm expressed as 0.0001 m
        attribute placementAccuracy : LengthValue = 0.0001 [m];
        // RC-N3
        attribute contactForceLimitStandard : String = "ISO/TS 15066";
    }

    part def VisionSystem {
        port boardPose : BoardPosePort;
        port inspectionResult : InspectionResultPort;
    }

    part def SafetyController {
        port emergencyStopInput : ~SafetySignalPort;
        port personPresence : ~SafetySignalPort;
        port safetySignal : SafetySignalPort;

        // RC-N2: 500 ms expressed as 0.5 s
        attribute emergencyStopResponseTime : DurationValue = 0.5 [s];
    }

    part def BoardTransport {
        port transportCommand : ~MotionCommandPort;
        port boardHandoff : BoardTransferPort;
        port finishedBoardOut : BoardTransferPort;
        port rejectBoardOut : BoardTransferPort;
    }

    part def RejectionStation {
        port inspectionResult : ~InspectionResultPort;
        port rejectedBoardIn : ~BoardTransferPort;
    }

    part def OperatorPanel {
        port variantSelection : VariantSelectionPort;
    }

    part def CellController {
        port variantSelection : ~VariantSelectionPort;
        port inspectionResult : ~InspectionResultPort;
        port motionCommand : MotionCommandPort;
        port transportCommand : MotionCommandPort;
        port productionReport : ProductionReportPort;

        // RC-N4
        attribute cycleTimeLimit : DurationValue = 45 [s];
    }

    // ---------------- External part definitions ----------------
    part def ComponentFeeder {
        port componentSupply : ComponentSupplyPort;
    }

    part def OutfeedConveyor {
        port finishedBoardIn : ~BoardTransferPort;
    }

    part def ExternalMes {
        port productionReportIn : ~ProductionReportPort;
    }

    part def Operator;

    part def EmergencyStopButton {
        port estopSignal : SafetySignalPort;
    }

    part def PresenceSensor {
        port presenceSignal : SafetySignalPort;
    }

    // ---------------- System part definition ----------------
    // External parts are declared here as usages so that the connections
    // between internal and external elements can be expressed in one owner.
    part def CircuitBoardAssemblyCell {
        // Internal components
        part robotManipulator : RobotManipulator;
        part visionSystem : VisionSystem;
        part safetyController : SafetyController;
        part boardTransport : BoardTransport;
        part rejectionStation : RejectionStation;
        part operatorPanel : OperatorPanel;
        part cellController : CellController;

        // External elements (outside the boundary)
        part componentFeeder : ComponentFeeder;
        part outfeedConveyor : OutfeedConveyor;
        part externalMes : ExternalMes;
        part operator : Operator;
        part emergencyStopButton : EmergencyStopButton;
        part presenceSensor : PresenceSensor;

        // Connections
        connect componentFeeder.componentSupply to robotManipulator.componentSupply;
        connect visionSystem.boardPose to robotManipulator.boardPose;
        connect cellController.motionCommand to robotManipulator.motionCommand;
        connect cellController.transportCommand to boardTransport.transportCommand;
        connect boardTransport.boardHandoff to robotManipulator.boardHandoff;
        connect boardTransport.finishedBoardOut to outfeedConveyor.finishedBoardIn;
        connect boardTransport.rejectBoardOut to rejectionStation.rejectedBoardIn;
        connect visionSystem.inspectionResult to rejectionStation.inspectionResult;
        connect visionSystem.inspectionResult to cellController.inspectionResult;
        connect operatorPanel.variantSelection to cellController.variantSelection;
        connect emergencyStopButton.estopSignal to safetyController.emergencyStopInput;
        connect presenceSensor.presenceSignal to safetyController.personPresence;
        connect safetyController.safetySignal to robotManipulator.safetySignal;
        connect cellController.productionReport to externalMes.productionReportIn;
    }

    // ---------------- System usage ----------------
    part circuitBoardAssemblyCell : CircuitBoardAssemblyCell;

    // ---------------- Requirements ----------------
    requirement <'RC-F1'> pickAndInsertComponents {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
    }

    requirement <'RC-F2'> boardPoseMeasurement {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
    }

    requirement <'RC-F3'> missingComponentRejection {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
    }

    requirement <'RC-F4'> outfeedTransport {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
    }

    requirement <'RC-F5'> operatorVariantSelection {
        doc /* The operator shall be able to select the product variant on the operator panel. */
    }

    requirement <'RC-F6'> shiftProductionReport {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
    }

    requirement <'RC-N1'> personSpeedReduction {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        subject robot : RobotManipulator;
        attribute maxSpeed : SpeedValue = 0.25 [m/s];
        require constraint { robot.collaborativeSpeedLimit <= maxSpeed }
    }

    requirement <'RC-N2'> emergencyStopResponse {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        subject safety : SafetyController;
        attribute maxStopTime : DurationValue = 0.5 [s];
        require constraint { safety.emergencyStopResponseTime <= maxStopTime }
    }

    requirement <'RC-N3'> contactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
    }

    requirement <'RC-N4'> cycleTimeBudget {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        subject cell : CellController;
        attribute maxCycleTime : DurationValue = 45 [s];
        require constraint { cell.cycleTimeLimit <= maxCycleTime }
    }

    requirement <'RC-N5'> componentPlacementAccuracy {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        subject robot : RobotManipulator;
        attribute maxDeviation : LengthValue = 0.0001 [m];
        require constraint { robot.placementAccuracy <= maxDeviation }
    }

    // ---------------- Satisfaction ----------------
    satisfy pickAndInsertComponents by circuitBoardAssemblyCell.robotManipulator;

    satisfy boardPoseMeasurement by circuitBoardAssemblyCell.visionSystem;

    satisfy missingComponentRejection by circuitBoardAssemblyCell.visionSystem;
    satisfy missingComponentRejection by circuitBoardAssemblyCell.rejectionStation;

    satisfy outfeedTransport by circuitBoardAssemblyCell.boardTransport;

    satisfy operatorVariantSelection by circuitBoardAssemblyCell.operatorPanel;

    satisfy shiftProductionReport by circuitBoardAssemblyCell.cellController;

    satisfy personSpeedReduction by circuitBoardAssemblyCell.safetyController;
    satisfy personSpeedReduction by circuitBoardAssemblyCell.robotManipulator;

    satisfy emergencyStopResponse by circuitBoardAssemblyCell.safetyController;

    satisfy contactForceLimit by circuitBoardAssemblyCell.robotManipulator;

    satisfy cycleTimeBudget by circuitBoardAssemblyCell.cellController;

    satisfy componentPlacementAccuracy by circuitBoardAssemblyCell.robotManipulator;

    // ---------------- Verification ----------------
    verification verifyPickAndInsert {
        doc /* Method: test. Run pick-and-insert trials from the feeder and confirm components are placed in the board. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify pickAndInsertComponents;
        }
    }

    verification verifyBoardPoseMeasurement {
        doc /* Method: test. Present boards in known poses and confirm the vision system reports pose within tolerance before insertion. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify boardPoseMeasurement;
        }
    }

    verification verifyMissingComponentRejection {
        doc /* Method: test. Insert test boards with deliberately omitted components and confirm each is detected and diverted to rejection. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify missingComponentRejection;
        }
    }

    verification demonstrateOutfeedTransport {
        doc /* Method: demonstration. Demonstrate that good boards reach the outfeed conveyor end to end. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify outfeedTransport;
        }
    }

    verification demonstrateVariantSelection {
        doc /* Method: demonstration. Select each product variant on the operator panel and confirm the cell runs the matching program. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify operatorVariantSelection;
        }
    }

    verification inspectMesReport {
        doc /* Method: inspection. Inspect the shift report received by the MES and compare good and rejected counts against the cell log. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify shiftProductionReport;
        }
    }

    verification testPersonSpeedReduction {
        doc /* Method: test. Trigger the presence sensor and measure robot TCP speed, confirming it does not exceed 250 mm/s. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify personSpeedReduction;
        }
    }

    verification testEmergencyStopResponse {
        doc /* Method: test. Press the emergency stop during motion and measure time to zero robot motion; confirm 500 ms or less. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify emergencyStopResponse;
        }
    }

    verification analyseContactForce {
        doc /* Method: analysis. Analyse robot contact force per body region against ISO/TS 15066 limits, supported by force measurement trials. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify contactForceLimit;
        }
    }

    verification measureCycleTime {
        doc /* Method: test. Measure cycle time over a statistically significant number of boards and confirm 45 s or less per board. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify cycleTimeBudget;
        }
    }

    verification measurePlacementAccuracy {
        doc /* Method: test. Measure placed component positions against nominal and confirm deviation within ±0.1 mm. */
        subject testSubject : CircuitBoardAssemblyCell;
        objective {
            verify componentPlacementAccuracy;
        }
    }
}
```