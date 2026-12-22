```sysml
package AdaptiveCruiseControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def SpeedSetting;
    item def DistanceData;
    item def TorqueCommand;
    item def BrakeCommand;
    item def BrakeSignal;
    item def WarningSignal;
    item def DriverInput;

    // ---------------- Ports ----------------
    port def DriverInputPort {
        out item input : DriverInput;
    }
    port def DistancePort {
        out item data : DistanceData;
    }
    port def TorquePort {
        out item command : TorqueCommand;
    }
    port def BrakeCommandPort {
        out item command : BrakeCommand;
    }
    port def BrakePedalPort {
        out item signal : BrakeSignal;
    }
    port def WarningPort {
        out item warning : WarningSignal;
    }

    // ---------------- Structure ----------------
    part def DriverInterface {
        port inputOut : DriverInputPort;
        port brakePedalOut : BrakePedalPort;
        attribute minTargetSpeed : SpeedValue = 30 [km/h];
        attribute maxTargetSpeed : SpeedValue = 180 [km/h];
        attribute targetSpeed : SpeedValue;
        attribute timeGap : TimeValue;
        attribute timeGapOption1 : TimeValue = 1.0 [s];
        attribute timeGapOption2 : TimeValue = 1.5 [s];
        attribute timeGapOption3 : TimeValue = 2.0 [s];
        attribute numberOfTimeGaps : Integer = 3;
    }
    part def RadarSensor {
        port distanceOut : DistancePort;
        attribute detectionRange : LengthValue = 150 [m];
        attribute cutInDetectionTime : DurationValue;
    }
    part def AccController {
        port inputIn : ~DriverInputPort;
        port distanceIn : ~DistancePort;
        port brakePedalIn : ~BrakePedalPort;
        port torqueOut : TorquePort;
        port brakeOut : BrakeCommandPort;
        port warningOut : WarningPort;
        attribute commandedDeceleration : AccelerationValue;
        attribute cutInReactionTime : DurationValue;
        attribute deactivationDelay : DurationValue;
        attribute holdsSetSpeedWithoutTarget : Boolean;
        attribute keepsSelectedTimeGap : Boolean;
        attribute asilLevel : String = "ASIL B";
    }
    part def Powertrain {
        port torqueIn : ~TorquePort;
    }
    part def BrakeSystem {
        port brakeIn : ~BrakeCommandPort;
    }
    part def WarningUnit {
        port warningIn : ~WarningPort;
        attribute acousticWarning : Boolean;
        attribute visualWarning : Boolean;
    }

    part def AdaptiveCruiseControlSystem {
        part driverInterface : DriverInterface;
        part radarSensor : RadarSensor;
        part accController : AccController;
        part powertrain : Powertrain;
        part brakeSystem : BrakeSystem;
        part warningUnit : WarningUnit;

        connect driverInterface.inputOut to accController.inputIn;
        connect driverInterface.brakePedalOut to accController.brakePedalIn;
        connect radarSensor.distanceOut to accController.distanceIn;
        connect accController.torqueOut to powertrain.torqueIn;
        connect accController.brakeOut to brakeSystem.brakeIn;
        connect accController.warningOut to warningUnit.warningIn;
    }

    part adaptiveCruiseControlSystem : AdaptiveCruiseControlSystem;

    // ---------------- Requirements ----------------
    requirement <'ACC-01'> activateAndSetSpeed {
        doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
        subject driverInterface : DriverInterface;
        attribute minSpeed : SpeedValue = 30 [km/h];
        attribute maxSpeed : SpeedValue = 180 [km/h];
        require constraint { driverInterface.minTargetSpeed <= driverInterface.targetSpeed
            and driverInterface.targetSpeed <= driverInterface.maxTargetSpeed }
    }

    requirement <'ACC-02'> maintainSetSpeed {
        doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
        subject accController : AccController;
        require constraint { accController.holdsSetSpeedWithoutTarget }
    }

    requirement <'ACC-03'> detectPrecedingVehicle {
        doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
        subject radarSensor : RadarSensor;
        attribute requiredRange : LengthValue = 150 [m];
        require constraint { radarSensor.detectionRange >= requiredRange }
    }

    requirement <'ACC-04'> keepTimeGap {
        doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
        subject accController : AccController;
        require constraint { accController.keepsSelectedTimeGap }
    }

    requirement <'ACC-05'> selectTimeGap {
        doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
        subject driverInterface : DriverInterface;
        attribute requiredOptions : Integer = 3;
        require constraint { driverInterface.numberOfTimeGaps == requiredOptions }
    }

    requirement <'ACC-06'> deactivateOnBrake {
        doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
        subject accController : AccController;
        attribute maxDelay : DurationValue = 0.1 [s];
        require constraint { accController.deactivationDelay <= maxDelay }
    }

    requirement <'ACC-07'> warnDriver {
        doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
        subject warningUnit : WarningUnit;
        require constraint { warningUnit.acousticWarning and warningUnit.visualWarning }
    }

    requirement <'ACC-08'> limitDeceleration {
        doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s². */
        subject accController : AccController;
        attribute maxDeceleration : AccelerationValue = 3.5 [m/s^2];
        require constraint { accController.commandedDeceleration <= maxDeceleration }
    }

    requirement <'ACC-09'> asilBDevelopment {
        doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
        subject accController : AccController;
        attribute requiredLevel : String = "ASIL B";
        require constraint { accController.asilLevel == requiredLevel }
    }

    requirement <'ACC-10'> cutInReaction {
        doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
        subject accController : AccController;
        attribute maxReaction : DurationValue = 0.3 [s];
        require constraint { accController.cutInReactionTime <= maxReaction }
    }

    // ---------------- Satisfaction ----------------
    satisfy activateAndSetSpeed by adaptiveCruiseControlSystem.driverInterface;
    satisfy activateAndSetSpeed by adaptiveCruiseControlSystem.accController;
    satisfy maintainSetSpeed by adaptiveCruiseControlSystem.accController;
    satisfy maintainSetSpeed by adaptiveCruiseControlSystem.powertrain;
    satisfy detectPrecedingVehicle by adaptiveCruiseControlSystem.radarSensor;
    satisfy keepTimeGap by adaptiveCruiseControlSystem.accController;
    satisfy keepTimeGap by adaptiveCruiseControlSystem.radarSensor;
    satisfy selectTimeGap by adaptiveCruiseControlSystem.driverInterface;
    satisfy deactivateOnBrake by adaptiveCruiseControlSystem.accController;
    satisfy deactivateOnBrake by adaptiveCruiseControlSystem.driverInterface;
    satisfy warnDriver by adaptiveCruiseControlSystem.warningUnit;
    satisfy warnDriver by adaptiveCruiseControlSystem.accController;
    satisfy limitDeceleration by adaptiveCruiseControlSystem.accController;
    satisfy limitDeceleration by adaptiveCruiseControlSystem.brakeSystem;
    satisfy asilBDevelopment by adaptiveCruiseControlSystem.accController;
    satisfy cutInReaction by adaptiveCruiseControlSystem.accController;
    satisfy cutInReaction by adaptiveCruiseControlSystem.radarSensor;

    // ---------------- Verification ----------------
    verification def SetSpeedRangeTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify activateAndSetSpeed;
        }
    }
    verification setSpeedRangeTest : SetSpeedRangeTest;

    verification maintainSpeedTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify maintainSetSpeed;
        }
    }

    verification detectionRangeTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify detectPrecedingVehicle;
        }
    }

    verification timeGapControlTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify keepTimeGap;
            verify selectTimeGap;
        }
    }

    verification brakeDeactivationTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify deactivateOnBrake;
        }
    }

    verification warningTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify warnDriver;
        }
    }

    verification decelerationLimitTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify limitDeceleration;
        }
    }

    verification safetyProcessAudit {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify asilBDevelopment;
        }
    }

    verification cutInReactionTest {
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify cutInReaction;
        }
    }
}
```