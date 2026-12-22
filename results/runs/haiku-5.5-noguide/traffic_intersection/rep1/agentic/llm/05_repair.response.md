```sysml
package AdaptiveTrafficSignalControllerModel {

    // ============================================================
    // Items
    // ============================================================
    item def DetectorCount;
    item def TrafficVolume;
    item def DetectorFailureStatus;
    item def PedestrianCall;
    item def TramApproach;
    item def PriorityRequest;
    item def SignalPlan;
    item def SignalPlanStatus;
    item def SignalState;
    item def FixedTimePlanCommand;
    item def FlashingAmberCommand;

    // ============================================================
    // Port definitions
    // Items are declared inout so that a port definition can be used
    // on both ends of a connection; direction is given by the
    // architecture's connection sources and targets.
    // ============================================================
    port def VehicleDetectorPort {
        inout item detectorCount : DetectorCount;
    }

    port def TrafficVolumePort {
        inout item trafficVolume : TrafficVolume;
    }

    port def DetectorFailurePort {
        inout item detectorFailure : DetectorFailureStatus;
    }

    port def PedestrianButtonPort {
        inout item pedestrianCall : PedestrianCall;
    }

    port def PedestrianCallPort {
        inout item pedestrianCall : PedestrianCall;
    }

    port def TramDetectionPort {
        inout item tramApproach : TramApproach;
    }

    port def PriorityRequestPort {
        inout item priorityRequest : PriorityRequest;
    }

    port def ControlModePort {
        inout item signalPlan : SignalPlan;
    }

    port def SignalStatusPort {
        inout item signalPlanStatus : SignalPlanStatus;
    }

    port def SignalOutputPort {
        inout item signalState : SignalState;
    }

    port def SignalHeadPort {
        inout item signalState : SignalState;
        inout item flashingAmberCommand : FlashingAmberCommand;
    }

    port def TmcLinkPort {
        inout item signalPlanStatus : SignalPlanStatus;
        inout item fixedTimePlanCommand : FixedTimePlanCommand;
        inout item detectorCount : DetectorCount;
    }

    port def FixedTimePlanPort {
        inout item fixedTimePlanCommand : FixedTimePlanCommand;
    }

    // ============================================================
    // Requirements
    // Short names carry the original requirement IDs.
    // ============================================================
    requirement <'TS-01'> reqAdaptiveGreenTimes {
        doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
    }

    requirement <'TS-02'> reqPedestrianNextCycle {
        doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
    }

    requirement <'TS-03'> reqTramPriority {
        doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
    }

    requirement <'TS-04'> reqTmcReportingInterval {
        doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
    }

    requirement <'TS-05'> reqRemoteFixedTimeSwitch {
        doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
    }

    requirement <'TS-06'> reqFlashingAmberResponse {
        doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
        subject monitor : ConflictMonitor;
        require constraint { monitor.conflictResponseTime <= 300 }
    }

    requirement <'TS-07'> reqPedestrianGreenDuration {
        doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
        subject sequencer : PhaseSequencer;
        require constraint { sequencer.pedestrianWalkingSpeed == 1.2 }
    }

    requirement <'TS-08'> reqDetectorFailureFallback {
        doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
    }

    requirement <'TS-09'> reqEnvironmentalRange {
        doc /* The equipment shall operate between -25 °C and 60 °C. */
        subject equipment : TrafficSignalController;
        require constraint { equipment.operatingTemperatureMin >= -25 }
        require constraint { equipment.operatingTemperatureMax <= 60 }
    }

    requirement <'TS-10'> reqEn12675Compliance {
        doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
    }

    // ============================================================
    // Internal part definitions (logical functions of the controller)
    // ============================================================
    part def VehicleDetectorInterface {
        port detectorIn : VehicleDetectorPort;
        port volumeOut : TrafficVolumePort;
        port countOut : VehicleDetectorPort;
        port failureOut : DetectorFailurePort;
    }

    part def PedestrianCallHandler {
        port buttonIn : PedestrianButtonPort;
        port callOut : PedestrianCallPort;
    }

    part def TramPriorityHandler {
        port tramIn : TramDetectionPort;
        port priorityOut : PriorityRequestPort;
    }

    part def PhaseSequencer {
        attribute pedestrianWalkingSpeed : ScalarValues::Real = 1.2; // m/s
        port volumeIn : TrafficVolumePort;
        port pedCallIn : PedestrianCallPort;
        port priorityIn : PriorityRequestPort;
        port planIn : ControlModePort;
        port signalOut : SignalOutputPort;
        port statusOut : SignalStatusPort;
    }

    part def ControlModeManager {
        port tmcCommandIn : FixedTimePlanPort;
        port failureIn : DetectorFailurePort;
        port planOut : ControlModePort;
    }

    part def TmcCommunicationGateway {
        attribute reportingInterval : ScalarValues::Real = 1; // minute
        port tmcLink : TmcLinkPort;
        port statusIn : SignalStatusPort;
        port countIn : VehicleDetectorPort;
        port commandOut : FixedTimePlanPort;
    }

    part def ConflictMonitor {
        attribute conflictResponseTime : ScalarValues::Real = 300; // ms
        port signalIn : SignalOutputPort;
        port lampOut : SignalHeadPort;
    }

    // ============================================================
    // Controller equipment
    // ============================================================
    part def TrafficSignalController {
        attribute operatingTemperatureMin : ScalarValues::Real = -25; // °C
        attribute operatingTemperatureMax : ScalarValues::Real = 60;  // °C

        part vehicleDetectorInterface : VehicleDetectorInterface;
        part pedestrianCallHandler : PedestrianCallHandler;
        part tramPriorityHandler : TramPriorityHandler;
        part phaseSequencer : PhaseSequencer;
        part controlModeManager : ControlModeManager;
        part tmcCommunicationGateway : TmcCommunicationGateway;
        part conflictMonitor : ConflictMonitor;
    }

    // ============================================================
    // External part definitions
    // ============================================================
    part def TrafficManagementCentre {
        port tmcLink : TmcLinkPort;
    }

    part def VehicleDetectors {
        port detectorOut : VehicleDetectorPort;
    }

    part def PedestrianPushButton {
        port buttonOut : PedestrianButtonPort;
    }

    part def TramDetector {
        port tramOut : TramDetectionPort;
    }

    part def SignalHeads {
        port lampIn : SignalHeadPort;
    }

    // ============================================================
    // System
    // ============================================================
    part def AdaptiveTrafficSignalController {
        part trafficSignalController : TrafficSignalController;
        part trafficManagementCentre : TrafficManagementCentre;
        part vehicleDetectors : VehicleDetectors;
        part pedestrianPushButton : PedestrianPushButton;
        part tramDetector : TramDetector;
        part signalHeads : SignalHeads;

        // Connections
        connection detectorFeed connect vehicleDetectors.detectorOut to trafficSignalController.vehicleDetectorInterface.detectorIn;
        connection trafficVolumeFeed connect trafficSignalController.vehicleDetectorInterface.volumeOut to trafficSignalController.phaseSequencer.volumeIn;
        connection detectorCountReport connect trafficSignalController.vehicleDetectorInterface.countOut to trafficSignalController.tmcCommunicationGateway.countIn;
        connection detectorFailureFeed connect trafficSignalController.vehicleDetectorInterface.failureOut to trafficSignalController.controlModeManager.failureIn;
        connection pedestrianButtonFeed connect pedestrianPushButton.buttonOut to trafficSignalController.pedestrianCallHandler.buttonIn;
        connection pedestrianCallFeed connect trafficSignalController.pedestrianCallHandler.callOut to trafficSignalController.phaseSequencer.pedCallIn;
        connection tramDetectionFeed connect tramDetector.tramOut to trafficSignalController.tramPriorityHandler.tramIn;
        connection priorityRequestFeed connect trafficSignalController.tramPriorityHandler.priorityOut to trafficSignalController.phaseSequencer.priorityIn;
        connection controlPlanFeed connect trafficSignalController.controlModeManager.planOut to trafficSignalController.phaseSequencer.planIn;
        connection signalStatusReport connect trafficSignalController.phaseSequencer.statusOut to trafficSignalController.tmcCommunicationGateway.statusIn;
        connection signalOutputFeed connect trafficSignalController.phaseSequencer.signalOut to trafficSignalController.conflictMonitor.signalIn;
        connection lampDrive connect trafficSignalController.conflictMonitor.lampOut to signalHeads.lampIn;
        connection tmcLinkConnection connect trafficManagementCentre.tmcLink to trafficSignalController.tmcCommunicationGateway.tmcLink;
        connection fixedTimeCommand connect trafficSignalController.tmcCommunicationGateway.commandOut to trafficSignalController.controlModeManager.tmcCommandIn;

        // Requirement satisfaction (one per allocation)
        satisfy reqAdaptiveGreenTimes by trafficSignalController.phaseSequencer;

        satisfy reqPedestrianNextCycle by trafficSignalController.pedestrianCallHandler;
        satisfy reqPedestrianNextCycle by trafficSignalController.phaseSequencer;

        satisfy reqTramPriority by trafficSignalController.tramPriorityHandler;
        satisfy reqTramPriority by trafficSignalController.phaseSequencer;

        satisfy reqTmcReportingInterval by trafficSignalController.tmcCommunicationGateway;

        satisfy reqRemoteFixedTimeSwitch by trafficSignalController.tmcCommunicationGateway;
        satisfy reqRemoteFixedTimeSwitch by trafficSignalController.controlModeManager;

        satisfy reqFlashingAmberResponse by trafficSignalController.conflictMonitor;

        satisfy reqPedestrianGreenDuration by trafficSignalController.phaseSequencer;

        satisfy reqDetectorFailureFallback by trafficSignalController.vehicleDetectorInterface;
        satisfy reqDetectorFailureFallback by trafficSignalController.controlModeManager;

        satisfy reqEnvironmentalRange by trafficSignalController;

        satisfy reqEn12675Compliance by trafficSignalController.conflictMonitor;
    }

    // ============================================================
    // Verification cases
    // ============================================================
    verification verifyAdaptiveGreenTimes {
        doc /* Method: test. Simulate varying detector volumes and check that green times change in response. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqAdaptiveGreenTimes; }
    }

    verification verifyPedestrianNextCycle {
        doc /* Method: test. Press the pedestrian button in a cycle and confirm the pedestrian phase is served in the next cycle. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqPedestrianNextCycle; }
    }

    verification verifyTramPriority {
        doc /* Method: test. Inject a tram approach and check that the green is extended or advanced for the tram phase. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqTramPriority; }
    }

    verification verifyTmcReportingInterval {
        doc /* Method: test. Monitor the TMC link over a long run and check that status and detector counts arrive every 1 minute. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqTmcReportingInterval; }
    }

    verification verifyRemoteFixedTimeSwitch {
        doc /* Method: demonstration. Send a fixed-time plan command from a TMC test client and confirm the controller switches plans. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqRemoteFixedTimeSwitch; }
    }

    verification verifyFlashingAmberResponse {
        doc /* Method: test. Inject conflicting green signals and measure the time to flashing amber; it must be 300 ms or less. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqFlashingAmberResponse; }
    }

    verification verifyPedestrianGreenDuration {
        doc /* Method: analysis. Check that pedestrian green = crossing distance / 1.2 m/s for all crossings, including the minimum green setting. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqPedestrianGreenDuration; }
    }

    verification verifyDetectorFailureFallback {
        doc /* Method: test. Fail all vehicle detector inputs and confirm the controller falls back to the fixed-time plan. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqDetectorFailureFallback; }
    }

    verification verifyEnvironmentalRange {
        doc /* Method: test. Operate the equipment in a climatic chamber at -25 °C and 60 °C and confirm correct function. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqEnvironmentalRange; }
    }

    verification verifyEn12675Compliance {
        doc /* Method: inspection. Audit the functional-safety evidence (hazard analysis, safety function design, and test records) against EN 12675. */
        subject sut : AdaptiveTrafficSignalController;
        objective { verify reqEn12675Compliance; }
    }
}
```