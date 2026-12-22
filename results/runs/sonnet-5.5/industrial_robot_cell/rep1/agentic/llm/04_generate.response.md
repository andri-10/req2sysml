```sysml
package CircuitBoardAssemblyCellModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def ProductVariant;
    item def CellStatus;
    item def BoardPose;
    item def CaptureRequest;
    item def PickPlaceCommand;
    item def InspectionResult;
    item def BoardRouteCommand;
    item def ShiftReport;
    item def OperatorInput;
    item def SafetyCommand;
    item def Component;
    item def CircuitBoard;
    item def PresenceSignal;
    item def EmergencyStopSignal;

    // ---------------- Ports ----------------
    port def VariantPort { out item variantSelection : ProductVariant; }
    port def StatusPort { out item cellStatus : CellStatus; }
    port def VisionDataPort { out item boardPose : BoardPose; }
    port def VisionTriggerPort { out item captureRequest : CaptureRequest; }
    port def RobotCommandPort { out item pickPlaceCommand : PickPlaceCommand; }
    port def InspectionResultPort { out item inspectionResult : InspectionResult; }
    port def HandlingCommandPort { out item routeCommand : BoardRouteCommand; }
    port def ShiftReportPort { out item shiftReport : ShiftReport; }
    port def OperatorInteractionPort { inout item operatorInput : OperatorInput; }
    port def SafetyCommandPort { out item safetyCommand : SafetyCommand; }
    port def ComponentFlowPort { out item componentFlow : Component; }
    port def BoardFlowPort { inout item boardFlow : CircuitBoard; }
    port def PresenceSignalPort { out item presenceSignal : PresenceSignal; }
    port def EmergencyStopPort { out item estopSignal : EmergencyStopSignal; }
    port def OutfeedPort { out item finishedBoard : CircuitBoard; }

    // ---------------- Interfaces ----------------
    interface def VariantInterface {
        end sourceEnd : VariantPort;
        end targetEnd : ~VariantPort;
    }
    interface def StatusInterface {
        end sourceEnd : StatusPort;
        end targetEnd : ~StatusPort;
    }
    interface def VisionDataInterface {
        end sourceEnd : VisionDataPort;
        end targetEnd : ~VisionDataPort;
    }
    interface def VisionTriggerInterface {
        end sourceEnd : VisionTriggerPort;
        end targetEnd : ~VisionTriggerPort;
    }
    interface def RobotCommandInterface {
        end sourceEnd : RobotCommandPort;
        end targetEnd : ~RobotCommandPort;
    }
    interface def InspectionResultInterface {
        end sourceEnd : InspectionResultPort;
        end targetEnd : ~InspectionResultPort;
    }
    interface def HandlingCommandInterface {
        end sourceEnd : HandlingCommandPort;
        end targetEnd : ~HandlingCommandPort;
    }
    interface def ShiftReportInterface {
        end sourceEnd : ShiftReportPort;
        end targetEnd : ~ShiftReportPort;
    }
    interface def OperatorInterface {
        end sourceEnd : OperatorInteractionPort;
        end targetEnd : ~OperatorInteractionPort;
    }
    interface def SafetyCommandInterface {
        end sourceEnd : SafetyCommandPort;
        end targetEnd : ~SafetyCommandPort;
    }
    interface def ComponentFlowInterface {
        end sourceEnd : ComponentFlowPort;
        end targetEnd : ~ComponentFlowPort;
    }
    interface def PresenceInterface {
        end sourceEnd : PresenceSignalPort;
        end targetEnd : ~PresenceSignalPort;
    }
    interface def EmergencyStopInterface {
        end sourceEnd : EmergencyStopPort;
        end targetEnd : ~EmergencyStopPort;
    }
    interface def OutfeedInterface {
        end sourceEnd : OutfeedPort;
        end targetEnd : ~OutfeedPort;
    }

    // ---------------- Part definitions ----------------
    part def CellController {
        port variantIn : ~VariantPort;
        port statusOut : StatusPort;
        port visionIf : ~VisionDataPort;
        port triggerOut : VisionTriggerPort;
        port robotCmd : RobotCommandPort;
        port inspectionIn : ~InspectionResultPort;
        port handlingCmd : HandlingCommandPort;
        port reportOut : ShiftReportPort;
        attribute maxCycleTime : DurationValue = 45 [s];
        attribute goodBoardCount : Integer;
        attribute rejectedBoardCount : Integer;
    }
    part def OperatorPanel {
        port variantOut : VariantPort;
        port statusIn : ~StatusPort;
        port operatorIf : ~OperatorInteractionPort;
    }
    part def RobotArm {
        port cmdIn : ~RobotCommandPort;
        port safetyIn : ~SafetyCommandPort;
        port componentIn : ~ComponentFlowPort;
        port boardIo : BoardFlowPort;
        attribute collaborativeSpeedLimit : SpeedValue = 0.25 [m/s];
        attribute stopResponseTime : DurationValue = 0.5 [s];
        attribute placementAccuracy : LengthValue = 0.0001 [m];
    }
    part def ComponentFeeder {
        port componentOut : ComponentFlowPort;
    }
    part def VisionSystem {
        port triggerIn : ~VisionTriggerPort;
        port poseOut : VisionDataPort;
    }
    part def InsertionInspector {
        port resultOut : InspectionResultPort;
    }
    part def BoardHandler {
        port routeIn : ~HandlingCommandPort;
        port goodBoardOut : OutfeedPort;
    }
    part def SafetyController {
        port zoneIn : ~PresenceSignalPort;
        port estopIn : ~EmergencyStopPort;
        port safetyOut : SafetyCommandPort;
    }
    part def ZoneSensor {
        port presenceOut : PresenceSignalPort;
    }
    part def EmergencyStopButton {
        port estopOut : EmergencyStopPort;
    }
    part def Operator {
        port panelIf : OperatorInteractionPort;
    }
    part def Mes {
        port reportIn : ~ShiftReportPort;
    }
    part def OutfeedConveyor {
        port boardIn : ~OutfeedPort;
    }

    part def CircuitBoardAssemblyCell {
        part cellController : CellController;
        part operatorPanel : OperatorPanel;
        part robotArm : RobotArm;
        part componentFeeder : ComponentFeeder;
        part visionSystem : VisionSystem;
        part insertionInspector : InsertionInspector;
        part boardHandler : BoardHandler;
        part safetyController : SafetyController;
        part zoneSensor : ZoneSensor;
        part emergencyStopButton : EmergencyStopButton;
        // external actors / systems
        part operator : Operator;
        part mes : Mes;
        part outfeedConveyor : OutfeedConveyor;

        interface operatorToPanel : OperatorInterface connect
            sourceEnd ::> operator.panelIf to targetEnd ::> operatorPanel.operatorIf;
        interface variantSelection : VariantInterface connect
            sourceEnd ::> operatorPanel.variantOut to targetEnd ::> cellController.variantIn;
        interface statusToPanel : StatusInterface connect
            sourceEnd ::> cellController.statusOut to targetEnd ::> operatorPanel.statusIn;
        interface visionTrigger : VisionTriggerInterface connect
            sourceEnd ::> cellController.triggerOut to targetEnd ::> visionSystem.triggerIn;
        interface boardPoseFlow : VisionDataInterface connect
            sourceEnd ::> visionSystem.poseOut to targetEnd ::> cellController.visionIf;
        interface robotCommands : RobotCommandInterface connect
            sourceEnd ::> cellController.robotCmd to targetEnd ::> robotArm.cmdIn;
        interface componentSupply : ComponentFlowInterface connect
            sourceEnd ::> componentFeeder.componentOut to targetEnd ::> robotArm.componentIn;
        interface inspectionResult : InspectionResultInterface connect
            sourceEnd ::> insertionInspector.resultOut to targetEnd ::> cellController.inspectionIn;
        interface routeCommands : HandlingCommandInterface connect
            sourceEnd ::> cellController.handlingCmd to targetEnd ::> boardHandler.routeIn;
        interface goodBoardTransport : OutfeedInterface connect
            sourceEnd ::> boardHandler.goodBoardOut to targetEnd ::> outfeedConveyor.boardIn;
        interface shiftReport : ShiftReportInterface connect
            sourceEnd ::> cellController.reportOut to targetEnd ::> mes.reportIn;
        interface presenceDetection : PresenceInterface connect
            sourceEnd ::> zoneSensor.presenceOut to targetEnd ::> safetyController.zoneIn;
        interface emergencyStopSignal : EmergencyStopInterface connect
            sourceEnd ::> emergencyStopButton.estopOut to targetEnd ::> safetyController.estopIn;
        interface safetyCommands : SafetyCommandInterface connect
            sourceEnd ::> safetyController.safetyOut to targetEnd ::> robotArm.safetyIn;
    }

    part circuitBoardAssemblyCell : CircuitBoardAssemblyCell;

    // ---------------- Requirements ----------------
    requirement <'RC-F1'> pickAndInsertComponents {
        doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
    }
    requirement <'RC-F2'> determineBoardPose {
        doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
    }
    requirement <'RC-F3'> rejectMissingComponentBoards {
        doc /* The cell shall reject boards on which a component is missing after insertion. */
    }
    requirement <'RC-F4'> transportToOutfeed {
        doc /* The cell shall transport finished boards to the outfeed conveyor. */
    }
    requirement <'RC-F5'> selectProductVariant {
        doc /* The operator shall be able to select the product variant on the operator panel. */
    }
    requirement <'RC-F6'> reportShiftCounts {
        doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
    }
    requirement <'RC-N1'> collaborativeSpeedReduction {
        doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
        subject robot : RobotArm;
        attribute speedLimit : SpeedValue = 0.25 [m/s];
        require constraint { robot.collaborativeSpeedLimit <= speedLimit }
    }
    requirement <'RC-N2'> emergencyStopResponse {
        doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
        subject robot : RobotArm;
        attribute maxStopTime : DurationValue = 0.5 [s];
        require constraint { robot.stopResponseTime <= maxStopTime }
    }
    requirement <'RC-N3'> contactForceLimit {
        doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
    }
    requirement <'RC-N4'> cycleTimeLimit {
        doc /* The cycle time per board shall not exceed 45 seconds. */
        subject controller : CellController;
        attribute cycleLimit : DurationValue = 45 [s];
        require constraint { controller.maxCycleTime <= cycleLimit }
    }
    requirement <'RC-N5'> placementAccuracyLimit {
        doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
        subject robot : RobotArm;
        attribute accuracyLimit : LengthValue = 0.0001 [m];
        require constraint { robot.placementAccuracy <= accuracyLimit }
    }

    // ---------------- Satisfaction ----------------
    satisfy pickAndInsertComponents by circuitBoardAssemblyCell.robotArm;
    satisfy pickAndInsertComponents by circuitBoardAssemblyCell.componentFeeder;
    satisfy determineBoardPose by circuitBoardAssemblyCell.visionSystem;
    satisfy rejectMissingComponentBoards by circuitBoardAssemblyCell.insertionInspector;
    satisfy rejectMissingComponentBoards by circuitBoardAssemblyCell.boardHandler;
    satisfy transportToOutfeed by circuitBoardAssemblyCell.boardHandler;
    satisfy selectProductVariant by circuitBoardAssemblyCell.operatorPanel;
    satisfy reportShiftCounts by circuitBoardAssemblyCell.cellController;
    satisfy collaborativeSpeedReduction by circuitBoardAssemblyCell.safetyController;
    satisfy collaborativeSpeedReduction by circuitBoardAssemblyCell.zoneSensor;
    satisfy collaborativeSpeedReduction by circuitBoardAssemblyCell.robotArm;
    satisfy emergencyStopResponse by circuitBoardAssemblyCell.emergencyStopButton;
    satisfy emergencyStopResponse by circuitBoardAssemblyCell.safetyController;
    satisfy emergencyStopResponse by circuitBoardAssemblyCell.robotArm;
    satisfy contactForceLimit by circuitBoardAssemblyCell.robotArm;
    satisfy cycleTimeLimit by circuitBoardAssemblyCell.cellController;
    satisfy placementAccuracyLimit by circuitBoardAssemblyCell.robotArm;

    // ---------------- Verification ----------------
    verification pickAndInsertTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify pickAndInsertComponents; }
    }
    verification boardPoseTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify determineBoardPose; }
    }
    verification missingComponentRejectTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify rejectMissingComponentBoards; }
    }
    verification outfeedTransportDemo {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify transportToOutfeed; }
    }
    verification variantSelectionDemo {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify selectProductVariant; }
    }
    verification shiftReportTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify reportShiftCounts; }
    }
    verification collaborativeSpeedTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify collaborativeSpeedReduction; }
    }
    verification emergencyStopTimingTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify emergencyStopResponse; }
    }
    verification contactForceAnalysisAndTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify contactForceLimit; }
    }
    verification cycleTimeTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify cycleTimeLimit; }
    }
    verification placementAccuracyTest {
        subject testSubject : CircuitBoardAssemblyCell;
        objective { verify placementAccuracyLimit; }
    }
}
```