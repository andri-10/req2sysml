```sysml
package AdaptiveCruiseControlSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DriverInput;
    item def WarningSignal;
    item def AccSettings;
    item def WarningRequest;
    item def ReflectedSignal;
    item def ObjectList;
    item def VehicleState;
    item def TargetInfo;
    item def AccelerationDemand;
    item def AccStatus;
    item def ActuationCommand;

    // ---------------- Ports ----------------
    port def DriverInputPort { out item driverInput : DriverInput; }
    port def DriverWarningPort { out item warningSignal : WarningSignal; }
    port def AccSettingsPort { out item accSettings : AccSettings; }
    port def WarningRequestPort { out item warningRequest : WarningRequest; }
    port def EnvironmentPort { out item reflectedSignal : ReflectedSignal; }
    port def ObjectListPort { out item objectList : ObjectList; }
    port def VehicleStatePort { out item vehicleState : VehicleState; }
    port def TargetPort { out item targetInfo : TargetInfo; }
    port def AccelerationDemandPort { out item accelerationDemand : AccelerationDemand; }
    port def AccStatusPort { out item accStatus : AccStatus; }
    port def ActuationCommandPort { out item actuationCommand : ActuationCommand; }

    // ---------------- Interfaces ----------------
    interface def DriverInputInterface {
        end sourceEnd : DriverInputPort;
        end targetEnd : ~DriverInputPort;
    }
    interface def DriverWarningInterface {
        end sourceEnd : DriverWarningPort;
        end targetEnd : ~DriverWarningPort;
    }
    interface def AccSettingsInterface {
        end sourceEnd : AccSettingsPort;
        end targetEnd : ~AccSettingsPort;
    }
    interface def WarningRequestInterface {
        end sourceEnd : WarningRequestPort;
        end targetEnd : ~WarningRequestPort;
    }
    interface def EnvironmentInterface {
        end sourceEnd : EnvironmentPort;
        end targetEnd : ~EnvironmentPort;
    }
    interface def ObjectListInterface {
        end sourceEnd : ObjectListPort;
        end targetEnd : ~ObjectListPort;
    }
    interface def VehicleStateInterface {
        end sourceEnd : VehicleStatePort;
        end targetEnd : ~VehicleStatePort;
    }
    interface def TargetInterface {
        end sourceEnd : TargetPort;
        end targetEnd : ~TargetPort;
    }
    interface def AccelerationDemandInterface {
        end sourceEnd : AccelerationDemandPort;
        end targetEnd : ~AccelerationDemandPort;
    }
    interface def ActuationCommandInterface {
        end sourceEnd : ActuationCommandPort;
        end targetEnd : ~ActuationCommandPort;
    }

    // ---------------- Component definitions ----------------
    part def DriverInterface {
        port driverIn : ~DriverInputPort;
        port driverOut : DriverWarningPort;
        port settingsOut : AccSettingsPort;
        port warningIn : ~WarningRequestPort;
        attribute minTargetSpeed : SpeedValue = 30 [km/h];
        attribute maxTargetSpeed : SpeedValue = 180 [km/h];
        attribute selectableTimeGap1 : DurationValue = 1.0 [s];
        attribute selectableTimeGap2 : DurationValue = 1.5 [s];
        attribute selectableTimeGap3 : DurationValue = 2.0 [s];
        attribute targetSpeed : SpeedValue;
        attribute selectedTimeGap : DurationValue;
    }

    part def ForwardObjectSensor {
        port environmentIn : ~EnvironmentPort;
        port objectsOut : ObjectListPort;
        attribute maxDetectionRange : LengthValue = 150 [m];
        attribute detectionDistance : LengthValue;
    }

    part def TargetSelector {
        port objectsIn : ~ObjectListPort;
        port vehicleStateIn : ~VehicleStatePort;
        port targetOut : TargetPort;
        attribute maxCutInReactionTime : DurationValue = 0.3 [s];
        attribute cutInReactionTime : DurationValue;
    }

    part def AccController {
        port settingsIn : ~AccSettingsPort;
        port targetIn : ~TargetPort;
        port vehicleStateIn : ~VehicleStatePort;
        port demandOut : AccelerationDemandPort;
        port statusOut : AccStatusPort;
    }

    part def SafetyMonitor {
        port demandIn : ~AccelerationDemandPort;
        port commandOut : ActuationCommandPort;
        port warningOut : WarningRequestPort;
        // deceleration values in m/s^2 (plain Real, no unit)
        attribute maxCommandedDeceleration : Real = 3.5;
        attribute commandedDeceleration : Real;
        attribute asilLevel : String = "ASIL_B";
    }

    // External actors / elements
    part def Driver {
        port inputOut : DriverInputPort;
        port warningIn : ~DriverWarningPort;
    }

    part def TrafficEnvironment {
        port sceneOut : EnvironmentPort;
    }

    part def VehicleStateSource {
        port stateOut : VehicleStatePort;
    }

    part def PowertrainAndBrakeActuation {
        port commandIn : ~ActuationCommandPort;
    }

    // ---------------- System ----------------
    part def AdaptiveCruiseControlSystem {
        part driverInterface : DriverInterface;
        part forwardObjectSensor : ForwardObjectSensor;
        part targetSelector : TargetSelector;
        part accController : AccController;
        part safetyMonitor : SafetyMonitor;

        // external elements (outside the system boundary)
        part driver : Driver;
        part trafficEnvironment : TrafficEnvironment;
        part vehicleStateSource : VehicleStateSource;
        part powertrainAndBrakeActuation : PowertrainAndBrakeActuation;

        interface driverToHmi : DriverInputInterface connect
            sourceEnd ::> driver.inputOut to targetEnd ::> driverInterface.driverIn;
        interface hmiToDriver : DriverWarningInterface connect
            sourceEnd ::> driverInterface.driverOut to targetEnd ::> driver.warningIn;
        interface settingsToController : AccSettingsInterface connect
            sourceEnd ::> driverInterface.settingsOut to targetEnd ::> accController.settingsIn;
        interface sceneToSensor : EnvironmentInterface connect
            sourceEnd ::> trafficEnvironment.sceneOut to targetEnd ::> forwardObjectSensor.environmentIn;
        interface objectsToSelector : ObjectListInterface connect
            sourceEnd ::> forwardObjectSensor.objectsOut to targetEnd ::> targetSelector.objectsIn;
        interface stateToSelector : VehicleStateInterface connect
            sourceEnd ::> vehicleStateSource.stateOut to targetEnd ::> targetSelector.vehicleStateIn;
        interface stateToController : VehicleStateInterface connect
            sourceEnd ::> vehicleStateSource.stateOut to targetEnd ::> accController.vehicleStateIn;
        interface targetToController : TargetInterface connect
            sourceEnd ::> targetSelector.targetOut to targetEnd ::> accController.targetIn;
        interface demandToMonitor : AccelerationDemandInterface connect
            sourceEnd ::> accController.demandOut to targetEnd ::> safetyMonitor.demandIn;
        interface commandToActuation : ActuationCommandInterface connect
            sourceEnd ::> safetyMonitor.commandOut to targetEnd ::> powertrainAndBrakeActuation.commandIn;
        interface warningRequestToHmi : WarningRequestInterface connect
            sourceEnd ::> safetyMonitor.warningOut to targetEnd ::> driverInterface.warningIn;
    }

    part adaptiveCruiseControlSystem : AdaptiveCruiseControlSystem;

    // ---------------- Requirements ----------------
    requirement <'ACC-01'> targetSpeedSetting {
        doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
        subject hmi : DriverInterface;
        attribute minSpeed : SpeedValue = 30 [km/h];
        attribute maxSpeed : SpeedValue = 180 [km/h];
        require constraint { hmi.targetSpeed >= minSpeed and hmi.targetSpeed <= maxSpeed }
    }

    requirement <'ACC-02'> maintainSetSpeed {
        doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
    }

    requirement <'ACC-03'> precedingVehicleDetection {
        doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
        subject sensor : ForwardObjectSensor;
        attribute maxDistance : LengthValue = 150 [m];
        require constraint { sensor.detectionDistance <= maxDistance }
    }

    requirement <'ACC-04'> keepTimeGap {
        doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
    }

    requirement <'ACC-05'> timeGapSelection {
        doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
        subject hmi : DriverInterface;
        attribute gap1 : DurationValue = 1.0 [s];
        attribute gap2 : DurationValue = 1.5 [s];
        attribute gap3 : DurationValue = 2.0 [s];
        require constraint {
            hmi.selectedTimeGap == gap1 or hmi.selectedTimeGap == gap2 or hmi.selectedTimeGap == gap3
        }
    }

    requirement <'ACC-06'> brakeDeactivation {
        doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
    }

    requirement <'ACC-07'> decelerationWarning {
        doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
    }

    requirement <'ACC-08'> decelerationLimit {
        doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s² . */
        subject monitor : SafetyMonitor;
        attribute maxDeceleration : Real = 3.5;
        require constraint { monitor.commandedDeceleration <= maxDeceleration }
    }

    requirement <'ACC-09'> asilBDevelopment {
        doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
    }

    requirement <'ACC-10'> cutInReaction {
        doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
        subject selector : TargetSelector;
        attribute maxReaction : DurationValue = 0.3 [s];
        require constraint { selector.cutInReactionTime <= maxReaction }
    }

    // ---------------- Satisfaction ----------------
    satisfy targetSpeedSetting by adaptiveCruiseControlSystem.driverInterface;
    satisfy maintainSetSpeed by adaptiveCruiseControlSystem.accController;
    satisfy precedingVehicleDetection by adaptiveCruiseControlSystem.forwardObjectSensor;
    satisfy precedingVehicleDetection by adaptiveCruiseControlSystem.targetSelector;
    satisfy keepTimeGap by adaptiveCruiseControlSystem.accController;
    satisfy timeGapSelection by adaptiveCruiseControlSystem.driverInterface;
    satisfy brakeDeactivation by adaptiveCruiseControlSystem.accController;
    satisfy decelerationWarning by adaptiveCruiseControlSystem.safetyMonitor;
    satisfy decelerationWarning by adaptiveCruiseControlSystem.driverInterface;
    satisfy decelerationLimit by adaptiveCruiseControlSystem.safetyMonitor;
    satisfy asilBDevelopment by adaptiveCruiseControlSystem.safetyMonitor;
    satisfy asilBDevelopment by adaptiveCruiseControlSystem.accController;
    satisfy cutInReaction by adaptiveCruiseControlSystem.targetSelector;
    satisfy cutInReaction by adaptiveCruiseControlSystem.accController;

    // ---------------- Verification ----------------
    verification targetSpeedRangeTest {
        doc /* Method: test. Activate ACC and set speeds at and beyond 30 and 180 km/h; verify acceptance only within range. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify targetSpeedSetting;
        }
    }

    verification freeRoadSpeedHoldTest {
        doc /* Method: test. Drive with no vehicle ahead; verify set speed is maintained. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify maintainSetSpeed;
        }
    }

    verification detectionRangeTest {
        doc /* Method: test. Approach a vehicle in the same lane; verify detection up to 150 m. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify precedingVehicleDetection;
        }
    }

    verification timeGapControlTest {
        doc /* Method: test. Select each of 1.0, 1.5 and 2.0 s and verify the gap to the preceding vehicle is kept. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify keepTimeGap;
            verify timeGapSelection;
        }
    }

    verification brakeDeactivationTest {
        doc /* Method: test. Press brake while ACC active; measure deactivation delay. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify brakeDeactivation;
        }
    }

    verification decelerationWarningTest {
        doc /* Method: test. Create scenario where required deceleration exceeds limit; verify acoustic and visual warning. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify decelerationWarning;
        }
    }

    verification decelerationLimitAnalysis {
        doc /* Method: analysis. Analysis and test that commanded deceleration never exceeds 3.5 m/s2. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify decelerationLimit;
        }
    }

    verification asilBProcessInspection {
        doc /* Method: inspection. Inspect ISO 26262 ASIL B work products (HARA, safety concept, verification records). */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify asilBDevelopment;
        }
    }

    verification cutInReactionTest {
        doc /* Method: test. Cut-in scenario; verify reaction within 300 ms of detection. */
        subject testSubject : AdaptiveCruiseControlSystem;
        objective {
            verify cutInReaction;
        }
    }
}
```