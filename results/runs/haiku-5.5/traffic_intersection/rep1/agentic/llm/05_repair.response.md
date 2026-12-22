```sysml
package AdaptiveSignalControllerModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DetectorCount;
    item def DetectorStatus;
    item def VehicleCount;
    item def TramRequest;
    item def PedestrianCall;
    item def SignalPlan;
    item def LampState;
    item def ConflictAlarm;
    item def StatusReport;
    item def RemoteCommand;
    item def OperatingMode;

    // ---------------- Ports ----------------
    port def DetectorInputPort {
        out item detectorCount : DetectorCount;
        out item detectorStatus : DetectorStatus;
    }
    port def VehicleCountPort {
        out item vehicleCount : VehicleCount;
    }
    port def DetectorHealthPort {
        out item detectorStatus : DetectorStatus;
    }
    port def TramPriorityPort {
        out item tramRequest : TramRequest;
    }
    port def PedestrianCallPort {
        out item pedestrianCall : PedestrianCall;
    }
    port def SignalPlanPort {
        out item signalPlan : SignalPlan;
    }
    port def LampCommandPort {
        out item lampState : LampState;
    }
    port def ConflictAlarmPort {
        out item conflictAlarm : ConflictAlarm;
    }
    port def TmcLinkPort {
        out item statusReport : StatusReport;
        out item remoteCommand : RemoteCommand;
    }
    port def ModeCommandPort {
        out item operatingMode : OperatingMode;
    }

    // ---------------- Interface definitions ----------------
    interface def DetectorFeedLink {
        end source : DetectorInputPort;
        end target : ~DetectorInputPort;
    }

    // ---------------- Structure: component types ----------------
    part def AdaptiveSignalController {
        attribute complianceStandard : String = "EN 12675";
    }

    part def ControllerCabinet {
        attribute minOperatingTemperature : Real = -25;
        attribute maxOperatingTemperature : Real = 60;
    }

    part def DetectorInterface {
        port detectorIn : ~DetectorInputPort;
        port vehicleCounts : VehicleCountPort;
        port detectorHealth : DetectorHealthPort;
        port tramRequest : TramPriorityPort;
    }

    part def AdaptivePlanner {
        port vehicleCounts : ~VehicleCountPort;
        port pedestrianRequest : ~PedestrianCallPort;
        port tramPriority : ~TramPriorityPort;
        port signalPlan : SignalPlanPort;
    }

    part def PedestrianPhaseManager {
        attribute pedestrianWalkingSpeed : Real = 1.2;
        port callIn : ~PedestrianCallPort;
        port pedestrianRequest : PedestrianCallPort;
    }

    part def TramPriorityManager {
        port tramIn : ~TramPriorityPort;
        port tramPriority : TramPriorityPort;
    }

    part def OperatingModeSupervisor {
        port detectorHealth : ~DetectorHealthPort;
        port modeCommandIn : ~ModeCommandPort;
        port adaptivePlanIn : ~SignalPlanPort;
        port activePlan : SignalPlanPort;
    }

    part def ConflictMonitor {
        port lampFeedbackIn : ~LampCommandPort;
        port alarmOut : ConflictAlarmPort;
    }

    part def SignalOutputDriver {
        attribute flashingAmberSwitchTime : Real = 300;
        port planIn : ~SignalPlanPort;
        port alarmIn : ~ConflictAlarmPort;
        port lampOut : LampCommandPort;
    }

    part def TmcGateway {
        attribute reportingInterval : Real = 1;
        port tmcLink : TmcLinkPort;
        port vehicleCounts : ~VehicleCountPort;
        port modeCommand : ModeCommandPort;
    }

    part def VehicleDetectors {
        port detectorOut : DetectorInputPort;
    }

    part def PedestrianPushButton {
        port callOut : PedestrianCallPort;
    }

    part def SignalHeads {
        port lampIn : ~LampCommandPort;
        port lampFeedback : LampCommandPort;
    }

    part def TrafficManagementCentre {
        port tmcLink : TmcLinkPort;
    }

    // ---------------- System definition ----------------
    part def AdaptiveSignalControllerSystem {
        part adaptiveSignalController : AdaptiveSignalController;
        part controllerCabinet : ControllerCabinet;
        part detectorInterface : DetectorInterface;
        part adaptivePlanner : AdaptivePlanner;
        part pedestrianPhaseManager : PedestrianPhaseManager;
        part tramPriorityManager : TramPriorityManager;
        part operatingModeSupervisor : OperatingModeSupervisor;
        part conflictMonitor : ConflictMonitor;
        part signalOutputDriver : SignalOutputDriver;
        part tmcGateway : TmcGateway;

        part vehicleDetectors : VehicleDetectors;
        part pedestrianPushButton : PedestrianPushButton;
        part signalHeads : SignalHeads;
        part trafficManagementCentre : TrafficManagementCentre;

        connect vehicleDetectors.detectorOut to detectorInterface.detectorIn;
        connect detectorInterface.vehicleCounts to adaptivePlanner.vehicleCounts;
        connect detectorInterface.vehicleCounts to tmcGateway.vehicleCounts;
        connect detectorInterface.detectorHealth to operatingModeSupervisor.detectorHealth;
        connect detectorInterface.tramRequest to tramPriorityManager.tramIn;
        connect tramPriorityManager.tramPriority to adaptivePlanner.tramPriority;
        connect pedestrianPushButton.callOut to pedestrianPhaseManager.callIn;
        connect pedestrianPhaseManager.pedestrianRequest to adaptivePlanner.pedestrianRequest;
        connect adaptivePlanner.signalPlan to operatingModeSupervisor.adaptivePlanIn;
        connect operatingModeSupervisor.activePlan to signalOutputDriver.planIn;
        connect signalOutputDriver.lampOut to signalHeads.lampIn;
        connect signalHeads.lampFeedback to conflictMonitor.lampFeedbackIn;
        connect conflictMonitor.alarmOut to signalOutputDriver.alarmIn;
        connect tmcGateway.tmcLink to trafficManagementCentre.tmcLink;
        connect tmcGateway.modeCommand to operatingModeSupervisor.modeCommandIn;
    }

    part adaptiveSignalControllerSystem : AdaptiveSignalControllerSystem;

    // ---------------- Requirements ----------------
    requirement <'TS-01'> adaptiveGreenAdaptation {
        doc /* The adaptive signal controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
    }

    requirement <'TS-02'> pedestrianNextCycleService {
        doc /* The adaptive signal controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed. */
    }

    requirement <'TS-03'> tramPriority {
        doc /* The adaptive signal controller shall give priority to approaching trams by extending or advancing their green phase. */
    }

    requirement <'TS-04'> tmcStatusReporting {
        doc /* The adaptive signal controller shall send its signal plan status and detector counts to the traffic management centre (TMC) every minute. */
    }

    requirement <'TS-05'> remoteFixedTimeSwitch {
        doc /* The adaptive signal controller shall allow the external TMC to switch the controller to a predefined fixed-time plan remotely. */
    }

    requirement <'TS-06'> flashingAmberSwitch {
        doc /* The system shall switch all signals to flashing amber within 300 ms when conflicting green signals are detected. */
        subject signalOutputDriver : SignalOutputDriver;
        attribute maxSwitchTime : Real = 300;
        require constraint { signalOutputDriver.flashingAmberSwitchTime <= maxSwitchTime }
    }

    requirement <'TS-07'> pedestrianGreenTimeBasis {
        doc /* The adaptive signal controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s. */
        subject pedestrianPhaseManager : PedestrianPhaseManager;
        attribute designWalkingSpeed : Real = 1.2;
        require constraint { pedestrianPhaseManager.pedestrianWalkingSpeed == designWalkingSpeed }
    }

    requirement <'TS-08'> detectorFailureFallback {
        doc /* If all vehicle detectors fail, the adaptive signal controller shall fall back to the fixed-time plan. */
    }

    requirement <'TS-09'> environmentalOperatingRange {
        doc /* The equipment shall operate at ambient temperatures between -25 °C and 60 °C. */
        subject controllerCabinet : ControllerCabinet;
        attribute minTemperature : Real = -25;
        attribute maxTemperature : Real = 60;
        require constraint { controllerCabinet.minOperatingTemperature >= minTemperature }
        require constraint { controllerCabinet.maxOperatingTemperature <= maxTemperature }
    }

    requirement <'TS-10'> en12675Compliance {
        doc /* The adaptive signal controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
    }

    // ---------------- Satisfaction ----------------
    satisfy adaptiveGreenAdaptation by adaptiveSignalControllerSystem.adaptivePlanner;
    satisfy pedestrianNextCycleService by adaptiveSignalControllerSystem.pedestrianPhaseManager;
    satisfy tramPriority by adaptiveSignalControllerSystem.tramPriorityManager;
    satisfy tmcStatusReporting by adaptiveSignalControllerSystem.tmcGateway;
    satisfy remoteFixedTimeSwitch by adaptiveSignalControllerSystem.tmcGateway;
    satisfy remoteFixedTimeSwitch by adaptiveSignalControllerSystem.operatingModeSupervisor;
    satisfy flashingAmberSwitch by adaptiveSignalControllerSystem.conflictMonitor;
    satisfy flashingAmberSwitch by adaptiveSignalControllerSystem.signalOutputDriver;
    satisfy pedestrianGreenTimeBasis by adaptiveSignalControllerSystem.pedestrianPhaseManager;
    satisfy detectorFailureFallback by adaptiveSignalControllerSystem.operatingModeSupervisor;
    satisfy environmentalOperatingRange by adaptiveSignalControllerSystem.controllerCabinet;
    satisfy en12675Compliance by adaptiveSignalControllerSystem.adaptiveSignalController;

    // ---------------- Verification ----------------
    verification verifyAdaptiveGreenAdaptation {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify adaptiveGreenAdaptation;
        }
    }

    verification verifyPedestrianNextCycleService {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify pedestrianNextCycleService;
        }
    }

    verification verifyTramPriorityResponse {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify tramPriority;
        }
    }

    verification verifyTmcOneMinuteReporting {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify tmcStatusReporting;
        }
    }

    verification verifyRemoteFixedTimeSwitch {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify remoteFixedTimeSwitch;
        }
    }

    verification verifyFlashingAmberSwitchTime {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify flashingAmberSwitch;
        }
    }

    verification verifyPedestrianGreenTimeBasis {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify pedestrianGreenTimeBasis;
        }
    }

    verification verifyDetectorFailureFallback {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify detectorFailureFallback;
        }
    }

    verification verifyEnvironmentalOperatingRange {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify environmentalOperatingRange;
        }
    }

    verification verifyEn12675Compliance {
        subject testSubject : AdaptiveSignalControllerSystem;
        objective {
            verify en12675Compliance;
        }
    }
}
```