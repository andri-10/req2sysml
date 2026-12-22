```sysml
package GreenhouseClimateControlSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def AirTemperatureReading;
    item def HumidityReading;
    item def LightLevelReading;
    item def VentPositionReading;
    item def SetpointSet;
    item def ClimateStatus;
    item def HeatingCommand;
    item def VentCommand;
    item def SafeVentCommand;
    item def ScreenCommand;
    item def Co2DosingCommand;
    item def Heartbeat;
    item def SetpointEntry;
    item def StatusDisplay;

    // ---------------- Port definitions ----------------
    port def MeasurementPort {
        out item airTemperature : AirTemperatureReading;
        out item humidity : HumidityReading;
        out item lightLevel : LightLevelReading;
        out item ventPosition : VentPositionReading;
    }
    port def ActuatorCommandPort {
        out item heatingCommand : HeatingCommand;
        out item ventCommand : VentCommand;
        out item safeVentCommand : SafeVentCommand;
        out item screenCommand : ScreenCommand;
        out item co2DosingCommand : Co2DosingCommand;
    }
    port def SetpointPort {
        out item setpointSet : SetpointSet;
    }
    port def StatusPort {
        out item climateStatus : ClimateStatus;
    }
    port def HeartbeatPort {
        out item heartbeat : Heartbeat;
    }
    port def UserInteractionPort {
        inout item setpointEntry : SetpointEntry;
        inout item statusDisplay : StatusDisplay;
    }

    // ---------------- Interface definitions ----------------
    interface def MeasurementInterface {
        end sourceEnd : MeasurementPort;
        end targetEnd : ~MeasurementPort;
    }
    interface def ActuatorCommandInterface {
        end sourceEnd : ActuatorCommandPort;
        end targetEnd : ~ActuatorCommandPort;
    }
    interface def SetpointInterface {
        end sourceEnd : SetpointPort;
        end targetEnd : ~SetpointPort;
    }
    interface def StatusInterface {
        end sourceEnd : StatusPort;
        end targetEnd : ~StatusPort;
    }
    interface def HeartbeatInterface {
        end sourceEnd : HeartbeatPort;
        end targetEnd : ~HeartbeatPort;
    }
    interface def UserInteractionInterface {
        end userEnd : UserInteractionPort;
        end deviceEnd : ~UserInteractionPort;
    }

    // ---------------- Part definitions ----------------
    part def ClimateController {
        port climateMeasurementIn : ~MeasurementPort;
        port lightMeasurementIn : ~MeasurementPort;
        port ventPositionIn : ~MeasurementPort;
        port setpointIn : ~SetpointPort;
        port statusOut : StatusPort;
        port heatingCmdOut : ActuatorCommandPort;
        port ventCmdOut : ActuatorCommandPort;
        port screenCmdOut : ActuatorCommandPort;
        port co2CmdOut : ActuatorCommandPort;
        port heartbeatOut : HeartbeatPort;
        attribute daySetpoint : Real;
        attribute nightSetpoint : Real;
        attribute humidityLimit : Real;
        attribute daylightThreshold : Real;
    }
    part def ClimateSensorUnit {
        port measurementOut : MeasurementPort;
    }
    part def DaylightSensor {
        port measurementOut : MeasurementPort;
    }
    part def HeatingSystem {
        port heatingCmdIn : ~ActuatorCommandPort;
    }
    part def RoofVentActuator {
        port ventCmdIn : ~ActuatorCommandPort;
        port failsafeCmdIn : ~ActuatorCommandPort;
        port positionOut : MeasurementPort;
    }
    part def EnergyScreenActuator {
        port screenCmdIn : ~ActuatorCommandPort;
    }
    part def Co2Doser {
        port co2CmdIn : ~ActuatorCommandPort;
    }
    part def GrowerInterface {
        port userPort : ~UserInteractionPort;
        port setpointOut : SetpointPort;
        port statusIn : ~StatusPort;
    }
    part def FailsafeUnit {
        port heartbeatIn : ~HeartbeatPort;
        port safeVentCmdOut : ActuatorCommandPort;
        attribute heartbeatTimeout : DurationValue;
        attribute safeVentPosition : Real;
    }
    part def Grower {
        port uiPort : UserInteractionPort;
    }

    part def GreenhouseClimateControlSystem {
        part climateController : ClimateController;
        part climateSensor : ClimateSensorUnit;
        part daylightSensor : DaylightSensor;
        part heatingSystem : HeatingSystem;
        part roofVentActuator : RoofVentActuator;
        part energyScreenActuator : EnergyScreenActuator;
        part co2Doser : Co2Doser;
        part growerInterface : GrowerInterface;
        part failsafeUnit : FailsafeUnit;
        // The grower is external to the system boundary; modelled here only as an interaction partner.
        part grower : Grower;

        interface climateMeasurementLink : MeasurementInterface connect
            sourceEnd ::> climateSensor.measurementOut to targetEnd ::> climateController.climateMeasurementIn;
        interface lightMeasurementLink : MeasurementInterface connect
            sourceEnd ::> daylightSensor.measurementOut to targetEnd ::> climateController.lightMeasurementIn;
        interface ventPositionLink : MeasurementInterface connect
            sourceEnd ::> roofVentActuator.positionOut to targetEnd ::> climateController.ventPositionIn;
        interface heatingCmdLink : ActuatorCommandInterface connect
            sourceEnd ::> climateController.heatingCmdOut to targetEnd ::> heatingSystem.heatingCmdIn;
        interface ventCmdLink : ActuatorCommandInterface connect
            sourceEnd ::> climateController.ventCmdOut to targetEnd ::> roofVentActuator.ventCmdIn;
        interface screenCmdLink : ActuatorCommandInterface connect
            sourceEnd ::> climateController.screenCmdOut to targetEnd ::> energyScreenActuator.screenCmdIn;
        interface co2CmdLink : ActuatorCommandInterface connect
            sourceEnd ::> climateController.co2CmdOut to targetEnd ::> co2Doser.co2CmdIn;
        interface heartbeatLink : HeartbeatInterface connect
            sourceEnd ::> climateController.heartbeatOut to targetEnd ::> failsafeUnit.heartbeatIn;
        interface failsafeVentLink : ActuatorCommandInterface connect
            sourceEnd ::> failsafeUnit.safeVentCmdOut to targetEnd ::> roofVentActuator.failsafeCmdIn;
        interface setpointLink : SetpointInterface connect
            sourceEnd ::> growerInterface.setpointOut to targetEnd ::> climateController.setpointIn;
        interface statusLink : StatusInterface connect
            sourceEnd ::> climateController.statusOut to targetEnd ::> growerInterface.statusIn;
        interface growerUiLink : UserInteractionInterface connect
            userEnd ::> grower.uiPort to deviceEnd ::> growerInterface.userPort;
    }

    part greenhouseClimateControlSystem : GreenhouseClimateControlSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> keepTemperatureAtSetpoint {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
    }
    requirement <'R-002'> openVentsOnHighHumidity {
        doc /* The roof vents shall open when the humidity is too high. */
    }
    requirement <'R-003'> closeScreenAtNight {
        doc /* The energy screen shall close at night to reduce heat loss. */
    }
    requirement <'CO2'> dosePhysicalCo2InDaylight {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
    }
    requirement <'CO2-2'> changeSetpointsFromOfficePc {
        doc /* The grower shall be able to change setpoints from the office PC. */
    }
    requirement <'CO2-3'> minimiseEnergyUse {
        doc /* The system should use as little energy as possible. */
    }
    requirement <'R-007'> safeVentsOnControllerFailure {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
    }
    requirement <'R-008'> clearSoftwareScreens {
        doc /* The screens of the software should be clear and not overloaded. */
    }

    // ---------------- Satisfaction ----------------
    satisfy keepTemperatureAtSetpoint by greenhouseClimateControlSystem.climateController;
    satisfy keepTemperatureAtSetpoint by greenhouseClimateControlSystem.heatingSystem;
    satisfy openVentsOnHighHumidity by greenhouseClimateControlSystem.climateController;
    satisfy openVentsOnHighHumidity by greenhouseClimateControlSystem.roofVentActuator;
    satisfy closeScreenAtNight by greenhouseClimateControlSystem.climateController;
    satisfy closeScreenAtNight by greenhouseClimateControlSystem.energyScreenActuator;
    satisfy dosePhysicalCo2InDaylight by greenhouseClimateControlSystem.climateController;
    satisfy dosePhysicalCo2InDaylight by greenhouseClimateControlSystem.co2Doser;
    satisfy changeSetpointsFromOfficePc by greenhouseClimateControlSystem.growerInterface;
    satisfy minimiseEnergyUse by greenhouseClimateControlSystem.climateController;
    satisfy safeVentsOnControllerFailure by greenhouseClimateControlSystem.failsafeUnit;
    satisfy safeVentsOnControllerFailure by greenhouseClimateControlSystem.roofVentActuator;
    satisfy clearSoftwareScreens by greenhouseClimateControlSystem.growerInterface;

    // ---------------- Verification ----------------
    verification temperatureSetpointTracking {
        doc /* Test: set different day and night setpoints and verify that the air temperature settles at each within the agreed tolerance. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify keepTemperatureAtSetpoint;
        }
    }
    verification humidityVentOpening {
        doc /* Test: inject a humidity above the limit and verify that the roof vents are commanded open. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify openVentsOnHighHumidity;
        }
    }
    verification nightScreenClosure {
        doc /* Test: simulate night-time light levels and verify that the energy screen closes. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify closeScreenAtNight;
        }
    }
    verification co2DosingConditions {
        doc /* Test: verify that CO2 dosing is active only in daylight with vents closed, and inactive at night or with vents open. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify dosePhysicalCo2InDaylight;
        }
    }
    verification remoteSetpointChange {
        doc /* Demonstration: from the office PC, change a setpoint and show that the controller applies it. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify changeSetpointsFromOfficePc;
        }
    }
    verification energyUseEvaluation {
        doc /* Analysis: simulate typical seasonal weather and compare energy use with a baseline strategy. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify minimiseEnergyUse;
        }
    }
    verification controllerFailureSafeVents {
        doc /* Test: stop the controller heartbeat and verify that the vents reach the safe position within the timeout. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify safeVentsOnControllerFailure;
        }
    }
    verification screenUsabilityReview {
        doc /* Inspection: review the software screens against usability guidelines and run a short grower walkthrough. */
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify clearSoftwareScreens;
        }
    }
}
```