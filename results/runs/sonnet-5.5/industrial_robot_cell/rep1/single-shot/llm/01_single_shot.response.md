```sysml
package CollaborativeRobotAssemblyCellModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and ports ----------------
    item def BoardPose;
    item def ProductionReport;
    item def VariantSelection;
    item def StopSignal;

    port def BoardPosePort {
        out item pose : BoardPose;
    }
    port def ReportPort {
        out item report : ProductionReport;
    }
    port def VariantPort {
        out item variant : VariantSelection;
    }
    port def StopPort {
        out item stop : StopSignal;
    }

    // ---------------- Structure ----------------
    part def Feeder {
        attribute componentCount : Integer;
    }

    part def Robot {
        port stopIn : ~StopPort;
        attribute axisCount : Integer = 6;
        attribute collaborativeSpeed : SpeedValue;
        attribute stopTime : DurationValue;
        attribute contactForce : Real;
        attribute placementAccuracy : LengthValue;
    }

    part def VisionSystem {
        port poseOut : BoardPosePort;
        attribute boardDetected : Boolean;
    }

    part def InspectionStation {
        attribute missingComponentDetected : Boolean;
    }

    part def OutfeedConveyor {
        attribute running : Boolean;
    }

    part def OperatorPanel {
        port variantOut : VariantPort;
    }

    part def EmergencyStopButton {
        port stopOut : StopPort;
    }

    part def SafetySystem {
        attribute personInZone : Boolean;
    }

    part def CellController {
        port poseIn : ~BoardPosePort;
        port variantIn : ~VariantPort;
        port reportOut : ReportPort;
        attribute cycleTime : DurationValue;
        attribute goodBoards : Integer;
        attribute rejectedBoards : Integer;
    }

    // Gateway to the external plant MES
    part def MesGateway {
        port reportIn : ~ReportPort;
    }

    part def AssemblyCell {
        part robot : Robot;
        part feeder : Feeder;
        part vision : VisionSystem;
        part inspection : InspectionStation;
        part outfeed : OutfeedConveyor;
        part panel : OperatorPanel;
        part eStop : EmergencyStopButton;
        part safety : SafetySystem;
        part controller : CellController;
        part mesGateway : MesGateway;

        connect vision.poseOut to controller.poseIn;
        connect panel.variantOut to controller.variantIn;
        connect eStop.stopOut to robot.stopIn;
        connect controller.reportOut to mesGateway.reportIn;
    }

    part assemblyCell : AssemblyCell;

    // ---------------- Requirements ----------------
    requirement <'RC-F1'> pickAndInsertComponents {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
    }

    requirement <'RC-F2'> determineBoardPose {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
    }

    requirement <'RC-F3'> rejectIncompleteBoards {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
    }

    requirement <'RC-F4'> transportFinishedBoards {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
    }

    requirement <'RC-F5'> selectProductVariant {
        doc /* The operator shall be able to select the product variant on the operator panel. */
    }

    requirement <'RC-F6'> reportBoardCounts {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
    }

    requirement <'RC-N1'> reduceSpeedInCollaborativeZone {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        subject robotSubject : Robot;
        attribute maxSpeed : SpeedValue = 0.25 [m/s];
        require constraint { robotSubject.collaborativeSpeed <= maxSpeed }
    }

    requirement <'RC-N2'> emergencyStopTime {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        subject robotSubject : Robot;
        attribute maxStopTime : DurationValue = 0.5 [s];
        require constraint { robotSubject.stopTime <= maxStopTime }
    }

    requirement <'RC-N3'> contactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
        subject robotSubject : Robot;
        // Force in newtons, limit value to be taken from ISO/TS 15066 for the body region
        attribute maxContactForce : Real = 140.0;
        require constraint { robotSubject.contactForce <= maxContactForce }
    }

    requirement <'RC-N4'> cycleTimeLimit {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        subject controllerSubject : CellController;
        attribute maxCycleTime : DurationValue = 45 [s];
        require constraint { controllerSubject.cycleTime <= maxCycleTime }
    }

    requirement <'RC-N5'> placementAccuracyLimit {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        subject robotSubject : Robot;
        attribute maxDeviation : LengthValue = 0.0001 [m];
        require constraint { robotSubject.placementAccuracy <= maxDeviation }
    }

    // ---------------- Satisfaction ----------------
    satisfy pickAndInsertComponents by assemblyCell.robot;
    satisfy pickAndInsertComponents by assemblyCell.feeder;
    satisfy determineBoardPose by assemblyCell.vision;
    satisfy rejectIncompleteBoards by assemblyCell.inspection;
    satisfy rejectIncompleteBoards by assemblyCell.controller;
    satisfy transportFinishedBoards by assemblyCell.outfeed;
    satisfy selectProductVariant by assemblyCell.panel;
    satisfy selectProductVariant by assemblyCell.controller;
    satisfy reportBoardCounts by assemblyCell.controller;
    satisfy reportBoardCounts by assemblyCell.mesGateway;
    satisfy reduceSpeedInCollaborativeZone by assemblyCell.robot;
    satisfy reduceSpeedInCollaborativeZone by assemblyCell.safety;
    satisfy emergencyStopTime by assemblyCell.robot;
    satisfy emergencyStopTime by assemblyCell.eStop;
    satisfy contactForceLimit by assemblyCell.robot;
    satisfy cycleTimeLimit by assemblyCell.controller;
    satisfy placementAccuracyLimit by assemblyCell.robot;

    // ---------------- Verification ----------------
    verification pickAndInsertTest {
        subject testSubject : AssemblyCell;
        objective {
            verify pickAndInsertComponents;
        }
    }

    verification boardPoseTest {
        subject testSubject : AssemblyCell;
        objective {
            verify determineBoardPose;
        }
    }

    verification rejectIncompleteBoardsTest {
        subject testSubject : AssemblyCell;
        objective {
            verify rejectIncompleteBoards;
        }
    }

    verification outfeedTransportTest {
        subject testSubject : AssemblyCell;
        objective {
            verify transportFinishedBoards;
        }
    }

    verification variantSelectionTest {
        subject testSubject : AssemblyCell;
        objective {
            verify selectProductVariant;
        }
    }

    verification mesReportTest {
        subject testSubject : AssemblyCell;
        objective {
            verify reportBoardCounts;
        }
    }

    verification collaborativeSpeedTest {
        subject testSubject : AssemblyCell;
        objective {
            verify reduceSpeedInCollaborativeZone;
        }
    }

    verification emergencyStopTest {
        subject testSubject : AssemblyCell;
        objective {
            verify emergencyStopTime;
        }
    }

    verification contactForceTest {
        subject testSubject : AssemblyCell;
        objective {
            verify contactForceLimit;
        }
    }

    verification cycleTimeTest {
        subject testSubject : AssemblyCell;
        objective {
            verify cycleTimeLimit;
        }
    }

    verification placementAccuracyTest {
        subject testSubject : AssemblyCell;
        objective {
            verify placementAccuracyLimit;
        }
    }
}
```