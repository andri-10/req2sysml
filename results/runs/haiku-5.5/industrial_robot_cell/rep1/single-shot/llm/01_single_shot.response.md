```sysml
package CollaborativeRobotCellModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def Component;
    item def CircuitBoard;
    item def BoardPose;

    port def ComponentPort {
        out item component : Component;
    }
    port def PosePort {
        out item pose : BoardPose;
    }

    // ---------------- Structure ----------------
    part def Feeder {
        port componentOut : ComponentPort;
    }
    part def VisionSystem {
        port poseOut : PosePort;
    }
    part def InsertionRobot {
        port componentIn : ~ComponentPort;
        port poseIn : ~PosePort;
        attribute collaborativeZoneSpeed : SpeedValue;
        attribute placementTolerance : LengthValue;
    }
    part def EmergencyStop {
        attribute stopTime : TimeValue;
    }
    part def InspectionStation;
    part def OutfeedConveyor;
    part def OperatorPanel;
    part def MesInterface;

    part def AssemblyCell {
        part feeder : Feeder;
        part vision : VisionSystem;
        part robot : InsertionRobot;
        part estop : EmergencyStop;
        part inspection : InspectionStation;
        part outfeed : OutfeedConveyor;
        part panel : OperatorPanel;
        part mes : MesInterface;

        attribute cycleTime : TimeValue;

        connect feeder.componentOut to robot.componentIn;
        connect vision.poseOut to robot.poseIn;
    }

    part cell : AssemblyCell;

    // ---------------- Requirements: functional ----------------
    requirement <'RC-F1'> insertComponent {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
    }

    requirement <'RC-F2'> locateBoard {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
    }

    requirement <'RC-F3'> rejectIncompleteBoard {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
    }

    requirement <'RC-F4'> transportFinishedBoard {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
    }

    requirement <'RC-F5'> selectProductVariant {
        doc /* The operator shall be able to select the product variant on the operator panel. */
    }

    requirement <'RC-F6'> reportShiftCounts {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
    }

    // ---------------- Requirements: non-functional ----------------
    requirement <'RC-N1'> collaborativeZoneSpeedLimit {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        subject robot : InsertionRobot;
        attribute maxCollabSpeed : SpeedValue = 0.25 [m/s];
        require constraint { robot.collaborativeZoneSpeed <= maxCollabSpeed }
    }

    requirement <'RC-N2'> emergencyStopLatency {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        subject estop : EmergencyStop;
        attribute maxStopTime : TimeValue = 0.5 [s];
        require constraint { estop.stopTime <= maxStopTime }
    }

    requirement <'RC-N3'> contactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
    }

    requirement <'RC-N4'> cycleTimeLimit {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        subject cell : AssemblyCell;
        attribute maxCycleTime : TimeValue = 45 [s];
        require constraint { cell.cycleTime <= maxCycleTime }
    }

    requirement <'RC-N5'> placementAccuracy {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        subject robot : InsertionRobot;
        attribute maxPlacementTolerance : LengthValue = 0.0001 [m];
        require constraint { robot.placementTolerance <= maxPlacementTolerance }
    }

    // ---------------- Satisfaction ----------------
    satisfy insertComponent by cell.robot;
    satisfy insertComponent by cell.feeder;

    satisfy locateBoard by cell.vision;

    satisfy rejectIncompleteBoard by cell.inspection;

    satisfy transportFinishedBoard by cell.outfeed;
    satisfy transportFinishedBoard by cell.robot;

    satisfy selectProductVariant by cell.panel;

    satisfy reportShiftCounts by cell.mes;

    satisfy collaborativeZoneSpeedLimit by cell.robot;

    satisfy emergencyStopLatency by cell.estop;

    satisfy contactForceLimit by cell.robot;

    satisfy cycleTimeLimit by cell;

    satisfy placementAccuracy by cell.robot;

    // ---------------- Verification ----------------
    verification functionalAcceptanceTest {
        subject testSubject : AssemblyCell;
        objective {
            verify insertComponent;
            verify locateBoard;
            verify rejectIncompleteBoard;
            verify transportFinishedBoard;
            verify selectProductVariant;
            verify reportShiftCounts;
        }
    }

    verification safetyAcceptanceTest {
        subject testSubject : AssemblyCell;
        objective {
            verify collaborativeZoneSpeedLimit;
            verify emergencyStopLatency;
            verify contactForceLimit;
        }
    }

    verification performanceAcceptanceTest {
        subject testSubject : AssemblyCell;
        objective {
            verify cycleTimeLimit;
            verify placementAccuracy;
        }
    }
}
```