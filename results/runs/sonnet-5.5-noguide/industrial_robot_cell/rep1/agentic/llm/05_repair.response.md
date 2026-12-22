The errors come from using the reserved keywords `variant` and `state` as feature names (lines 56 and 63). I renamed them to `variantChoice` and `safetyState`. No other element needed to change.

```sysml
package PcbInsertionCellModel {
    private import ScalarValues::*;

    // ---------------- Items ----------------
    item def CircuitBoard;
    item def ElectronicComponent;
    item def RobotCommand;
    item def RobotStatus;
    item def SpeedLimitCommand;
    item def SafeStopCommand;
    item def VisionRequest;
    item def BoardPose;
    item def InspectionResult;
    item def TransportCommand;
    item def TransportStatus;
    item def VariantSelection;
    item def CellStatus;
    item def ShiftReport;
    item def SafetyState;
    item def OperatorInput;
    item def PresenceSignal;
    item def EmergencyStopSignal;

    // ---------------- Port definitions ----------------
    port def RobotControlPort {
        out item command : RobotCommand;
        in item status : RobotStatus;
    }
    port def SafetyRobotPort {
        out item speedLimit : SpeedLimitCommand;
        out item safeStop : SafeStopCommand;
    }
    port def ComponentFlowPort {
        out item component : ElectronicComponent;
    }
    port def BoardAccessPort {
        inout item board : CircuitBoard;
        inout item component : ElectronicComponent;
    }
    port def BoardViewPort {
        out item board : CircuitBoard;
    }
    port def VisionControlPort {
        out item request : VisionRequest;
        in item pose : BoardPose;
        in item result : InspectionResult;
    }
    port def TransportControlPort {
        out item command : TransportCommand;
        in item status : TransportStatus;
    }
    port def BoardFlowPort {
        out item board : CircuitBoard;
    }
    port def PanelPort {
        out item variantChoice : VariantSelection;
        in item status : CellStatus;
    }
    port def MesPort {
        out item report : ShiftReport;
    }
    port def SafetyStatePort {
        out item safetyState : SafetyState;
    }
    port def OperatorInteractionPort {
        out item input : OperatorInput;
        in item status : CellStatus;
    }
    port def PresencePort {
        out item presence : PresenceSignal;
    }
    port def EmergencyStopPort {
        out item stop : EmergencyStopSignal;
    }

    // ---------------- Interface definitions ----------------
    interface def RobotControlInterface {
        end controller : RobotControlPort;
        end robot : ~RobotControlPort;
    }
    interface def SafetyRobotInterface {
        end safety : SafetyRobotPort;
        end robot : ~SafetyRobotPort;
    }
    interface def ComponentFlowInterface {
        end supplier : ComponentFlowPort;
        end consumer : ~ComponentFlowPort;
    }
    interface def BoardAccessInterface {
        end robotSide : BoardAccessPort;
        end stationSide : BoardAccessPort;
    }
    interface def BoardViewInterface {
        end viewed : BoardViewPort;
        end viewer : ~BoardViewPort;
    }
    interface def VisionControlInterface {
        end controller : VisionControlPort;
        end vision : ~VisionControlPort;
    }
    interface def TransportControlInterface {
        end controller : TransportControlPort;
        end transport : ~TransportControlPort;
    }
    interface def BoardFlowInterface {
        end source : BoardFlowPort;
        end sink : ~BoardFlowPort;
    }
    interface def PanelInterface {
        end panel : PanelPort;
        end controller : ~PanelPort;
    }
    interface def MesInterface {
        end controller : MesPort;
        end mes : ~MesPort;
    }
    interface def SafetyStateInterface {
        end safety : SafetyStatePort;
        end controller : ~SafetyStatePort;
    }
    interface def OperatorInteractionInterface {
        end operator : OperatorInteractionPort;
        end panel : ~OperatorInteractionPort;
    }
    interface def PresenceInterface {
        end scanner : PresencePort;
        end safety : ~PresencePort;
    }
    interface def EmergencyStopInterface {
        end button : EmergencyStopPort;
        end safety : ~EmergencyStopPort;
    }

    // ---------------- Part definitions ----------------
    part def InsertionRobot {
        doc /* Collaborative robot arm with gripper. Picks components from the feeder and inserts them into the board. Limits speed and contact force in the collaborative zone and stops on a safety command. */
        port controlPort : ~RobotControlPort;
        port safetyIn : ~SafetyRobotPort;
        port componentIn : ~ComponentFlowPort;
        port insertionPort : BoardAccessPort;
        attribute collaborativeSpeedLimit : Real = 250;   // mm/s
        attribute placementAccuracy : Real = 0.1;         // mm
        attribute contactForceLimitStandard : String = "ISO/TS 15066";
    }

    part def ComponentFeeder {
        doc /* Presents components at a defined pick position for the robot. */
        port componentOut : ComponentFlowPort;
    }

    part def BoardVisionSystem {
        doc /* Camera and image processing. Determines board position and orientation before insertion and inspects for missing components after insertion. */
        port boardView : ~BoardViewPort;
        port visionControl : ~VisionControlPort;
    }

    part def BoardTransport {
        doc /* Moves boards into working position, holds them, diverts rejected boards to a reject bin and transfers good boards to the outfeed conveyor. */
        port transportControl : ~TransportControlPort;
        port stationAccess : BoardAccessPort;
        port stationView : BoardViewPort;
        port outfeedPort : BoardFlowPort;
    }

    part def CellController {
        doc /* Sequences the process, applies the selected variant, decides on rejection, counts good and rejected boards and reports them to the MES after each shift. */
        port robotCtrl : RobotControlPort;
        port visionCtrl : VisionControlPort;
        port transportCtrl : TransportControlPort;
        port panelPort : ~PanelPort;
        port mesPort : MesPort;
        port safetyStatusIn : ~SafetyStatePort;
        attribute maxCycleTime : Real = 45;   // s
        attribute goodBoardCount : Integer;
        attribute rejectedBoardCount : Integer;
    }

    part def OperatorPanel {
        doc /* Operator interface for selecting the product variant and showing cell status. */
        port userPort : ~OperatorInteractionPort;
        port controllerPort : PanelPort;
    }

    part def ZoneScanner {
        doc /* Safety-rated sensor that detects a person entering the collaborative zone. */
        port presenceOut : PresencePort;
    }

    part def EmergencyStopButton {
        doc /* Emergency stop push button. */
        port stopOut : EmergencyStopPort;
    }

    part def SafetyController {
        doc /* Safety logic evaluating presence and emergency stop signals; commands speed limit and safe stop directly to the robot and reports safety state. */
        port presenceIn : ~PresencePort;
        port stopIn : ~EmergencyStopPort;
        port robotSafetyOut : SafetyRobotPort;
        port statusOut : SafetyStatePort;
        attribute maxStopTime : Real = 500;               // ms
        attribute collaborativeSpeedLimit : Real = 250;   // mm/s
    }

    // External actors
    part def Operator {
        doc /* External: person who selects the product variant. */
        port panelInteraction : OperatorInteractionPort;
    }
    part def Mes {
        doc /* External: manufacturing execution system receiving shift reports. */
        port reportIn : ~MesPort;
    }
    part def OutfeedConveyor {
        doc /* External: downstream conveyor receiving finished boards. */
        port boardIn : ~BoardFlowPort;
    }

    // ---------------- System ----------------
    part def PcbInsertionCell {
        doc /* Collaborative robotic cell that inserts components into circuit boards. */

        part insertionRobot : InsertionRobot;
        part componentFeeder : ComponentFeeder;
        part boardVision : BoardVisionSystem;
        part boardTransport : BoardTransport;
        part cellController : CellController;
        part operatorPanel : OperatorPanel;
        part zoneScanner : ZoneScanner;
        part emergencyStop : EmergencyStopButton;
        part safetyController : SafetyController;

        // external (outside the system boundary)
        part operator : Operator;
        part mes : Mes;
        part outfeedConveyor : OutfeedConveyor;

        interface robotControlLink : RobotControlInterface
            connect cellController.robotCtrl to insertionRobot.controlPort;
        interface robotSafetyLink : SafetyRobotInterface
            connect safetyController.robotSafetyOut to insertionRobot.safetyIn;
        interface componentSupply : ComponentFlowInterface
            connect componentFeeder.componentOut to insertionRobot.componentIn;
        interface insertionAccess : BoardAccessInterface
            connect insertionRobot.insertionPort to boardTransport.stationAccess;
        interface boardObservation : BoardViewInterface
            connect boardTransport.stationView to boardVision.boardView;
        interface visionControlLink : VisionControlInterface
            connect cellController.visionCtrl to boardVision.visionControl;
        interface transportControlLink : TransportControlInterface
            connect cellController.transportCtrl to boardTransport.transportControl;
        interface outfeedLink : BoardFlowInterface
            connect boardTransport.outfeedPort to outfeedConveyor.boardIn;
        interface panelLink : PanelInterface
            connect operatorPanel.controllerPort to cellController.panelPort;
        interface operatorLink : OperatorInteractionInterface
            connect operator.panelInteraction to operatorPanel.userPort;
        interface mesReportLink : MesInterface
            connect cellController.mesPort to mes.reportIn;
        interface presenceLink : PresenceInterface
            connect zoneScanner.presenceOut to safetyController.presenceIn;
        interface emergencyStopLink : EmergencyStopInterface
            connect emergencyStop.stopOut to safetyController.stopIn;
        interface safetyStatusLink : SafetyStateInterface
            connect safetyController.statusOut to cellController.safetyStatusIn;
    }

    part pcbInsertionCell : PcbInsertionCell;

    // ---------------- Requirements ----------------
    requirement <'RC-F1'> pickAndInsert {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
    }
    requirement <'RC-F2'> boardPoseDetermination {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
    }
    requirement <'RC-F3'> rejectMissingComponent {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
    }
    requirement <'RC-F4'> transportToOutfeed {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
    }
    requirement <'RC-F5'> variantSelection {
        doc /* The operator shall be able to select the product variant on the operator panel. */
    }
    requirement <'RC-F6'> shiftReporting {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
    }
    requirement <'RC-N1'> collaborativeZoneSpeed {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        attribute robotSpeedInCollaborativeZone : Real;   // mm/s
        require constraint { robotSpeedInCollaborativeZone == 250 }
    }
    requirement <'RC-N2'> emergencyStopTime {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        attribute emergencyStopDuration : Real;   // ms
        require constraint { emergencyStopDuration <= 500 }
    }
    requirement <'RC-N3'> contactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
    }
    requirement <'RC-N4'> cycleTimeLimit {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        attribute cycleTimePerBoard : Real;   // s
        require constraint { cycleTimePerBoard <= 45 }
    }
    requirement <'RC-N5'> placementAccuracyReq {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        attribute positionalDeviation : Real;   // mm
        require constraint { positionalDeviation >= -0.1 and positionalDeviation <= 0.1 }
    }

    // ---------------- Allocations (satisfy) ----------------
    satisfy pickAndInsert by pcbInsertionCell.insertionRobot;
    satisfy pickAndInsert by pcbInsertionCell.componentFeeder;

    satisfy boardPoseDetermination by pcbInsertionCell.boardVision;

    satisfy rejectMissingComponent by pcbInsertionCell.boardVision;
    satisfy rejectMissingComponent by pcbInsertionCell.cellController;
    satisfy rejectMissingComponent by pcbInsertionCell.boardTransport;

    satisfy transportToOutfeed by pcbInsertionCell.boardTransport;

    satisfy variantSelection by pcbInsertionCell.operatorPanel;

    satisfy shiftReporting by pcbInsertionCell.cellController;

    satisfy collaborativeZoneSpeed by pcbInsertionCell.zoneScanner;
    satisfy collaborativeZoneSpeed by pcbInsertionCell.safetyController;
    satisfy collaborativeZoneSpeed by pcbInsertionCell.insertionRobot;

    satisfy emergencyStopTime by pcbInsertionCell.emergencyStop;
    satisfy emergencyStopTime by pcbInsertionCell.safetyController;

    satisfy contactForceLimit by pcbInsertionCell.insertionRobot;

    satisfy cycleTimeLimit by pcbInsertionCell.cellController;
    satisfy cycleTimeLimit by pcbInsertionCell.insertionRobot;

    satisfy placementAccuracyReq by pcbInsertionCell.insertionRobot;
    satisfy placementAccuracyReq by pcbInsertionCell.boardVision;

    // ---------------- Verification cases ----------------
    verification def VerifyPickAndInsert {
        doc /* Method: demonstration. Run the cell with a test variant and check that components are picked from the feeder and inserted into the board. */
        subject cell : PcbInsertionCell;
        objective { verify pickAndInsert; }
    }
    verification def VerifyBoardPoseDetection {
        doc /* Method: test. Present boards at varied positions and orientations and compare the reported pose with a reference measurement. */
        subject cell : PcbInsertionCell;
        objective { verify boardPoseDetermination; }
    }
    verification def VerifyMissingComponentReject {
        doc /* Method: test. Run boards with a deliberately omitted component and check that each one is detected and diverted to the reject bin. */
        subject cell : PcbInsertionCell;
        objective { verify rejectMissingComponent; }
    }
    verification def VerifyOutfeedTransport {
        doc /* Method: demonstration. Check that good boards arrive on the outfeed conveyor. */
        subject cell : PcbInsertionCell;
        objective { verify transportToOutfeed; }
    }
    verification def VerifyVariantSelection {
        doc /* Method: demonstration. Select each variant on the operator panel and check that the cell runs that variant. */
        subject cell : PcbInsertionCell;
        objective { verify variantSelection; }
    }
    verification def VerifyShiftReport {
        doc /* Method: test. Run a shift with known good and rejected board counts and compare them with the report received by the MES. */
        subject cell : PcbInsertionCell;
        objective { verify shiftReporting; }
    }
    verification def VerifyCollaborativeSpeed {
        doc /* Method: test. Enter the collaborative zone and measure the robot tool speed, which shall be 250 mm/s. */
        subject cell : PcbInsertionCell;
        objective { verify collaborativeZoneSpeed; }
    }
    verification def VerifyEmergencyStopTime {
        doc /* Method: test. Press the emergency stop during motion and measure the time until all robot motion has stopped, at most 500 ms. */
        subject cell : PcbInsertionCell;
        objective { verify emergencyStopTime; }
    }
    verification def VerifyContactForce {
        doc /* Method: test. Measure contact force and pressure with a calibrated device on the body regions listed in ISO/TS 15066 and compare with the limits. Support with a risk analysis. */
        subject cell : PcbInsertionCell;
        objective { verify contactForceLimit; }
    }
    verification def VerifyCycleTime {
        doc /* Method: test. Measure the cycle time per board over a representative production run. No cycle may exceed 45 s. */
        subject cell : PcbInsertionCell;
        objective { verify cycleTimeLimit; }
    }
    verification def VerifyPlacementAccuracy {
        doc /* Method: test. Measure placed component positions against nominal on a test series. Deviations shall be within ±0.1 mm. */
        subject cell : PcbInsertionCell;
        objective { verify placementAccuracyReq; }
    }
}
```