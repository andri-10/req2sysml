```sysml
package TrafficSignalControlSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def VehicleCount;
    item def PedestrianRequest;
    item def TramApproachEvent;
    item def TramPriorityRequest;
    item def ActivePlanSelection;
    item def SignalCommand;
    item def SignalState;
    item def FlashingAmberCommand;
    item def SignalPlanStatus;
    item def DetectorCountSummary;
    item def PlanSwitchCommand;

    // ---------------- Ports ----------------
    port def DetectorDataPort { out item vehicleCount : VehicleCount; }
    port def PedestrianRequestPort { out item pedestrianRequest : PedestrianRequest; }
    port def TramDetectionPort { out item tramApproachEvent : TramApproachEvent; }
    port def TramPriorityPort { out item tramPriorityRequest : TramPriorityRequest; }
    port def PlanSelectionPort { out item activePlanSelection : ActivePlanSelection; }
    port def SignalCommandPort { out item signalCommand : SignalCommand; }
    port def SignalFeedbackPort { out item signalState : SignalState; }
    port def FlashingOverridePort { out item flashingAmberCommand : FlashingAmberCommand; }
    port def StatusReportPort {
        out item signalPlanStatus : SignalPlanStatus;
        out item detectorCountSummary : DetectorCountSummary;
    }
    port def TmcCommandPort { out item planSwitchCommand : PlanSwitchCommand; }
    port def TmcLinkPort {
        inout item signalPlanStatus : SignalPlanStatus;
        inout item detectorCountSummary : DetectorCountSummary;
        inout item planSwitchCommand : PlanSwitchCommand;
    }

    // ---------------- Interfaces ----------------
    interface def DetectorDataInterface {
        end sourceEnd : DetectorDataPort;
        end targetEnd : ~DetectorDataPort;
    }
    interface def PedestrianRequestInterface {
        end sourceEnd : PedestrianRequestPort;
        end targetEnd : ~PedestrianRequestPort;
    }
    interface def TramDetectionInterface {
        end sourceEnd : TramDetectionPort;
        end targetEnd : ~TramDetectionPort;
    }
    interface def TramPriorityInterface {
        end sourceEnd : TramPriorityPort;
        end targetEnd : ~TramPriorityPort;
    }
    interface def PlanSelectionInterface {
        end sourceEnd : PlanSelectionPort;
        end targetEnd : ~PlanSelectionPort;
    }
    interface def SignalCommandInterface {
        end sourceEnd : SignalCommandPort;
        end targetEnd : ~SignalCommandPort;
    }
    interface def SignalFeedbackInterface {
        end sourceEnd : SignalFeedbackPort;
        end targetEnd : ~SignalFeedbackPort;
    }
    interface def FlashingOverrideInterface {
        end sourceEnd : FlashingOverridePort;
        end targetEnd : ~FlashingOverridePort;
    }
    interface def StatusReportInterface {
        end sourceEnd : StatusReportPort;
        end targetEnd : ~StatusReportPort;
    }
    interface def TmcCommandInterface {
        end sourceEnd : TmcCommandPort;
        end targetEnd : ~TmcCommandPort;
    }
    interface def TmcLinkInterface {
        end sourceEnd : TmcLinkPort;
        end targetEnd : ~TmcLinkPort;
    }

    // ---------------- Internal part definitions ----------------
    part def PhaseController {
        port detectorIn : ~DetectorDataPort;
        port pedRequestIn : ~PedestrianRequestPort;
        port tramPriorityIn : ~TramPriorityPort;
        port planIn : ~PlanSelectionPort;
        port signalOut : SignalCommandPort;
        port statusOut : StatusReportPort;
        attribute designWalkingSpeed : SpeedValue = 1.2 [m/s];
    }

    part def SignalPlanManager {
        port detectorHealthIn : ~DetectorDataPort;
        port tmcCommandIn : ~TmcCommandPort;
        port planOut : PlanSelectionPort;
    }

    part def TramPriorityHandler {
        port tramIn : ~TramDetectionPort;
        port priorityOut : TramPriorityPort;
    }

    part def ConflictMonitor {
        port signalStateIn : ~SignalFeedbackPort;
        port flashingOut : FlashingOverridePort;
        attribute maxSwitchToFlashingAmberTime : DurationValue = 0.3 [s];
    }

    part def TmcCommsUnit {
        port statusIn : ~StatusReportPort;
        port commandOut : TmcCommandPort;
        port tmcLink : TmcLinkPort;
        attribute reportingInterval : DurationValue = 1 [min];
    }

    part def SignalController {
        attribute minOperatingTemperatureC : Real = -25;
        attribute maxOperatingTemperatureC : Real = 60;
        attribute complianceStandard : String = "EN 12675";

        part phaseController : PhaseController;
        part signalPlanManager : SignalPlanManager;
        part tramPriorityHandler : TramPriorityHandler;
        part conflictMonitor : ConflictMonitor;
        part tmcCommsUnit : TmcCommsUnit;

        interface priorityHandlerToPhaseController : TramPriorityInterface connect
            sourceEnd ::> tramPriorityHandler.priorityOut to targetEnd ::> phaseController.tramPriorityIn;
        interface planManagerToPhaseController : PlanSelectionInterface connect
            sourceEnd ::> signalPlanManager.planOut to targetEnd ::> phaseController.planIn;
        interface phaseControllerToComms : StatusReportInterface connect
            sourceEnd ::> phaseController.statusOut to targetEnd ::> tmcCommsUnit.statusIn;
        interface commsToPlanManager : TmcCommandInterface connect
            sourceEnd ::> tmcCommsUnit.commandOut to targetEnd ::> signalPlanManager.tmcCommandIn;
    }

    // ---------------- External part definitions ----------------
    part def VehicleDetector {
        port countOut : DetectorDataPort;
    }
    part def PedestrianPushButton {
        port requestOut : PedestrianRequestPort;
    }
    part def TramDetectionSource {
        port approachOut : TramDetectionPort;
    }
    part def SignalHead {
        port commandIn : ~SignalCommandPort;
        port stateOut : SignalFeedbackPort;
        port overrideIn : ~FlashingOverridePort;
    }
    part def TrafficManagementCentre {
        port controllerLink : ~TmcLinkPort;
    }

    // ---------------- System ----------------
    part def TrafficSignalControlSystem {
        part signalController : SignalController;
        part vehicleDetectors : VehicleDetector[1..*];
        part pushButtons : PedestrianPushButton[1..*];
        part tramDetectionSource : TramDetectionSource;
        part signalHeads : SignalHead[1..*];
        part tmc : TrafficManagementCentre;

        interface detectorsToPhaseController : DetectorDataInterface connect
            sourceEnd ::> vehicleDetectors.countOut to targetEnd ::> signalController.phaseController.detectorIn;
        interface detectorsToPlanManager : DetectorDataInterface connect
            sourceEnd ::> vehicleDetectors.countOut to targetEnd ::> signalController.signalPlanManager.detectorHealthIn;
        interface pushButtonsToPhaseController : PedestrianRequestInterface connect
            sourceEnd ::> pushButtons.requestOut to targetEnd ::> signalController.phaseController.pedRequestIn;
        interface tramSourceToPriorityHandler : TramDetectionInterface connect
            sourceEnd ::> tramDetectionSource.approachOut to targetEnd ::> signalController.tramPriorityHandler.tramIn;
        interface phaseControllerToSignalHeads : SignalCommandInterface connect
            sourceEnd ::> signalController.phaseController.signalOut to targetEnd ::> signalHeads.commandIn;
        interface signalHeadsToConflictMonitor : SignalFeedbackInterface connect
            sourceEnd ::> signalHeads.stateOut to targetEnd ::> signalController.conflictMonitor.signalStateIn;
        interface conflictMonitorToSignalHeads : FlashingOverrideInterface connect
            sourceEnd ::> signalController.conflictMonitor.flashingOut to targetEnd ::> signalHeads.overrideIn;
        interface commsToTmc : TmcLinkInterface connect
            sourceEnd ::> signalController.tmcCommsUnit.tmcLink to targetEnd ::> tmc.controllerLink;
    }

    part trafficSignalControlSystem : TrafficSignalControlSystem;

    // ---------------- Requirements ----------------
    requirement <'TS-01'> adaptGreenTimes {
        doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
    }

    requirement <'TS-02'> servePedestrianRequest {
        doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
    }

    requirement <'TS-03'> tramPriority {
        doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
    }

    requirement <'TS-04'> reportToTmc {
        doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
        subject commsUnit : TmcCommsUnit;
        attribute requiredInterval : DurationValue = 1 [min];
        require constraint { commsUnit.reportingInterval == requiredInterval }
    }

    requirement <'TS-05'> remoteFixedTimeSwitch {
        doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
    }

    requirement <'TS-06'> flashingAmberOnConflict {
        doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
        subject monitor : ConflictMonitor;
        attribute maxSwitchTime : DurationValue = 0.3 [s];
        require constraint { monitor.maxSwitchToFlashingAmberTime <= maxSwitchTime }
    }

    requirement <'TS-07'> pedestrianGreenDuration {
        doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
        subject controller : PhaseController;
        attribute requiredWalkingSpeed : SpeedValue = 1.2 [m/s];
        require constraint { controller.designWalkingSpeed == requiredWalkingSpeed }
    }

    requirement <'TS-08'> detectorFailureFallback {
        doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
    }

    requirement <'TS-09'> operatingTemperatureRange {
        doc /* The equipment shall operate between -25 °C and 60 °C. */
        subject equipment : SignalController;
        attribute requiredLowerLimitC : Real = -25;
        attribute requiredUpperLimitC : Real = 60;
        require constraint { equipment.minOperatingTemperatureC <= requiredLowerLimitC }
        require constraint { equipment.maxOperatingTemperatureC >= requiredUpperLimitC }
    }

    requirement <'TS-10'> en12675Compliance {
        doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
    }

    // ---------------- Satisfaction ----------------
    satisfy adaptGreenTimes by trafficSignalControlSystem.signalController.phaseController;
    satisfy servePedestrianRequest by trafficSignalControlSystem.signalController.phaseController;
    satisfy tramPriority by trafficSignalControlSystem.signalController.tramPriorityHandler;
    satisfy reportToTmc by trafficSignalControlSystem.signalController.tmcCommsUnit;
    satisfy remoteFixedTimeSwitch by trafficSignalControlSystem.signalController.signalPlanManager;
    satisfy flashingAmberOnConflict by trafficSignalControlSystem.signalController.conflictMonitor;
    satisfy pedestrianGreenDuration by trafficSignalControlSystem.signalController.phaseController;
    satisfy detectorFailureFallback by trafficSignalControlSystem.signalController.signalPlanManager;
    satisfy operatingTemperatureRange by trafficSignalControlSystem.signalController;
    satisfy en12675Compliance by trafficSignalControlSystem.signalController;

    // ---------------- Verification ----------------
    verification adaptiveGreenTimeTest {
        doc /* Test: simulate varying detector volumes and check that green times change accordingly. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify adaptGreenTimes; }
    }

    verification pedestrianServiceTest {
        doc /* Test: press the push button at different points in the cycle and check that the pedestrian phase is served in the next cycle. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify servePedestrianRequest; }
    }

    verification tramPriorityTest {
        doc /* Test: inject tram approach events at different phase positions and check green extension or advancement. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify tramPriority; }
    }

    verification tmcReportingTest {
        doc /* Test: observe the TMC link and check that status and detector counts arrive every minute. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify reportToTmc; }
    }

    verification remoteFixedTimeSwitchTest {
        doc /* Demonstration: send a plan-switch command from a TMC simulator and show that the controller runs the fixed-time plan. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify remoteFixedTimeSwitch; }
    }

    verification conflictMonitorResponseTest {
        doc /* Test: inject conflicting greens and measure the time to flashing amber on all signals, which must be 300 ms or less. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify flashingAmberOnConflict; }
    }

    verification pedestrianClearanceAnalysis {
        doc /* Analysis: calculate pedestrian green durations from crossing lengths at 1.2 m/s and compare them with the configured values. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify pedestrianGreenDuration; }
    }

    verification detectorFailureFallbackTest {
        doc /* Test: disable all detectors and check that the controller falls back to the fixed-time plan. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify detectorFailureFallback; }
    }

    verification environmentalChamberTest {
        doc /* Test: run functional checks in a climate chamber from -25 °C to 60 °C. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify operatingTemperatureRange; }
    }

    verification en12675ComplianceReview {
        doc /* Inspection: review the design and test evidence against EN 12675. */
        subject testSubject : TrafficSignalControlSystem;
        objective { verify en12675Compliance; }
    }
}
```