```sysml
package AdaptiveTrafficSignalController {

    // ---------- Basic types ----------
    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    attribute def PlanStatus {
        attribute planId : String;
        attribute mode : ControlMode;
    }
    attribute def DetectorCount {
        attribute detectorId : String;
        attribute count : Integer;
    }
    attribute def StatusReport {
        attribute status : PlanStatus;
        attribute counts : DetectorCount[0..*];
    }
    enum def ControlMode {
        enum adaptive;
        enum fixedTime;
        enum flashingAmber;
    }
    attribute def SignalColour;

    item def PedestrianRequest;
    item def TramApproachNotice;
    item def PlanSwitchCommand;
    item def VehicleCountSignal;

    // ---------- Ports ----------
    port def DetectorPort { out item count : VehicleCountSignal; }
    port def PushButtonPort { out item request : PedestrianRequest; }
    port def TramPort { out item notice : TramApproachNotice; }
    port def TMCStatusPort { out item report : StatusReport; }
    port def TMCCommandPort { in item command : PlanSwitchCommand; }
    port def SignalDrivePort { out item drive : SignalColour; }
    port def ConflictMonitorPort { in item feedback : SignalColour; }

    // ---------- Part definitions ----------
    part def VehicleDetector {
        attribute operational : Boolean;
        port detOut : DetectorPort;
    }
    part def PushButton {
        port btnOut : PushButtonPort;
    }
    part def TramDetector {
        port tramOut : TramPort;
    }
    part def SignalHead {
        port drivePort : ConflictMonitorPort;
    }
    part def PedestrianSignal :> SignalHead {
        attribute crossingLength : LengthValue;
        attribute walkingSpeed : SpeedValue = 1.2 [m/s];
        attribute pedestrianGreenTime : DurationValue;
    }
    part def VehicleSignal :> SignalHead;
    part def TrafficManagementCentre {
        port statusIn : ~TMCStatusPort;
        port commandOut : ~TMCCommandPort;
    }

    part def SignalController {
        attribute mode : ControlMode;
        attribute statusReportPeriod : DurationValue = 60 [s];
        attribute conflictReactionTime : DurationValue;
        attribute minOperatingTemperature : TemperatureValue = -25 [degC];
        attribute maxOperatingTemperature : TemperatureValue = 60 [degC];
        attribute applicableStandard : String = "EN 12675";

        port detectorIn : ~DetectorPort[1..*];
        port buttonIn : ~PushButtonPort[1..*];
        port tramIn : ~TramPort[1..*];
        port tmcStatus : TMCStatusPort;
        port tmcCommand : TMCCommandPort;
        port signalOut : SignalDrivePort[1..*];
        port monitorIn : ~ConflictMonitorPort[1..*];

        action adaptGreenTimes;
        action servePedestrianRequest;
        action prioritiseTram;
        action reportStatus;
        action switchToFixedTime;
        action enterFlashingAmber;
        action fallbackOnDetectorFailure;
    }

    part def Intersection {
        part controller : SignalController;
        part vehicleDetectors : VehicleDetector[1..*];
        part pushButtons : PushButton[1..*];
        part tramDetectors : TramDetector[1..*];
        part vehicleSignals : VehicleSignal[4..*];
        part pedestrianSignals : PedestrianSignal[1..*];
        attribute vehiclesPerDay : Integer = 25000;
    }

    part def TrafficSystem {
        part intersection : Intersection;
        part tmc : TrafficManagementCentre;  // external
        connection tmcStatusLink connect intersection.controller.tmcStatus to tmc.statusIn;
        connection tmcCommandLink connect tmc.commandOut to intersection.controller.tmcCommand;
    }

    part system : TrafficSystem {
        part redefines intersection : Intersection {
            // connections to field devices
            connection detLink connect vehicleDetectors.detOut to controller.detectorIn;
            connection btnLink connect pushButtons.btnOut to controller.buttonIn;
            connection tramLink connect tramDetectors.tramOut to controller.tramIn;
        }
    }

    // ---------- Constraints ----------
    constraint def ConflictReactionLimit {
        in reaction : DurationValue;
        reaction <= 300 [ms]
    }
    constraint def PedestrianGreenAdequate {
        in greenTime : DurationValue;
        in length : LengthValue;
        in speed : SpeedValue;
        greenTime >= length / speed
    }
    constraint def OperatingTemperatureRange {
        in minT : TemperatureValue;
        in maxT : TemperatureValue;
        minT <= -25 [degC] and maxT >= 60 [degC]
    }
    constraint def ReportPeriodLimit {
        in period : DurationValue;
        period <= 60 [s]
    }

    // ---------- Requirements ----------
    requirement def SystemRequirement {
        doc /* Generic requirement */
    }

    requirement <'TS-01'> adaptiveGreenTimes : SystemRequirement {
        doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
    }
    requirement <'TS-02'> pedestrianServiceNextCycle : SystemRequirement {
        doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
    }
    requirement <'TS-03'> tramPriority : SystemRequirement {
        doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
    }
    requirement <'TS-04'> statusReporting : SystemRequirement {
        doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
        attribute reportPeriod : DurationValue;
        require constraint reportPeriodOk : ReportPeriodLimit { in period = reportPeriod; }
    }
    requirement <'TS-05'> remoteFixedTimeSwitch : SystemRequirement {
        doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
    }
    requirement <'TS-06'> conflictFlashingAmber : SystemRequirement {
        doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
        attribute reactionTime : DurationValue;
        require constraint reactionOk : ConflictReactionLimit { in reaction = reactionTime; }
    }
    requirement <'TS-07'> pedestrianGreenDuration : SystemRequirement {
        doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
        attribute greenTime : DurationValue;
        attribute length : LengthValue;
        attribute speed : SpeedValue = 1.2 [m/s];
        require constraint greenOk : PedestrianGreenAdequate {
            in greenTime = greenTime; in length = length; in speed = speed;
        }
    }
    requirement <'TS-08'> detectorFailureFallback : SystemRequirement {
        doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
    }
    requirement <'TS-09'> operatingTemperature : SystemRequirement {
        doc /* The equipment shall operate between -25 °C and 60 °C. */
        attribute minT : TemperatureValue;
        attribute maxT : TemperatureValue;
        require constraint tempOk : OperatingTemperatureRange {
            in minT = minT; in maxT = maxT;
        }
    }
    requirement <'TS-10'> standardCompliance : SystemRequirement {
        doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
    }

    // ---------- Satisfaction ----------
    satisfy requirement <'TS-01'> adaptiveGreenTimesSat : SystemRequirement by system.intersection.controller;
    satisfy adaptiveGreenTimes by system.intersection.controller;
    satisfy pedestrianServiceNextCycle by system.intersection.controller;
    satisfy tramPriority by system.intersection.controller;
    satisfy statusReporting by system.intersection.controller;
    satisfy remoteFixedTimeSwitch by system.intersection.controller;
    satisfy conflictFlashingAmber by system.intersection.controller;
    satisfy pedestrianGreenDuration by system.intersection.pedestrianSignals;
    satisfy detectorFailureFallback by system.intersection.controller;
    satisfy operatingTemperature by system.intersection.controller;
    satisfy standardCompliance by system.intersection.controller;

    // ---------- Verification ----------
    verification def VerificationCase_Base;

    part def TestSubject;

    verification def AdaptiveGreenTest {
        subject sut : SignalController;
        objective { verify adaptiveGreenTimes; }
    }
    verification def PedestrianServiceTest {
        subject sut : SignalController;
        objective { verify pedestrianServiceNextCycle; }
    }
    verification def TramPriorityTest {
        subject sut : SignalController;
        objective { verify tramPriority; }
    }
    verification def StatusReportTest {
        subject sut : SignalController;
        objective { verify statusReporting; }
    }
    verification def RemoteSwitchTest {
        subject sut : SignalController;
        objective { verify remoteFixedTimeSwitch; }
    }
    verification def ConflictReactionTest {
        subject sut : SignalController;
        objective { verify conflictFlashingAmber; }
    }
    verification def PedestrianGreenTest {
        subject sut : PedestrianSignal;
        objective { verify pedestrianGreenDuration; }
    }
    verification def DetectorFailureTest {
        subject sut : SignalController;
        objective { verify detectorFailureFallback; }
    }
    verification def TemperatureTest {
        subject sut : SignalController;
        objective { verify operatingTemperature; }
    }
    verification def StandardComplianceReview {
        subject sut : SignalController;
        objective { verify standardCompliance; }
    }

    // ---------- Verification case usages ----------
    verification adaptiveGreenVC : AdaptiveGreenTest;
    verification pedestrianServiceVC : PedestrianServiceTest;
    verification tramPriorityVC : TramPriorityTest;
    verification statusReportVC : StatusReportTest;
    verification remoteSwitchVC : RemoteSwitchTest;
    verification conflictReactionVC : ConflictReactionTest;
    verification pedestrianGreenVC : PedestrianGreenTest;
    verification detectorFailureVC : DetectorFailureTest;
    verification temperatureVC : TemperatureTest;
    verification standardComplianceVC : StandardComplianceReview;
}
```