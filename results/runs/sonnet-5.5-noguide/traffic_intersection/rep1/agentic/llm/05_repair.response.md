```sysml
package TrafficSignalControllerModel {
    private import ScalarValues::*;

    // ---------- Items ----------
    item def VehicleCount;
    item def PedestrianRequest;
    item def PedestrianDemand;
    item def TramApproachMessage;
    item def TramPriorityRequest;
    item def OperatingMode;
    item def ModeCommand;
    item def SignalGroupCommand;
    item def SignalPlanStatus;
    item def DetectorCounts;
    item def StatusReport;
    item def SignalState;
    item def FlashingAmberCommand;
    item def LampDriveCommand;

    // ---------- Port definitions ----------
    port def DetectorDataPort { out item vehicleCount : VehicleCount; }
    port def PedestrianRequestPort { out item pedestrianRequest : PedestrianRequest; }
    port def PedestrianDemandPort { out item pedestrianDemand : PedestrianDemand; }
    port def TramApproachPort { out item tramApproachMessage : TramApproachMessage; }
    port def TramPriorityPort { out item tramPriorityRequest : TramPriorityRequest; }
    port def OperatingModePort { out item operatingMode : OperatingMode; }
    port def ModeCommandPort { out item modeCommand : ModeCommand; }
    port def SignalCommandPort { out item signalGroupCommand : SignalGroupCommand; }
    port def PlanStatusPort {
        out item signalPlanStatus : SignalPlanStatus;
        out item detectorCounts : DetectorCounts;
    }
    port def TmcLinkPort {
        inout item statusReport : StatusReport;
        inout item modeCommand : ModeCommand;
    }
    port def SignalStatePort { out item signalState : SignalState; }
    port def FlashCommandPort { out item flashingAmberCommand : FlashingAmberCommand; }
    port def SignalDrivePort { out item lampDriveCommand : LampDriveCommand; }

    // ---------- Interface definitions ----------
    interface def DetectorDataInterface { end supplier : DetectorDataPort; end consumer : ~DetectorDataPort; }
    interface def PedestrianRequestInterface { end supplier : PedestrianRequestPort; end consumer : ~PedestrianRequestPort; }
    interface def PedestrianDemandInterface { end supplier : PedestrianDemandPort; end consumer : ~PedestrianDemandPort; }
    interface def TramApproachInterface { end supplier : TramApproachPort; end consumer : ~TramApproachPort; }
    interface def TramPriorityInterface { end supplier : TramPriorityPort; end consumer : ~TramPriorityPort; }
    interface def OperatingModeInterface { end supplier : OperatingModePort; end consumer : ~OperatingModePort; }
    interface def ModeCommandInterface { end supplier : ModeCommandPort; end consumer : ~ModeCommandPort; }
    interface def SignalCommandInterface { end supplier : SignalCommandPort; end consumer : ~SignalCommandPort; }
    interface def PlanStatusInterface { end supplier : PlanStatusPort; end consumer : ~PlanStatusPort; }
    interface def TmcLinkInterface { end tmcSide : TmcLinkPort; end gatewaySide : ~TmcLinkPort; }
    interface def SignalStateInterface { end supplier : SignalStatePort; end consumer : ~SignalStatePort; }
    interface def FlashCommandInterface { end supplier : FlashCommandPort; end consumer : ~FlashCommandPort; }
    interface def SignalDriveInterface { end supplier : SignalDrivePort; end consumer : ~SignalDrivePort; }

    // ---------- Part definitions ----------
    part def PhaseController {
        port detectorIn : ~DetectorDataPort;
        port pedDemandIn : ~PedestrianDemandPort;
        port priorityIn : ~TramPriorityPort;
        port modeIn : ~OperatingModePort;
        port commandOut : SignalCommandPort;
        port statusOut : PlanStatusPort;
    }

    part def PedestrianService {
        port requestIn : ~PedestrianRequestPort;
        port demandOut : PedestrianDemandPort;
        attribute designWalkingSpeed : Real = 1.2; // m/s
    }

    part def TramPriorityService {
        port tramIn : ~TramApproachPort;
        port priorityOut : TramPriorityPort;
    }

    part def OperatingModeSupervisor {
        port detectorIn : ~DetectorDataPort;
        port tmcCommandIn : ~ModeCommandPort;
        port modeOut : OperatingModePort;
        attribute fixedTimePlanId : String;
    }

    part def TmcGateway {
        port statusIn : ~PlanStatusPort;
        port tmcLink : ~TmcLinkPort;
        port modeCommandOut : ModeCommandPort;
        attribute reportingInterval : Real = 1; // minute
    }

    part def ConflictMonitor {
        port stateIn : ~SignalStatePort;
        port flashOut : FlashCommandPort;
        attribute maxSwitchOverTime : Real = 300; // ms
    }

    part def SignalOutputStage {
        port commandIn : ~SignalCommandPort;
        port flashIn : ~FlashCommandPort;
        port driveOut : SignalDrivePort;
        port stateOut : SignalStatePort;
    }

    part def ControllerCabinet {
        attribute minOperatingTemperature : Real = -25; // degC
        attribute maxOperatingTemperature : Real = 60;  // degC
    }

    // External parts
    part def VehicleDetector {
        port detectorOut : DetectorDataPort;
    }

    part def PedestrianPushButton {
        port requestOut : PedestrianRequestPort;
    }

    part def TramDetector {
        port tramOut : TramApproachPort;
    }

    part def TrafficManagementCentre {
        port tmcLink : TmcLinkPort;
    }

    part def SignalHead {
        port driveIn : ~SignalDrivePort;
    }

    // ---------- System ----------
    part def TrafficSignalController {
        // Internal parts
        part phaseController : PhaseController;
        part pedestrianService : PedestrianService;
        part tramPriorityService : TramPriorityService;
        part operatingModeSupervisor : OperatingModeSupervisor;
        part tmcGateway : TmcGateway;
        part conflictMonitor : ConflictMonitor;
        part signalOutputStage : SignalOutputStage;
        part controllerCabinet : ControllerCabinet;

        // External parts
        part vehicleDetector : VehicleDetector [1..*];
        part pedestrianPushButton : PedestrianPushButton [1..*];
        part tramDetector : TramDetector [1..*];
        part trafficManagementCentre : TrafficManagementCentre;
        part signalHead : SignalHead [1..*];

        // Connections
        interface detectorToPhaseController : DetectorDataInterface
            connect vehicleDetector.detectorOut to phaseController.detectorIn;
        interface detectorToSupervisor : DetectorDataInterface
            connect vehicleDetector.detectorOut to operatingModeSupervisor.detectorIn;
        interface buttonToPedestrianService : PedestrianRequestInterface
            connect pedestrianPushButton.requestOut to pedestrianService.requestIn;
        interface pedestrianServiceToPhaseController : PedestrianDemandInterface
            connect pedestrianService.demandOut to phaseController.pedDemandIn;
        interface tramDetectorToTramService : TramApproachInterface
            connect tramDetector.tramOut to tramPriorityService.tramIn;
        interface tramServiceToPhaseController : TramPriorityInterface
            connect tramPriorityService.priorityOut to phaseController.priorityIn;
        interface supervisorToPhaseController : OperatingModeInterface
            connect operatingModeSupervisor.modeOut to phaseController.modeIn;
        interface tmcToGateway : TmcLinkInterface
            connect trafficManagementCentre.tmcLink to tmcGateway.tmcLink;
        interface gatewayToSupervisor : ModeCommandInterface
            connect tmcGateway.modeCommandOut to operatingModeSupervisor.tmcCommandIn;
        interface phaseControllerToGateway : PlanStatusInterface
            connect phaseController.statusOut to tmcGateway.statusIn;
        interface phaseControllerToOutputStage : SignalCommandInterface
            connect phaseController.commandOut to signalOutputStage.commandIn;
        interface outputStageToSignalHead : SignalDriveInterface
            connect signalOutputStage.driveOut to signalHead.driveIn;
        interface outputStageToConflictMonitor : SignalStateInterface
            connect signalOutputStage.stateOut to conflictMonitor.stateIn;
        interface conflictMonitorToOutputStage : FlashCommandInterface
            connect conflictMonitor.flashOut to signalOutputStage.flashIn;
    }

    part trafficSignalController : TrafficSignalController;

    // ---------- Requirements ----------
    requirement <'TS-01'> adaptGreenTimes {
        doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
    }

    requirement <'TS-02'> servePedestrianNextCycle {
        doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
    }

    requirement <'TS-03'> tramPriority {
        doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
    }

    requirement <'TS-04'> reportToTmc {
        doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
    }

    requirement <'TS-05'> remoteFixedTimeSwitch {
        doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
    }

    requirement <'TS-06'> flashingAmberOnConflict {
        doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
        attribute switchOverTime : Real; // ms
        require constraint { switchOverTime <= 300 }
    }

    requirement <'TS-07'> pedestrianGreenDuration {
        doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
        attribute walkingSpeed : Real; // m/s
        require constraint { walkingSpeed == 1.2 }
    }

    requirement <'TS-08'> detectorFailureFallback {
        doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
    }

    requirement <'TS-09'> operatingTemperatureRange {
        doc /* The equipment shall operate between -25 °C and 60 °C. */
        attribute minTemperature : Real; // degC
        attribute maxTemperature : Real; // degC
        require constraint { minTemperature == -25 }
        require constraint { maxTemperature == 60 }
    }

    requirement <'TS-10'> en12675Compliance {
        doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
    }

    // ---------- Allocations (satisfy) ----------
    satisfy adaptGreenTimes by trafficSignalController.phaseController;

    satisfy servePedestrianNextCycle by trafficSignalController.pedestrianService;
    satisfy servePedestrianNextCycle by trafficSignalController.phaseController;

    satisfy tramPriority by trafficSignalController.tramPriorityService;
    satisfy tramPriority by trafficSignalController.phaseController;

    satisfy reportToTmc by trafficSignalController.tmcGateway;

    satisfy remoteFixedTimeSwitch by trafficSignalController.tmcGateway;
    satisfy remoteFixedTimeSwitch by trafficSignalController.operatingModeSupervisor;

    satisfy flashingAmberOnConflict by trafficSignalController.conflictMonitor;
    satisfy flashingAmberOnConflict by trafficSignalController.signalOutputStage;

    satisfy pedestrianGreenDuration by trafficSignalController.pedestrianService;

    satisfy detectorFailureFallback by trafficSignalController.operatingModeSupervisor;

    satisfy operatingTemperatureRange by trafficSignalController.controllerCabinet;

    satisfy en12675Compliance by trafficSignalController.conflictMonitor;
    satisfy en12675Compliance by trafficSignalController.signalOutputStage;

    // ---------- Verification ----------
    verification def VerifyAdaptiveGreenTimes {
        doc /* Method: test. Replay varied detector volume profiles in a simulation or hardware-in-the-loop setup. Check that the green times adapt to the volumes. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify adaptGreenTimes; }
    }

    verification def VerifyPedestrianServedNextCycle {
        doc /* Method: test. Press the push button at different points of the cycle. Check that the pedestrian phase is served in the next cycle. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify servePedestrianNextCycle; }
    }

    verification def VerifyTramPriority {
        doc /* Method: test. Inject tram approach messages at different cycle positions. Check green extension or advancement. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify tramPriority; }
    }

    verification def VerifyTmcReporting {
        doc /* Method: test. Monitor the TMC link over several minutes. Check that status and detector counts arrive every minute. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify reportToTmc; }
    }

    verification def VerifyRemoteFixedTimeSwitch {
        doc /* Method: demonstration. Send the fixed-time command from a TMC simulator. Demonstrate the switch to the predefined plan. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify remoteFixedTimeSwitch; }
    }

    verification def VerifyFlashingAmberTiming {
        doc /* Method: test. Inject conflicting greens at the output stage. Measure the time to flashing amber on all signals (at most 300 ms). */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify flashingAmberOnConflict; }
    }

    verification def VerifyPedestrianGreenDuration {
        doc /* Method: analysis. Calculate the minimum pedestrian green from the crossing length at 1.2 m/s. Compare it with the configured green times. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify pedestrianGreenDuration; }
    }

    verification def VerifyDetectorFailureFallback {
        doc /* Method: test. Disconnect or fail all detectors. Check the automatic fall back to the fixed-time plan. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify detectorFailureFallback; }
    }

    verification def VerifyTemperatureRange {
        doc /* Method: test. Run a climatic chamber test from -25 °C to 60 °C with functional checks. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify operatingTemperatureRange; }
    }

    verification def VerifyEn12675Compliance {
        doc /* Method: inspection. Review the design and the safety documentation against EN 12675, including the independent monitoring concept. */
        subject controllerUnderTest : TrafficSignalController;
        objective { verify en12675Compliance; }
    }
}
```