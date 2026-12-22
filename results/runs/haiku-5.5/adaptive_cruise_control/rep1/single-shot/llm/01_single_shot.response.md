```sysml
package AdaptiveCruiseControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DriverCommand;
    item def DetectionData;
    item def SpeedCommand;
    item def BrakeCommand;
    item def BrakePedalState;
    item def WarningSignal;

    // ---------------- Ports ----------------
    port def DriverPort {
        out item driverCmd : DriverCommand;
    }
    port def RadarPort {
        out item detection : DetectionData;
    }
    port def PowertrainPort {
        out item speedCmd : SpeedCommand;
    }
    port def BrakeCmdPort {
        out item brakeCmd : BrakeCommand;
    }
    port def BrakePedalPort {
        out item pedal : BrakePedalState;
    }
    port def WarningPort {
        out item warning : WarningSignal;
    }

    // ---------------- Part definitions ----------------
    part def DriverInterface {
        port driverOut : DriverPort;
        port warningIn : ~WarningPort;
        attribute selectedTimeGap : Real;   // seconds: 1.0, 1.5 or 2.0
        attribute targetSpeed : SpeedValue;
    }

    part def ForwardRadar {
        port radarOut : RadarPort;
        attribute detectionRange : LengthValue;
    }

    part def AccController {
        port driverIn : ~DriverPort;
        port radarIn : ~RadarPort;
        port warningOut : WarningPort;
        port brakeOut : BrakeCmdPort;
        port pedalIn : ~BrakePedalPort;
        port speedOut : PowertrainPort;
        attribute setSpeed : SpeedValue;
        attribute timeGap : Real;
        attribute commandedDeceleration : Real;   // m/s^2
        attribute reactionTime : DurationValue;
    }

    // Existing vehicle system (brake)
    part def BrakeSystem {
        port brakeIn : ~BrakeCmdPort;
        port pedalOut : BrakePedalPort;
    }

    // Existing vehicle system (powertrain)
    part def Powertrain {
        port accIn : ~PowertrainPort;
    }

    part def AdaptiveCruiseControl {
        part driverInterface : DriverInterface;
        part radar : ForwardRadar;
        part controller : AccController;
        part brakeSystem : BrakeSystem;
        part powertrain : Powertrain;

        connect driverInterface.driverOut to controller.driverIn;
        connect radar.radarOut to controller.radarIn;
        connect controller.warningOut to driverInterface.warningIn;
        connect controller.brakeOut to brakeSystem.brakeIn;
        connect brakeSystem.pedalOut to controller.pedalIn;
        connect controller.speedOut to powertrain.accIn;
    }

    part acc : AdaptiveCruiseControl;

    // ---------------- Requirements ----------------
    requirement <'ACC-01'> setSpeedRange {
        doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
        subject controller : AccController;
        attribute minSetSpeed : SpeedValue = 30 [km/h];
        attribute maxSetSpeed : SpeedValue = 180 [km/h];
        require constraint { controller.setSpeed >= minSetSpeed and controller.setSpeed <= maxSetSpeed }
    }

    requirement <'ACC-02'> maintainSetSpeed {
        doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
    }

    requirement <'ACC-03'> precedingVehicleDetection {
        doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
        subject radar : ForwardRadar;
        attribute requiredRange : LengthValue = 150 [m];
        require constraint { radar.detectionRange >= requiredRange }
    }

    requirement <'ACC-04'> timeGapControl {
        doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
    }

    requirement <'ACC-05'> timeGapSelection {
        doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
        subject driverInterface : DriverInterface;
        require constraint {
            driverInterface.selectedTimeGap == 1.0 or
            driverInterface.selectedTimeGap == 1.5 or
            driverInterface.selectedTimeGap == 2.0
        }
    }

    requirement <'ACC-06'> brakePedalDeactivation {
        doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
    }

    requirement <'ACC-07'> decelerationWarning {
        doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
    }

    requirement <'ACC-08'> decelerationLimit {
        doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s^2. */
        subject controller : AccController;
        attribute maxDeceleration : Real = 3.5;
        require constraint { controller.commandedDeceleration <= maxDeceleration }
    }

    requirement <'ACC-09'> iso26262Development {
        doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
    }

    requirement <'ACC-10'> cutInReactionTime {
        doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
        subject controller : AccController;
        attribute maxReactionTime : DurationValue = 0.3 [s];
        require constraint { controller.reactionTime <= maxReactionTime }
    }

    // ---------------- Satisfaction ----------------
    satisfy setSpeedRange by acc.driverInterface;
    satisfy setSpeedRange by acc.controller;

    satisfy maintainSetSpeed by acc.controller;
    satisfy maintainSetSpeed by acc.powertrain;

    satisfy precedingVehicleDetection by acc.radar;
    satisfy precedingVehicleDetection by acc.controller;

    satisfy timeGapControl by acc.controller;
    satisfy timeGapControl by acc.powertrain;
    satisfy timeGapControl by acc.brakeSystem;

    satisfy timeGapSelection by acc.driverInterface;

    satisfy brakePedalDeactivation by acc.controller;
    satisfy brakePedalDeactivation by acc.brakeSystem;

    satisfy decelerationWarning by acc.controller;
    satisfy decelerationWarning by acc.driverInterface;

    satisfy decelerationLimit by acc.controller;
    satisfy decelerationLimit by acc.brakeSystem;

    satisfy iso26262Development by acc;

    satisfy cutInReactionTime by acc.controller;
    satisfy cutInReactionTime by acc.radar;

    // ---------------- Verification ----------------
    verification setSpeedRangeTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify setSpeedRange;
        }
    }

    verification maintainSetSpeedTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify maintainSetSpeed;
        }
    }

    verification precedingVehicleDetectionTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify precedingVehicleDetection;
        }
    }

    verification timeGapControlTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify timeGapControl;
        }
    }

    verification timeGapSelectionTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify timeGapSelection;
        }
    }

    verification brakePedalDeactivationTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify brakePedalDeactivation;
        }
    }

    verification decelerationWarningTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify decelerationWarning;
        }
    }

    verification decelerationLimitTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify decelerationLimit;
        }
    }

    verification iso26262DevelopmentAssessment {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify iso26262Development;
        }
    }

    verification cutInReactionTimeTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify cutInReactionTime;
        }
    }
}
```