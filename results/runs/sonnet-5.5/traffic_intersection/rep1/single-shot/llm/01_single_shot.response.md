```sysml
package TrafficSignalControllerModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DetectorCount;
    item def PedestrianRequest;
    item def TramApproach;
    item def StatusReport;
    item def PlanSwitchCommand;
    item def SignalCommand;

    // ---------------- Ports ----------------
    port def DetectorPort {
        out item count : DetectorCount;
    }
    port def PushButtonPort {
        out item request : PedestrianRequest;
    }
    port def TramPort {
        out item approach : TramApproach;
    }
    port def TmcStatusPort {
        out item status : StatusReport;
    }
    port def TmcCommandPort {
        out item command : PlanSwitchCommand;
    }
    port def SignalPort {
        out item signalCmd : SignalCommand;
    }

    // ---------------- Structure ----------------
    part def VehicleDetector {
        port countOut : DetectorPort;
        attribute failed : Boolean;
    }
    part def PedestrianPushButton {
        port requestOut : PushButtonPort;
    }
    part def TramDetector {
        port approachOut : TramPort;
    }
    part def SignalHead {
        port commandIn : ~SignalPort;
    }
    part def ConflictMonitor {
        attribute switchToFlashingTime : DurationValue;
    }
    part def TmcInterface {
        port statusOut : TmcStatusPort;
        port commandIn : ~TmcCommandPort;
        attribute reportingPeriod : DurationValue;
    }
    part def SignalController {
        port detectorIn : ~DetectorPort;
        port pushButtonIn : ~PushButtonPort;
        port tramIn : ~TramPort;
        port statusOut : TmcStatusPort;
        port commandIn : ~TmcCommandPort;
        port signalOut : SignalPort;
        attribute pedestrianRequestServiceCycles : Integer;
        attribute pedestrianWalkingSpeed : SpeedValue;
        attribute minPedestrianCrossingSpeed : SpeedValue;
        attribute allDetectorsFailedFallback : Boolean;
        attribute adaptiveGreenEnabled : Boolean;
        attribute tramPriorityEnabled : Boolean;
        attribute fixedTimePlanAvailable : Boolean;
        attribute operatingTempMin : TemperatureValue;
        attribute operatingTempMax : TemperatureValue;
        attribute complianceEN12675 : Boolean;
    }
    part def TrafficSignalSystem {
        part controller : SignalController;
        part vehicleDetector : VehicleDetector;
        part pushButton : PedestrianPushButton;
        part tramDetector : TramDetector;
        part signalHead : SignalHead;
        part conflictMonitor : ConflictMonitor;
        part tmcInterface : TmcInterface;

        connect vehicleDetector.countOut to controller.detectorIn;
        connect pushButton.requestOut to controller.pushButtonIn;
        connect tramDetector.approachOut to controller.tramIn;
        connect controller.signalOut to signalHead.commandIn;
        connect controller.statusOut to tmcInterface.statusOut;
        connect tmcInterface.commandIn to controller.commandIn;
    }

    part trafficSignalSystem : TrafficSignalSystem;

    // ---------------- Requirements ----------------
    requirement <'TS-01'> adaptGreenTimes {
        doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
        subject controller : SignalController;
        require constraint { controller.adaptiveGreenEnabled }
    }

    requirement <'TS-02'> servePedestrianRequest {
        doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
        subject controller : SignalController;
        attribute maxCycles : Integer = 1;
        require constraint { controller.pedestrianRequestServiceCycles <= maxCycles }
    }

    requirement <'TS-03'> tramPriority {
        doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
        subject controller : SignalController;
        require constraint { controller.tramPriorityEnabled }
    }

    requirement <'TS-04'> reportToTmc {
        doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
        subject tmcInterface : TmcInterface;
        attribute maxPeriod : DurationValue = 1 [min];
        require constraint { tmcInterface.reportingPeriod <= maxPeriod }
    }

    requirement <'TS-05'> remoteFixedTimeSwitch {
        doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
        subject controller : SignalController;
        require constraint { controller.fixedTimePlanAvailable }
    }

    requirement <'TS-06'> conflictFlashingAmber {
        doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
        subject conflictMonitor : ConflictMonitor;
        attribute maxSwitchTime : DurationValue = 0.3 [s];
        require constraint { conflictMonitor.switchToFlashingTime <= maxSwitchTime }
    }

    requirement <'TS-07'> pedestrianGreenDuration {
        doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
        subject controller : SignalController;
        attribute designWalkingSpeed : SpeedValue = 1.2 [m/s];
        require constraint { controller.minPedestrianCrossingSpeed <= designWalkingSpeed }
    }

    requirement <'TS-08'> detectorFailureFallback {
        doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
        subject controller : SignalController;
        require constraint { controller.allDetectorsFailedFallback }
    }

    requirement <'TS-09'> operatingTemperatureRange {
        doc /* The equipment shall operate between -25 °C and 60 °C. */
        subject controller : SignalController;
        attribute lowLimit : TemperatureValue = 248.15 [K];
        attribute highLimit : TemperatureValue = 333.15 [K];
        require constraint { controller.operatingTempMin <= lowLimit and controller.operatingTempMax >= highLimit }
    }

    requirement <'TS-10'> complyEN12675 {
        doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
        subject controller : SignalController;
        require constraint { controller.complianceEN12675 }
    }

    // ---------------- Satisfaction ----------------
    satisfy adaptGreenTimes by trafficSignalSystem.controller;
    satisfy adaptGreenTimes by trafficSignalSystem.vehicleDetector;
    satisfy servePedestrianRequest by trafficSignalSystem.controller;
    satisfy servePedestrianRequest by trafficSignalSystem.pushButton;
    satisfy tramPriority by trafficSignalSystem.controller;
    satisfy tramPriority by trafficSignalSystem.tramDetector;
    satisfy reportToTmc by trafficSignalSystem.tmcInterface;
    satisfy reportToTmc by trafficSignalSystem.controller;
    satisfy remoteFixedTimeSwitch by trafficSignalSystem.tmcInterface;
    satisfy remoteFixedTimeSwitch by trafficSignalSystem.controller;
    satisfy conflictFlashingAmber by trafficSignalSystem.conflictMonitor;
    satisfy conflictFlashingAmber by trafficSignalSystem.signalHead;
    satisfy pedestrianGreenDuration by trafficSignalSystem.controller;
    satisfy detectorFailureFallback by trafficSignalSystem.controller;
    satisfy detectorFailureFallback by trafficSignalSystem.vehicleDetector;
    satisfy operatingTemperatureRange by trafficSignalSystem.controller;
    satisfy complyEN12675 by trafficSignalSystem.controller;
    satisfy complyEN12675 by trafficSignalSystem.conflictMonitor;

    // ---------------- Verification ----------------
    verification adaptiveControlTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify adaptGreenTimes;
            verify tramPriority;
        }
    }

    verification pedestrianServiceTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify servePedestrianRequest;
            verify pedestrianGreenDuration;
        }
    }

    verification tmcCommunicationTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify reportToTmc;
            verify remoteFixedTimeSwitch;
        }
    }

    verification conflictMonitorTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify conflictFlashingAmber;
        }
    }

    verification detectorFailureTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify detectorFailureFallback;
        }
    }

    verification environmentalTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify operatingTemperatureRange;
        }
    }

    verification complianceTest {
        subject testSubject : TrafficSignalSystem;
        objective {
            verify complyEN12675;
        }
    }
}
```