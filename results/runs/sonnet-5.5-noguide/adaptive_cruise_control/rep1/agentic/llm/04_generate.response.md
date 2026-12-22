```sysml
package AdaptiveCruiseControlModel {
    private import ScalarValues::*;

    // ===== Items =====
    item def DriverCommand;
    item def WarningSignal;
    item def BrakePedalState;
    item def EgoState;
    item def AccelerationRequest;
    item def AccSettings;
    item def WarningRequest;
    item def ObjectList;
    item def LeadVehicleTarget;
    item def AccModeStatus;
    item def DemandedAcceleration;

    // ===== Port definitions (directions from the source side) =====
    port def DriverCommandPort { out item driverCommand : DriverCommand; }
    port def WarningPort { out item warningSignal : WarningSignal; }
    port def BrakePedalPort { out item brakePedalState : BrakePedalState; }
    port def EgoStatePort { out item egoState : EgoState; }
    port def AccelRequestPort { out item accelerationRequest : AccelerationRequest; }
    port def AccSettingsPort { out item accSettings : AccSettings; }
    port def WarningRequestPort { out item warningRequest : WarningRequest; }
    port def ObjectListPort { out item objectList : ObjectList; }
    port def TargetPort { out item leadVehicleTarget : LeadVehicleTarget; }
    port def ModePort { out item accModeStatus : AccModeStatus; }
    port def DemandPort { out item demandedAcceleration : DemandedAcceleration; }

    // ===== Interface definitions =====
    interface def DriverCommandInterface {
        end supplier : DriverCommandPort;
        end consumer : ~DriverCommandPort;
    }
    interface def WarningInterface {
        end supplier : WarningPort;
        end consumer : ~WarningPort;
    }
    interface def BrakePedalInterface {
        end supplier : BrakePedalPort;
        end consumer : ~BrakePedalPort;
    }
    interface def EgoStateInterface {
        end supplier : EgoStatePort;
        end consumer : ~EgoStatePort;
    }
    interface def AccelRequestInterface {
        end supplier : AccelRequestPort;
        end consumer : ~AccelRequestPort;
    }
    interface def AccSettingsInterface {
        end supplier : AccSettingsPort;
        end consumer : ~AccSettingsPort;
    }
    interface def WarningRequestInterface {
        end supplier : WarningRequestPort;
        end consumer : ~WarningRequestPort;
    }
    interface def ObjectListInterface {
        end supplier : ObjectListPort;
        end consumer : ~ObjectListPort;
    }
    interface def TargetInterface {
        end supplier : TargetPort;
        end consumer : ~TargetPort;
    }
    interface def ModeInterface {
        end supplier : ModePort;
        end consumer : ~ModePort;
    }
    interface def DemandInterface {
        end supplier : DemandPort;
        end consumer : ~DemandPort;
    }

    // ===== External actors (outside the system boundary) =====
    part def Driver {
        doc /* External actor who activates ACC, sets target speed and time gap, brakes, and receives warnings. */
        port commandOut : DriverCommandPort;
        port warningIn : ~WarningPort;
    }
    part def BrakePedal {
        doc /* External brake pedal sensor signalling driver brake application. */
        port pedalOut : BrakePedalPort;
    }
    part def VehicleDynamicsSource {
        doc /* External source of ego vehicle speed (and yaw rate for path prediction). */
        port egoStateOut : EgoStatePort;
    }
    part def PowertrainAndBrakeSystem {
        doc /* External actuation systems that execute the acceleration/deceleration request. */
        port accelRequestIn : ~AccelRequestPort;
    }

    // ===== Internal components =====
    part def DriverInterface {
        doc /* Captures driver inputs (activate, target speed, time gap) and validates ranges; renders acoustic and visual warnings. */
        port driverIn : ~DriverCommandPort;
        port warningOut : WarningPort;
        port settingsOut : AccSettingsPort;
        port warningRequestIn : ~WarningRequestPort;
        attribute minTargetSpeed : Real = 30;            // km/h
        attribute maxTargetSpeed : Real = 180;           // km/h
        attribute selectableTimeGapShort : Real = 1.0;   // s
        attribute selectableTimeGapMedium : Real = 1.5;  // s
        attribute selectableTimeGapLong : Real = 2.0;    // s
    }

    part def ForwardSensor {
        doc /* Detects objects ahead (range, relative speed, lateral position), including newly appearing cut-in vehicles. */
        port objectsOut : ObjectListPort;
        attribute minDetectionRange : Real = 150;        // m
    }

    part def TargetSelector {
        doc /* Selects the preceding vehicle in the ego lane from the object list, provides range and relative speed, and flags cut-in events with minimal latency. */
        port objectsIn : ~ObjectListPort;
        port egoStateIn : ~EgoStatePort;
        port targetOut : TargetPort;
        attribute maxCutInReactionTime : Real = 300;     // ms
    }

    part def AccModeManager {
        doc /* Manages ACC states (off, standby, active); activates on valid driver request and deactivates immediately on brake pedal application. */
        port settingsIn : ~AccSettingsPort;
        port brakePedalIn : ~BrakePedalPort;
        port modeOut : ModePort;
    }

    part def SpeedGapController {
        doc /* Computes demanded acceleration: speed control to the set speed when no lead vehicle exists, otherwise time-gap control to the selected gap; computes required deceleration and reacts to cut-in. */
        port settingsIn : ~AccSettingsPort;
        port modeIn : ~ModePort;
        port targetIn : ~TargetPort;
        port egoStateIn : ~EgoStatePort;
        port demandOut : DemandPort;
    }

    part def DecelerationLimiter {
        doc /* Saturates the commanded deceleration at the ACC braking limit, forwards the acceleration request, and raises a warning request when the demanded deceleration exceeds the limit. Safety-relevant element (ASIL B). */
        port demandIn : ~DemandPort;
        port modeIn : ~ModePort;
        port accelRequestOut : AccelRequestPort;
        port warningRequestOut : WarningRequestPort;
        attribute maxCommandedDeceleration : Real = 3.5; // m/s^2
    }

    // ===== System =====
    part def AdaptiveCruiseControlSystem {
        doc /* Logical architecture of an ACC system developed to ISO 26262 ASIL B.
               External parts (driver, brakePedal, vehicleDynamicsSource, powertrainAndBrake) lie outside the system boundary. */

        // external
        part driver : Driver;
        part brakePedal : BrakePedal;
        part vehicleDynamicsSource : VehicleDynamicsSource;
        part powertrainAndBrake : PowertrainAndBrakeSystem;

        // internal
        part driverInterface : DriverInterface;
        part forwardSensor : ForwardSensor;
        part targetSelector : TargetSelector;
        part accModeManager : AccModeManager;
        part speedGapController : SpeedGapController;
        part decelerationLimiter : DecelerationLimiter;

        // connections
        interface driverToInterface : DriverCommandInterface
            connect driver.commandOut to driverInterface.driverIn;
        interface interfaceToDriverWarning : WarningInterface
            connect driverInterface.warningOut to driver.warningIn;
        interface settingsToModeManager : AccSettingsInterface
            connect driverInterface.settingsOut to accModeManager.settingsIn;
        interface settingsToController : AccSettingsInterface
            connect driverInterface.settingsOut to speedGapController.settingsIn;
        interface brakePedalToModeManager : BrakePedalInterface
            connect brakePedal.pedalOut to accModeManager.brakePedalIn;
        interface objectsToSelector : ObjectListInterface
            connect forwardSensor.objectsOut to targetSelector.objectsIn;
        interface egoStateToSelector : EgoStateInterface
            connect vehicleDynamicsSource.egoStateOut to targetSelector.egoStateIn;
        interface egoStateToController : EgoStateInterface
            connect vehicleDynamicsSource.egoStateOut to speedGapController.egoStateIn;
        interface targetToController : TargetInterface
            connect targetSelector.targetOut to speedGapController.targetIn;
        interface modeToController : ModeInterface
            connect accModeManager.modeOut to speedGapController.modeIn;
        interface modeToLimiter : ModeInterface
            connect accModeManager.modeOut to decelerationLimiter.modeIn;
        interface demandToLimiter : DemandInterface
            connect speedGapController.demandOut to decelerationLimiter.demandIn;
        interface limiterToActuation : AccelRequestInterface
            connect decelerationLimiter.accelRequestOut to powertrainAndBrake.accelRequestIn;
        interface limiterWarningToInterface : WarningRequestInterface
            connect decelerationLimiter.warningRequestOut to driverInterface.warningRequestIn;
    }

    part accSystem : AdaptiveCruiseControlSystem;

    // ===== Requirements =====
    package Requirements {
        private import ScalarValues::*;

        requirement <'ACC-01'> targetSpeedSelection {
            doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
            subject driverIf : DriverInterface;
            require constraint { driverIf.minTargetSpeed >= 30 }   // km/h
            require constraint { driverIf.maxTargetSpeed <= 180 }  // km/h
        }

        requirement <'ACC-02'> maintainSetSpeed {
            doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
        }

        requirement <'ACC-03'> precedingVehicleDetection {
            doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
            subject sensor : ForwardSensor;
            require constraint { sensor.minDetectionRange >= 150 } // m
        }

        requirement <'ACC-04'> keepTimeGap {
            doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
        }

        requirement <'ACC-05'> timeGapSelection {
            doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
            subject driverIf : DriverInterface;
            require constraint { driverIf.selectableTimeGapShort == 1.0 }   // s
            require constraint { driverIf.selectableTimeGapMedium == 1.5 }  // s
            require constraint { driverIf.selectableTimeGapLong == 2.0 }    // s
        }

        requirement <'ACC-06'> brakeDeactivation {
            doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
        }

        requirement <'ACC-07'> decelerationWarning {
            doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
        }

        requirement <'ACC-08'> maxCommandedDecelerationReq {
            doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s². */
            subject limiter : DecelerationLimiter;
            require constraint { limiter.maxCommandedDeceleration <= 3.5 } // m/s^2
        }

        requirement <'ACC-09'> asilBDevelopment {
            doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
        }

        requirement <'ACC-10'> cutInReaction {
            doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
            subject selector : TargetSelector;
            require constraint { selector.maxCutInReactionTime <= 300 } // ms
        }
    }

    // ===== Allocations (satisfy) =====
    satisfy Requirements::targetSpeedSelection by accSystem.driverInterface;
    satisfy Requirements::maintainSetSpeed by accSystem.speedGapController;
    satisfy Requirements::precedingVehicleDetection by accSystem.forwardSensor;
    satisfy Requirements::keepTimeGap by accSystem.speedGapController;
    satisfy Requirements::timeGapSelection by accSystem.driverInterface;
    satisfy Requirements::brakeDeactivation by accSystem.accModeManager;
    satisfy Requirements::decelerationWarning by accSystem.decelerationLimiter;
    satisfy Requirements::decelerationWarning by accSystem.driverInterface;
    satisfy Requirements::maxCommandedDecelerationReq by accSystem.decelerationLimiter;
    satisfy Requirements::asilBDevelopment by accSystem.accModeManager;
    satisfy Requirements::asilBDevelopment by accSystem.speedGapController;
    satisfy Requirements::asilBDevelopment by accSystem.decelerationLimiter;
    satisfy Requirements::cutInReaction by accSystem.targetSelector;
    satisfy Requirements::cutInReaction by accSystem.speedGapController;

    // ===== Verification cases =====
    package Verification {
        verification def verifyTargetSpeedAndActivation {
            doc /* Method: test. Activate ACC and set speeds at 30, 180 and out-of-range values (below 30, above 180); confirm acceptance and rejection. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::targetSpeedSelection; }
        }

        verification def verifySetSpeedHolding {
            doc /* Method: test. Drive with no vehicle ahead and confirm the speed settles at and holds the set speed. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::maintainSetSpeed; }
        }

        verification def verifyDetectionRange {
            doc /* Method: test. Present a same-lane vehicle at distances up to 150 m and confirm detection and correct lane assignment. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::precedingVehicleDetection; }
        }

        verification def verifyTimeGapKeeping {
            doc /* Method: test. Follow a lead vehicle with each selectable time gap (1.0, 1.5, 2.0 s) and measure the achieved gap. */
            subject sut : AdaptiveCruiseControlSystem;
            objective {
                verify Requirements::keepTimeGap;
                verify Requirements::timeGapSelection;
            }
        }

        verification def verifyBrakeDeactivation {
            doc /* Method: test. Press the brake pedal while ACC is active and measure the time to deactivation and release of the request. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::brakeDeactivation; }
        }

        verification def verifyWarning {
            doc /* Method: test. Create a scenario where required deceleration exceeds the limit and confirm both acoustic and visual warnings. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::decelerationWarning; }
        }

        verification def verifyDecelerationLimit {
            doc /* Method: test. Stimulate the limiter with demands above 3.5 m/s^2 and confirm that the output never exceeds 3.5 m/s^2. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::maxCommandedDecelerationReq; }
        }

        verification def verifySafetyProcess {
            doc /* Method: inspection. Audit the ISO 26262 ASIL B work products: hazard analysis and risk assessment, safety concept, and verification evidence. */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::asilBDevelopment; }
        }

        verification def verifyCutInReaction {
            doc /* Method: test. Inject cut-in scenarios and measure latency between detection and the changed acceleration request (at most 300 ms). */
            subject sut : AdaptiveCruiseControlSystem;
            objective { verify Requirements::cutInReaction; }
        }
    }
}
```