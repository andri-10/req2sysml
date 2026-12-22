```sysml
package CobotAssemblyCell {
    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    // ---------- Attribute / item definitions ----------
    attribute def BoardPose {
        attribute x : Real;
        attribute y : Real;
        attribute theta : Real;
    }
    attribute def ShiftReport {
        attribute goodCount : Integer;
        attribute rejectCount : Integer;
    }
    attribute def ProductVariant {
        attribute name : String;
    }
    item def Component;
    item def CircuitBoard;
    item def FinishedBoard :> CircuitBoard;

    // ---------- Port definitions ----------
    port def ComponentPort { in item component : Component; }
    port def BoardFlowPort { item board : CircuitBoard; }
    port def PoseDataPort { out attribute pose : BoardPose; }
    port def VariantPort { out attribute variant : ProductVariant; }
    port def ReportPort { out attribute report : ShiftReport; }
    port def EStopSignalPort { in attribute stop : Boolean; }
    port def PresenceSignalPort { in attribute personInZone : Boolean; }
    port def MotionCmdPort { out attribute stopCmd : Boolean; out attribute speedLimit : Real; }

    // ---------- Part definitions ----------
    part def CollaborativeRobot {
        attribute maxCollaborativeSpeed : Real;      // mm/s
        attribute currentSpeed : Real;               // mm/s
        attribute stopTime : Real;                   // ms
        attribute contactForce : Real;               // N
        attribute contactForceLimit : Real;          // N per ISO/TS 15066
        attribute placementAccuracy : Real;          // mm
        port feederIn : ComponentPort;
        port safetyIn : EStopSignalPort;
        port presenceIn : PresenceSignalPort;
        port poseIn : ~PoseDataPort;
        port boardOut : BoardFlowPort;
    }
    part def Feeder {
        port componentOut : ~ComponentPort;
    }
    part def VisionSystem {
        port poseOut : PoseDataPort;
    }
    part def InspectionStation {
        attribute missingComponentDetected : Boolean;
        port boardIn : ~BoardFlowPort;
        port rejectOut : BoardFlowPort;
        port goodOut : BoardFlowPort;
    }
    part def OutfeedConveyor {
        port boardIn : ~BoardFlowPort;
    }
    part def RejectBin {
        port boardIn : ~BoardFlowPort;
    }
    part def OperatorPanel {
        port variantOut : VariantPort;
    }
    part def EmergencyStopButton {
        port stopOut : ~EStopSignalPort;
    }
    part def PresenceSensor {
        port presenceOut : ~PresenceSignalPort;
    }
    part def CellController {
        attribute cycleTime : Real;                  // s
        attribute goodBoards : Integer;
        attribute rejectedBoards : Integer;
        port variantIn : ~VariantPort;
        port reportOut : ReportPort;
        port poseIn : ~PoseDataPort;
    }
    part def MES {
        port reportIn : ~ReportPort;
    }
    part def Operator;

    part def AssemblyCell {
        attribute cycleTimeLimit : Real = 45;        // s
        attribute accuracyTolerance : Real = 0.1;    // mm
        attribute reducedSpeed : Real = 250;         // mm/s
        attribute eStopTimeLimit : Real = 500;       // ms

        part robot : CollaborativeRobot;
        part feeder : Feeder;
        part vision : VisionSystem;
        part inspection : InspectionStation;
        part outfeed : OutfeedConveyor;
        part rejectBin : RejectBin;
        part panel : OperatorPanel;
        part eStop : EmergencyStopButton;
        part presenceSensor : PresenceSensor;
        part controller : CellController;

        connection feederToRobot connect feeder.componentOut to robot.feederIn;
        connection eStopToRobot connect eStop.stopOut to robot.safetyIn;
        connection presenceToRobot connect presenceSensor.presenceOut to robot.presenceIn;
        connection visionToRobot connect vision.poseOut to robot.poseIn;
        connection robotToInspection connect robot.boardOut to inspection.boardIn;
        connection goodToOutfeed connect inspection.goodOut to outfeed.boardIn;
        connection rejectToBin connect inspection.rejectOut to rejectBin.boardIn;
        connection panelToController connect panel.variantOut to controller.variantIn;
    }

    part def Plant {
        part cell : AssemblyCell;
        part mes : MES;
        part operator : Operator;
        connection reportLink connect cell.controller.reportOut to mes.reportIn;
    }

    // ---------- Requirement definitions ----------
    requirement def CobotRequirement {
        doc /* Base requirement definition for the assembly cell. */
    }

    // ---------- Requirements ----------
    part def RequirementsHolder;

    requirement <'RC-F1'> pickAndInsert : CobotRequirement {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
        subject robot : CollaborativeRobot;
    }
    requirement <'RC-F2'> visionPose : CobotRequirement {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
        subject vision : VisionSystem;
    }
    requirement <'RC-F3'> rejectMissingComponent : CobotRequirement {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
        subject cell : AssemblyCell;
    }
    requirement <'RC-F4'> transportToOutfeed : CobotRequirement {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
        subject cell : AssemblyCell;
    }
    requirement <'RC-F5'> selectVariant : CobotRequirement {
        doc /* The operator shall be able to select the product variant on the operator panel. */
        subject panel : OperatorPanel;
    }
    requirement <'RC-F6'> reportToMES : CobotRequirement {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
        subject cell : AssemblyCell;
    }
    requirement <'RC-N1'> reduceSpeedInZone : CobotRequirement {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        subject robot : CollaborativeRobot;
        attribute reducedSpeed : Real = 250;
        attribute personInZone : Boolean;
        require constraint { personInZone implies robot.currentSpeed <= reducedSpeed }
    }
    requirement <'RC-N2'> emergencyStopTime : CobotRequirement {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        subject robot : CollaborativeRobot;
        attribute maxStopTime : Real = 500;
        require constraint { robot.stopTime <= maxStopTime }
    }
    requirement <'RC-N3'> contactForceLimit : CobotRequirement {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
        subject robot : CollaborativeRobot;
        require constraint { robot.contactForce <= robot.contactForceLimit }
    }
    requirement <'RC-N4'> cycleTimeLimit : CobotRequirement {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        subject controller : CellController;
        attribute maxCycleTime : Real = 45;
        require constraint { controller.cycleTime <= maxCycleTime }
    }
    requirement <'RC-N5'> placementAccuracy : CobotRequirement {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        subject robot : CollaborativeRobot;
        attribute tolerance : Real = 0.1;
        require constraint { robot.placementAccuracy <= tolerance }
    }

    // ---------- Design usage with satisfaction ----------
    part cellSystem : Plant {
        satisfy 'RC-F1' by cell.robot;
        satisfy 'RC-F2' by cell.vision;
        satisfy 'RC-F3' by cell.inspection;
        satisfy 'RC-F4' by cell.outfeed;
        satisfy 'RC-F5' by cell.panel;
        satisfy 'RC-F6' by cell.controller;
        satisfy 'RC-N1' by cell.robot;
        satisfy 'RC-N2' by cell.robot;
        satisfy 'RC-N3' by cell.robot;
        satisfy 'RC-N4' by cell.controller;
        satisfy 'RC-N5' by cell.robot;
    }

    // ---------- Verification cases ----------
    part def TestRig;
    verification def CobotVerification {
        subject sut : AssemblyCell;
        objective { doc /* Verify the associated requirement for the system under test. */ }
    }

    verification def VerifyRCF1 :> CobotVerification {
        objective { verify 'RC-F1'; }
    }
    verification def VerifyRCF2 :> CobotVerification {
        objective { verify 'RC-F2'; }
    }
    verification def VerifyRCF3 :> CobotVerification {
        objective { verify 'RC-F3'; }
    }
    verification def VerifyRCF4 :> CobotVerification {
        objective { verify 'RC-F4'; }
    }
    verification def VerifyRCF5 :> CobotVerification {
        objective { verify 'RC-F5'; }
    }
    verification def VerifyRCF6 :> CobotVerification {
        objective { verify 'RC-F6'; }
    }
    verification def VerifyRCN1 :> CobotVerification {
        objective { verify 'RC-N1'; }
    }
    verification def VerifyRCN2 :> CobotVerification {
        objective { verify 'RC-N2'; }
    }
    verification def VerifyRCN3 :> CobotVerification {
        objective { verify 'RC-N3'; }
    }
    verification def VerifyRCN4 :> CobotVerification {
        objective { verify 'RC-N4'; }
    }
    verification def VerifyRCN5 :> CobotVerification {
        objective { verify 'RC-N5'; }
    }

    verification verifyF1 : VerifyRCF1;
    verification verifyF2 : VerifyRCF2;
    verification verifyF3 : VerifyRCF3;
    verification verifyF4 : VerifyRCF4;
    verification verifyF5 : VerifyRCF5;
    verification verifyF6 : VerifyRCF6;
    verification verifyN1 : VerifyRCN1;
    verification verifyN2 : VerifyRCN2;
    verification verifyN3 : VerifyRCN3;
    verification verifyN4 : VerifyRCN4;
    verification verifyN5 : VerifyRCN5;
}
```