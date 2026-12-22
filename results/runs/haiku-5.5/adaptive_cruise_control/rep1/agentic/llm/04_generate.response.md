```sysml
package AdaptiveCruiseControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DriverCommand;
    item def VehicleSignals;
    item def ControlRequest;
    item def AccStatus;
    item def TargetObjectList;
    item def PropulsionCommand;
    item def BrakeCommand;
    item def WarningSignal;

    // ---------------- Port definitions ----------------
    port def DriverCommandPort {
        out item driverCommand : DriverCommand;
    }
    port def VehicleStatusPort {
        out item vehicleSignals : VehicleSignals;
    }
    port def ControlRequestPort {
        out item controlRequest : ControlRequest;
    }
    port def AccStatusPort {
        out item accStatus : AccStatus;
    }
    port def TargetObjectPort {
        out item targetObjects : TargetObjectList;
    }
    port def PropulsionCommandPort {
        out item propulsionCommand : PropulsionCommand;
    }
    port def BrakeCommandPort {
        out item brakeCommand : BrakeCommand;
    }
    port def WarningPort {
        out item warningSignal : WarningSignal;
    }

    // ---------------- Component definitions ----------------
    part def AccController {
        port driverCommands : DriverCommandPort;
        port vehicleStatus : VehicleStatusPort;
        port controlRequest : ControlRequestPort;
        port accStatus : AccStatusPort;

        attribute setSpeedMin : SpeedValue = 30 [km/h];
        attribute setSpeedMax : SpeedValue = 180 [km/h];
        attribute cutInReactionTimeLimit : TimeValue = 0.3 [s];
        attribute asilLevel : String = "B";
    }

    part def SpeedGapController {
        port controlRequest : ~ControlRequestPort;
        port targetData : ~TargetObjectPort;
        port vehicleStatus : ~VehicleStatusPort;
        port propulsionCommand : PropulsionCommandPort;
        port brakeCommand : BrakeCommandPort;
        port warningRequest : WarningPort;

        attribute decelerationLimit : AccelerationValue = 3.5 [m/s^2];
    }

    part def ForwardRadarSensor {
        port targetData : TargetObjectPort;

        attribute detectionRange : LengthValue = 150 [m];
    }

    part def DriverInterface {
        port driverCommands : ~DriverCommandPort;
        port accStatus : ~AccStatusPort;
        port warningRequest : ~WarningPort;

        attribute selectableTimeGaps : String = "1.0, 1.5, 2.0 s";
    }

    part def Driver;
    part def VehicleBus {
        port vehicleSignals : VehicleStatusPort;
    }
    part def VehicleBrakeSystem {
        port brakeCommand : ~BrakeCommandPort;
    }
    part def VehiclePowertrain {
        port propulsionCommand : ~PropulsionCommandPort;
    }

    // ---------------- System definition ----------------
    part def AdaptiveCruiseControl {
        part accController : AccController;
        part speedGapController : SpeedGapController;
        part forwardRadarSensor : ForwardRadarSensor;
        part driverInterface : DriverInterface;
        part driver : Driver;
        part vehicleBus : VehicleBus;
        part vehicleBrakeSystem : VehicleBrakeSystem;
        part vehiclePowertrain : VehiclePowertrain;

        connect driverInterface.driverCommands to accController.driverCommands;
        connect accController.accStatus to driverInterface.accStatus;
        connect accController.controlRequest to speedGapController.controlRequest;
        connect forwardRadarSensor.targetData to speedGapController.targetData;
        connect vehicleBus.vehicleSignals to accController.vehicleStatus;
        connect vehicleBus.vehicleSignals to speedGapController.vehicleStatus;
        connect speedGapController.brakeCommand to vehicleBrakeSystem.brakeCommand;
        connect speedGapController.propulsionCommand to vehiclePowertrain.propulsionCommand;
        connect speedGapController.warningRequest to driverInterface.warningRequest;
    }

    part adaptiveCruiseControl : AdaptiveCruiseControl;

    // ---------------- Requirements ----------------
    requirement <'ACC-01'> activateAndSetSpeed {
        doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
        subject accController : AccController;
        attribute setSpeedMin : SpeedValue = 30 [km/h];
        attribute setSpeedMax : SpeedValue = 180 [km/h];
        require constraint { accController.setSpeedMin >= setSpeedMin }
        require constraint { accController.setSpeedMax <= setSpeedMax }
    }

    requirement <'ACC-02'> maintainSetSpeed {
        doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
    }

    requirement <'ACC-03'> detectPrecedingVehicle {
        doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
        subject forwardRadarSensor : ForwardRadarSensor;
        attribute maxDetectionRange : LengthValue = 150 [m];
        require constraint { forwardRadarSensor.detectionRange <= maxDetectionRange }
    }

    requirement <'ACC-04'> maintainTimeGap {
        doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
    }

    requirement <'ACC-05'> selectTimeGap {
        doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
    }

    requirement <'ACC-06'> deactivateOnBrake {
        doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
    }

    requirement <'ACC-07'> decelerationWarning {
        doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
    }

    requirement <'ACC-08'> decelerationLimit {
        doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s². */
        subject speedGapController : SpeedGapController;
        attribute maxDeceleration : AccelerationValue = 3.5 [m/s^2];
        require constraint { speedGapController.decelerationLimit <= maxDeceleration }
    }

    requirement <'ACC-09'> iso26262Development {
        doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
    }

    requirement <'ACC-10'> cutInReactionTime {
        doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
        subject accController : AccController;
        attribute maxReactionTime : TimeValue = 0.3 [s];
        require constraint { accController.cutInReactionTimeLimit <= maxReactionTime }
    }

    // ---------------- Satisfaction ----------------
    satisfy activateAndSetSpeed by adaptiveCruiseControl.accController;
    satisfy maintainSetSpeed by adaptiveCruiseControl.speedGapController;
    satisfy detectPrecedingVehicle by adaptiveCruiseControl.forwardRadarSensor;
    satisfy maintainTimeGap by adaptiveCruiseControl.speedGapController;
    satisfy selectTimeGap by adaptiveCruiseControl.driverInterface;
    satisfy deactivateOnBrake by adaptiveCruiseControl.accController;
    satisfy decelerationWarning by adaptiveCruiseControl.driverInterface;
    satisfy decelerationLimit by adaptiveCruiseControl.speedGapController;
    satisfy iso26262Development by adaptiveCruiseControl.accController;
    satisfy cutInReactionTime by adaptiveCruiseControl.accController;

    // ---------------- Verification ----------------
    verification setSpeedRangeTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify activateAndSetSpeed;
        }
    }

    verification setSpeedHoldTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify maintainSetSpeed;
        }
    }

    verification radarDetectionRangeTest {
        subject testSubject : ForwardRadarSensor;
        objective {
            verify detectPrecedingVehicle;
        }
    }

    verification timeGapControlTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify maintainTimeGap;
        }
    }

    verification timeGapSelectionInspection {
        subject testSubject : DriverInterface;
        objective {
            verify selectTimeGap;
        }
    }

    verification brakePedalDeactivationTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify deactivateOnBrake;
        }
    }

    verification decelerationWarningTest {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify decelerationWarning;
        }
    }

    verification decelerationLimitAnalysis {
        subject testSubject : SpeedGapController;
        objective {
            verify decelerationLimit;
        }
    }

    verification iso26262ComplianceInspection {
        subject testSubject : AdaptiveCruiseControl;
        objective {
            verify iso26262Development;
        }
    }

    verification cutInReactionTimeTest {
        subject testSubject : AccController;
        objective {
            verify cutInReactionTime;
        }
    }
}
```