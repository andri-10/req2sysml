```sysml
package AdaptiveSignalControllerModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and ports ----------------
    item def DetectorCounts;
    item def PedestrianRequest;
    item def TramApproach;
    item def SignalPlanStatus;
    item def FixedTimePlanCommand;

    port def DetectorCountPort {
        out item counts : DetectorCounts;
    }
    port def PedestrianRequestPort {
        out item request : PedestrianRequest;
    }
    port def TramApproachPort {
        out item approach : TramApproach;
    }
    port def TmcPort {
        out item status : SignalPlanStatus;
        in item planCommand : FixedTimePlanCommand;
    }

    // ---------------- Structure ----------------
    part def VehicleDetector {
        port countsOut : DetectorCountPort;
    }

    part def PedestrianPushButton {
        port requestOut : PedestrianRequestPort;
    }

    part def TramDetector {
        port approachOut : TramApproachPort;
    }

    part def SignalPlanManager {
        port countsIn : ~DetectorCountPort;
        port requestIn : ~PedestrianRequestPort;
        port approachIn : ~TramApproachPort;
        attribute designCrossingSpeed : SpeedValue = 1.2 [m/s];
        attribute fixedTimePlanId : String;
    }

    part def ConflictMonitor {
        attribute flashingAmberResponseTime : DurationValue;
    }

    part def TmcGateway {
        port tmcPort : TmcPort;
        attribute reportingPeriod : DurationValue;
    }

    part def AdaptiveSignalController {
        attribute operatingTempMin : TemperatureValue;
        attribute operatingTempMax : TemperatureValue;

        part vehicleDetector : VehicleDetector;
        part pedestrianPushButton : PedestrianPushButton;
        part tramDetector : TramDetector;
        part signalPlanManager : SignalPlanManager;
        part conflictMonitor : ConflictMonitor;
        part tmcGateway : TmcGateway;

        connect vehicleDetector.countsOut to signalPlanManager.countsIn;
        connect pedestrianPushButton.requestOut to signalPlanManager.requestIn;
        connect tramDetector.approachOut to signalPlanManager.approachIn;
    }

    part adaptiveSignalController : AdaptiveSignalController;

    // ---------------- Requirements ----------------
    requirement <'TS-01'> adaptiveGreenTimes {
        doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
    }

    requirement <'TS-02'> pedestrianRequestService {
        doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
    }

    requirement <'TS-03'> tramPriority {
        doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
    }

    requirement <'TS-04'> tmcStatusReporting {
        doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
        subject gateway : TmcGateway;
        attribute maxReportingPeriod : DurationValue = 60 [s];
        require constraint { gateway.reportingPeriod <= maxReportingPeriod }
    }

    requirement <'TS-05'> tmcFixedTimeSwitch {
        doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
    }

    requirement <'TS-06'> flashingAmberOnConflict {
        doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
        subject monitor : ConflictMonitor;
        attribute maxFlashingAmberTime : DurationValue = 0.3 [s];
        require constraint { monitor.flashingAmberResponseTime <= maxFlashingAmberTime }
    }

    requirement <'TS-07'> pedestrianCrossingTime {
        doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
        subject manager : SignalPlanManager;
        attribute requiredCrossingSpeed : SpeedValue = 1.2 [m/s];
        require constraint { manager.designCrossingSpeed <= requiredCrossingSpeed }
    }

    requirement <'TS-08'> detectorFailureFallback {
        doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
    }

    requirement <'TS-09'> operatingTemperatureRange {
        doc /* The equipment shall operate between -25 °C and 60 °C. */
        subject controller : AdaptiveSignalController;
        attribute requiredMinTemp : TemperatureValue = 248.15 [K];
        attribute requiredMaxTemp : TemperatureValue = 333.15 [K];
        require constraint {
            controller.operatingTempMin <= requiredMinTemp and controller.operatingTempMax >= requiredMaxTemp
        }
    }

    requirement <'TS-10'> functionalSafetyCompliance {
        doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
    }

    // ---------------- Satisfaction ----------------
    satisfy adaptiveGreenTimes by adaptiveSignalController.vehicleDetector;
    satisfy adaptiveGreenTimes by adaptiveSignalController.signalPlanManager;

    satisfy pedestrianRequestService by adaptiveSignalController.pedestrianPushButton;
    satisfy pedestrianRequestService by adaptiveSignalController.signalPlanManager;

    satisfy tramPriority by adaptiveSignalController.tramDetector;
    satisfy tramPriority by adaptiveSignalController.signalPlanManager;

    satisfy tmcStatusReporting by adaptiveSignalController.tmcGateway;

    satisfy tmcFixedTimeSwitch by adaptiveSignalController.tmcGateway;
    satisfy tmcFixedTimeSwitch by adaptiveSignalController.signalPlanManager;

    satisfy flashingAmberOnConflict by adaptiveSignalController.conflictMonitor;

    satisfy pedestrianCrossingTime by adaptiveSignalController.signalPlanManager;

    satisfy detectorFailureFallback by adaptiveSignalController.vehicleDetector;
    satisfy detectorFailureFallback by adaptiveSignalController.signalPlanManager;

    satisfy operatingTemperatureRange by adaptiveSignalController;

    satisfy functionalSafetyCompliance by adaptiveSignalController;

    // ---------------- Verification ----------------
    verification verifyAdaptiveGreenTimes {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify adaptiveGreenTimes;
        }
    }

    verification verifyPedestrianRequestService {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify pedestrianRequestService;
        }
    }

    verification verifyTramPriority {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify tramPriority;
        }
    }

    verification verifyTmcStatusReporting {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify tmcStatusReporting;
        }
    }

    verification verifyTmcFixedTimeSwitch {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify tmcFixedTimeSwitch;
        }
    }

    verification verifyFlashingAmberOnConflict {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify flashingAmberOnConflict;
        }
    }

    verification verifyPedestrianCrossingTime {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify pedestrianCrossingTime;
        }
    }

    verification verifyDetectorFailureFallback {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify detectorFailureFallback;
        }
    }

    verification verifyOperatingTemperatureRange {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify operatingTemperatureRange;
        }
    }

    verification verifyFunctionalSafetyCompliance {
        subject testSubject : AdaptiveSignalController;
        objective {
            verify functionalSafetyCompliance;
        }
    }
}
```