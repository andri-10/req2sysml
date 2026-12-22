```sysml
package ACCModel {
    private import ScalarValues::*;

    // ---------------- Items ----------------
    item def ObjectData {
        attribute distanceM : Real;
        attribute relativeSpeedMps : Real;
        attribute sameLane : Boolean;
    }
    item def DriveRequest {
        attribute targetSpeedKmh : Real;
        attribute accelerationMps2 : Real;
    }
    item def DecelRequest {
        attribute decelerationMps2 : Real;
    }
    item def BrakeStatus {
        attribute pedalPressed : Boolean;
    }
    item def DriverInput {
        attribute activate : Boolean;
        attribute setSpeedKmh : Real;
        attribute timeGapS : Real;
    }
    item def WarningSignal {
        attribute acoustic : Boolean;
        attribute visual : Boolean;
    }

    // ---------------- Ports ----------------
    port def ObjectPort { out item objectData : ObjectData; }
    port def DrivePort { out item driveRequest : DriveRequest; }
    port def DecelPort { out item decelRequest : DecelRequest; }
    port def BrakeStatusPort { out item brakeStatus : BrakeStatus; }
    port def DriverInputPort { out item driverInput : DriverInput; }
    port def WarningPort { out item warning : WarningSignal; }

    // ---------------- Parts ----------------
    part def RadarSensor {
        attribute detectionRangeM : Real = 150;
        port objectOut : ObjectPort;
    }

    part def AccController {
        attribute maxDecelMps2 : Real = 3.5;
        attribute cutInReactionTimeMs : Real = 300;
        port objectIn : ~ObjectPort;
        port driverIn : ~DriverInputPort;
        port brakeStatusIn : ~BrakeStatusPort;
        port driveOut : DrivePort;
        port decelOut : DecelPort;
        port warningOut : WarningPort;
    }

    part def DriverHmi {
        port driverOut : DriverInputPort;
        port warningIn : ~WarningPort;
    }

    // Existing vehicle systems
    part def PowertrainSystem {
        port accIn : ~DrivePort;
    }
    part def BrakeSystem {
        port accIn : ~DecelPort;
        port statusOut : BrakeStatusPort;
    }

    part def AccSystem {
        attribute minSetSpeedKmh : Real = 30;
        attribute maxSetSpeedKmh : Real = 180;
        attribute detectionRangeM : Real = 150;
        attribute maxDecelMps2 : Real = 3.5;
        attribute cutInReactionTimeMs : Real = 300;
        attribute asilLevel : String = "ASIL B";

        attribute accActive : Boolean;
        attribute setSpeedKmh : Real;
        attribute targetSpeedCmdKmh : Real;
        attribute vehicleAheadDetected : Boolean;
        attribute selectedTimeGapS : Real;
        attribute actualTimeGapS : Real;
        attribute brakePedalPressed : Boolean;
        attribute requiredDecelMps2 : Real;
        attribute commandedDecelMps2 : Real;
        attribute warnAcoustic : Boolean;
        attribute warnVisual : Boolean;

        port driveOut : DrivePort;
        port decelOut : DecelPort;
        port brakeStatusIn : ~BrakeStatusPort;

        part radar : RadarSensor;
        part controller : AccController;
        part hmi : DriverHmi;

        connect radar.objectOut to controller.objectIn;
        connect hmi.driverOut to controller.driverIn;
        connect controller.warningOut to hmi.warningIn;

        bind driveOut = controller.driveOut;
        bind decelOut = controller.decelOut;
        bind brakeStatusIn = controller.brakeStatusIn;
    }

    part def Vehicle {
        part acc : AccSystem;
        part powertrain : PowertrainSystem;
        part brake : BrakeSystem;

        connect acc.driveOut to powertrain.accIn;
        connect acc.decelOut to brake.accIn;
        connect brake.statusOut to acc.brakeStatusIn;
    }

    part vehicle : Vehicle;

    // ---------------- Requirements ----------------
    package Requirements {
        requirement <'ACC-01'> driverActivationAndSetSpeed {
            doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
            subject acc : AccSystem;
            require constraint { acc.minSetSpeedKmh <= 30 and acc.maxSetSpeedKmh >= 180 }
        }
        requirement <'ACC-02'> maintainSetSpeed {
            doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
            subject acc : AccSystem;
            require constraint { (acc.accActive and not acc.vehicleAheadDetected) implies acc.targetSpeedCmdKmh == acc.setSpeedKmh }
        }
        requirement <'ACC-03'> detectPrecedingVehicle {
            doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
            subject acc : AccSystem;
            require constraint { acc.detectionRangeM >= 150 }
        }
        requirement <'ACC-04'> keepTimeGap {
            doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
            subject acc : AccSystem;
            require constraint { (acc.accActive and acc.vehicleAheadDetected) implies acc.actualTimeGapS >= acc.selectedTimeGapS }
        }
        requirement <'ACC-05'> selectableTimeGaps {
            doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
            subject acc : AccSystem;
            require constraint { acc.selectedTimeGapS == 1.0 or acc.selectedTimeGapS == 1.5 or acc.selectedTimeGapS == 2.0 }
        }
        requirement <'ACC-06'> deactivateOnBrake {
            doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
            subject acc : AccSystem;
            require constraint { acc.brakePedalPressed implies not acc.accActive }
        }
        requirement <'ACC-07'> warnOnLimitExceeded {
            doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
            subject acc : AccSystem;
            require constraint { acc.requiredDecelMps2 > acc.maxDecelMps2 implies (acc.warnAcoustic and acc.warnVisual) }
        }
        requirement <'ACC-08'> decelerationLimit {
            doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s^2. */
            subject acc : AccSystem;
            require constraint { acc.commandedDecelMps2 <= 3.5 }
        }
        requirement <'ACC-09'> asilB {
            doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
            subject acc : AccSystem;
            require constraint { acc.asilLevel == "ASIL B" }
        }
        requirement <'ACC-10'> cutInReaction {
            doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
            subject acc : AccSystem;
            require constraint { acc.cutInReactionTimeMs <= 300 }
        }
    }

    // ---------------- Satisfaction ----------------
    satisfy Requirements::driverActivationAndSetSpeed by vehicle.acc.hmi;
    satisfy Requirements::maintainSetSpeed by vehicle.acc.controller;
    satisfy Requirements::detectPrecedingVehicle by vehicle.acc.radar;
    satisfy Requirements::keepTimeGap by vehicle.acc.controller;
    satisfy Requirements::selectableTimeGaps by vehicle.acc.hmi;
    satisfy Requirements::deactivateOnBrake by vehicle.acc.controller;
    satisfy Requirements::warnOnLimitExceeded by vehicle.acc.controller;
    satisfy Requirements::decelerationLimit by vehicle.acc.controller;
    satisfy Requirements::asilB by vehicle.acc;
    satisfy Requirements::cutInReaction by vehicle.acc.controller;

    // ---------------- Verification ----------------
    package Verification {
        verification def VerifyActivationAndSetSpeed {
            subject acc : AccSystem;
            objective { verify Requirements::driverActivationAndSetSpeed; }
        }
        verification def VerifyMaintainSetSpeed {
            subject acc : AccSystem;
            objective { verify Requirements::maintainSetSpeed; }
        }
        verification def VerifyDetection {
            subject acc : AccSystem;
            objective { verify Requirements::detectPrecedingVehicle; }
        }
        verification def VerifyTimeGapControl {
            subject acc : AccSystem;
            objective { verify Requirements::keepTimeGap; }
        }
        verification def VerifyTimeGapSelection {
            subject acc : AccSystem;
            objective { verify Requirements::selectableTimeGaps; }
        }
        verification def VerifyBrakeDeactivation {
            subject acc : AccSystem;
            objective { verify Requirements::deactivateOnBrake; }
        }
        verification def VerifyWarning {
            subject acc : AccSystem;
            objective { verify Requirements::warnOnLimitExceeded; }
        }
        verification def VerifyDecelerationLimit {
            subject acc : AccSystem;
            objective { verify Requirements::decelerationLimit; }
        }
        verification def VerifyAsil {
            subject acc : AccSystem;
            objective { verify Requirements::asilB; }
        }
        verification def VerifyCutInReaction {
            subject acc : AccSystem;
            objective { verify Requirements::cutInReaction; }
        }
    }
}
```