```sysml
package CollaborativeAssemblyCell {

    import ScalarValues::*;

    // ---------- Items ----------
    item def Component;
    item def CircuitBoard;
    item def VisionResult {
        attribute xPos : Real;      // mm
        attribute yPos : Real;      // mm
        attribute theta : Real;     // deg
    }
    item def ZoneEvent;
    item def StopCommand;
    item def VariantSelection {
        attribute productVariant : String;
    }
    item def ProductionReport {
        attribute goodBoards : Integer;
        attribute rejectedBoards : Integer;
    }

    // ---------- Ports ----------
    port def ComponentOutPort { out item component : Component; }
    port def ComponentInPort { in item component : Component; }

    port def BoardOutPort { out item board : CircuitBoard; }
    port def BoardInPort { in item board : CircuitBoard; }

    port def VisionOutPort { out item visionResult : VisionResult; }
    port def VisionInPort { in item visionResult : VisionResult; }

    port def SafetyOutPort { out item zoneEvent : ZoneEvent; }
    port def SafetyInPort { in item zoneEvent : ZoneEvent; }

    port def StopOutPort { out item stopCmd : StopCommand; }
    port def StopInPort { in item stopCmd : StopCommand; }

    port def SelectionOutPort { out item selection : VariantSelection; }
    port def SelectionInPort { in item selection : VariantSelection; }

    port def ReportOutPort { out item report : ProductionReport; }
    port def ReportInPort { in item report : ProductionReport; }

    // ---------- Part definitions ----------
    part def Robot6Axis {
        attribute collabZoneSpeed : Real;     // mm/s, speed inside collaborative zone
        attribute stopTime : Real;            // ms, time to stop all motion on E-stop
        attribute contactForce : Real;        // N, measured contact force on human body region
        attribute contactForceLimit : Real;   // N, ISO/TS 15066 limit for the body region
        attribute placementError : Real;      // mm, signed positional deviation of placed component
        attribute cycleTime : Real;           // s, cycle time per board

        port componentIn : ComponentInPort;
        port visionIn : VisionInPort;
        port boardOut : BoardOutPort;
        port safetyIn : SafetyInPort;
        port stopIn : StopInPort;
        port selectionIn : SelectionInPort;
    }

    part def Feeder {
        port componentOut : ComponentOutPort;
    }

    part def VisionSystem {
        port visionOut : VisionOutPort;
    }

    part def OutfeedConveyor {
        port boardIn : BoardInPort;
    }

    part def SafetyScanner {
        port safetyOut : SafetyOutPort;
    }

    part def EmergencyStopButton {
        port stopOut : StopOutPort;
    }

    part def OperatorPanel {
        port selectionOut : SelectionOutPort;
    }

    part def MesSystem {
        port reportIn : ReportInPort;
    }

    part def AssemblyCell {
        part robot : Robot6Axis;
        part feeder : Feeder;
        part vision : VisionSystem;
        part outfeed : OutfeedConveyor;
        part scanner : SafetyScanner;
        part estop : EmergencyStopButton;
        part panel : OperatorPanel;

        port mesOut : ReportOutPort;

        connection feederLink connect feeder.componentOut to robot.componentIn;
        connection visionLink connect vision.visionOut to robot.visionIn;
        connection outfeedLink connect robot.boardOut to outfeed.boardIn;
        connection safetyLink connect scanner.safetyOut to robot.safetyIn;
        connection stopLink connect estop.stopOut to robot.stopIn;
        connection selectionLink connect panel.selectionOut to robot.selectionIn;

        // Satisfaction by cell elements
        satisfy rcF1PickAndInsert by robot;
        satisfy rcF2DetermineBoardPose by vision;
        satisfy rcF3RejectMissingComponent by robot;
        satisfy rcF4TransportToOutfeed by outfeed;
        satisfy rcF5SelectVariant by panel;
        satisfy rcN1ReducedSpeedInZone by robot;
        satisfy rcN2EmergencyStop by estop;
        satisfy rcN3ContactForceLimit by robot;
        satisfy rcN4CycleTimeLimit by robot;
        satisfy rcN5PlacementAccuracy by robot;
    }

    part def CellSystem {
        part cell : AssemblyCell;
        part mes : MesSystem;

        connection reportLink connect cell.mesOut to mes.reportIn;

        satisfy rcF6ReportToMes by mes;
    }

    // ---------- Requirements ----------
    requirement <'RC-F1'> rcF1PickAndInsert {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
        subject cell : AssemblyCell;
    }

    requirement <'RC-F2'> rcF2DetermineBoardPose {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
        subject cell : AssemblyCell;
    }

    requirement <'RC-F3'> rcF3RejectMissingComponent {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
        subject cell : AssemblyCell;
    }

    requirement <'RC-F4'> rcF4TransportToOutfeed {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
        subject cell : AssemblyCell;
    }

    requirement <'RC-F5'> rcF5SelectVariant {
        doc /* The operator shall be able to select the product variant on the operator panel. */
        subject cell : AssemblyCell;
    }

    requirement <'RC-F6'> rcF6ReportToMes {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
        subject system : CellSystem;
    }

    requirement <'RC-N1'> rcN1ReducedSpeedInZone {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        subject cell : AssemblyCell;
        require constraint { cell.robot.collabZoneSpeed <= 250 }
    }

    requirement <'RC-N2'> rcN2EmergencyStop {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        subject cell : AssemblyCell;
        require constraint { cell.robot.stopTime <= 500 }
    }

    requirement <'RC-N3'> rcN3ContactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
        subject cell : AssemblyCell;
        require constraint { cell.robot.contactForce <= cell.robot.contactForceLimit }
    }

    requirement <'RC-N4'> rcN4CycleTimeLimit {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        subject cell : AssemblyCell;
        require constraint { cell.robot.cycleTime <= 45 }
    }

    requirement <'RC-N5'> rcN5PlacementAccuracy {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        subject cell : AssemblyCell;
        require constraint { cell.robot.placementError <= 0.1 and cell.robot.placementError >= -0.1 }
    }

    // ---------- Verification cases ----------
    verification verifyRcF1 {
        subject cell : AssemblyCell;
        objective { verify requirement rcF1PickAndInsert; }
    }

    verification verifyRcF2 {
        subject cell : AssemblyCell;
        objective { verify requirement rcF2DetermineBoardPose; }
    }

    verification verifyRcF3 {
        subject cell : AssemblyCell;
        objective { verify requirement rcF3RejectMissingComponent; }
    }

    verification verifyRcF4 {
        subject cell : AssemblyCell;
        objective { verify requirement rcF4TransportToOutfeed; }
    }

    verification verifyRcF5 {
        subject cell : AssemblyCell;
        objective { verify requirement rcF5SelectVariant; }
    }

    verification verifyRcF6 {
        subject system : CellSystem;
        objective { verify requirement rcF6ReportToMes; }
    }

    verification verifyRcN1 {
        subject cell : AssemblyCell;
        objective { verify requirement rcN1ReducedSpeedInZone; }
    }

    verification verifyRcN2 {
        subject cell : AssemblyCell;
        objective { verify requirement rcN2EmergencyStop; }
    }

    verification verifyRcN3 {
        subject cell : AssemblyCell;
        objective { verify requirement rcN3ContactForceLimit; }
    }

    verification verifyRcN4 {
        subject cell : AssemblyCell;
        objective { verify requirement rcN4CycleTimeLimit; }
    }

    verification verifyRcN5 {
        subject cell : AssemblyCell;
        objective { verify requirement rcN5PlacementAccuracy; }
    }
}
```