```sysml
package GreenhouseClimateSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def EnvironmentReading;
    item def Setpoint;
    item def ControlDemand;
    item def VentState;
    item def ActuatorCommand;
    item def Heartbeat;

    // ---------------- Port definitions ----------------
    port def EnvironmentDataPort {
        out item reading : EnvironmentReading;
    }
    port def SetpointPort {
        out item setpoint : Setpoint;
    }
    port def DemandPort {
        out item demand : ControlDemand;
    }
    port def VentStatePort {
        out item ventStatus : VentState;
    }
    port def ActuatorCommandPort {
        out item command : ActuatorCommand;
    }
    port def HeartbeatPort {
        out item beat : Heartbeat;
    }

    // ---------------- External part definitions ----------------
    part def GreenhouseEnvironment {
        port environmentOut : EnvironmentDataPort;
    }
    part def GreenhouseActuators {
        port ventCommandIn : ~ActuatorCommandPort;
        port screenCommandIn : ~ActuatorCommandPort;
        port co2CommandIn : ~ActuatorCommandPort;
    }
    part def Grower;

    // ---------------- Climate computer components ----------------
    part def ClimateComputer {
        port heartbeatOut : HeartbeatPort;
        attribute heartbeatPeriod : DurationValue;
    }
    part def SetpointStore {
        port setpointIn : ~SetpointPort;
        port setpointOut : SetpointPort;
        attribute dayTemperatureSetpoint : Real;
        attribute nightTemperatureSetpoint : Real;
    }
    part def TemperatureController {
        port environmentIn : ~EnvironmentDataPort;
        port setpointIn : ~SetpointPort;
        port ventDemandOut : DemandPort;
    }
    part def VentController {
        port environmentIn : ~EnvironmentDataPort;
        port temperatureDemandIn : ~DemandPort;
        port ventStateOut : VentStatePort;
        port ventCommandOut : ActuatorCommandPort;
        attribute humidityLimit : Real;
    }
    part def EnergyScreenController {
        port environmentIn : ~EnvironmentDataPort;
        port setpointIn : ~SetpointPort;
        port screenCommandOut : ActuatorCommandPort;
    }
    part def Co2DosingController {
        port environmentIn : ~EnvironmentDataPort;
        port ventStateIn : ~VentStatePort;
        port co2CommandOut : ActuatorCommandPort;
    }

    // ---------------- Fail-safe watchdog and office interface ----------------
    part def FailSafeWatchdog {
        port heartbeatIn : ~HeartbeatPort;
        port safeCommandOut : ActuatorCommandPort;
        attribute safeVentPosition : Real;
    }
    part def OfficeInterface {
        port setpointOut : SetpointPort;
        port statusIn : ~EnvironmentDataPort;
    }

    // ---------------- System ----------------
    part def GreenhouseClimateSystem {
        part climateComputer : ClimateComputer {
            part setpointStore : SetpointStore;
            part temperatureController : TemperatureController;
            part ventController : VentController;
            part energyScreenController : EnergyScreenController;
            part co2DosingController : Co2DosingController;
        }
        part failSafeWatchdog : FailSafeWatchdog;
        part officeInterface : OfficeInterface;

        // Connections (internal to the system)
        connect climateComputer.setpointStore.setpointOut to climateComputer.temperatureController.setpointIn;
        connect climateComputer.setpointStore.setpointOut to climateComputer.energyScreenController.setpointIn;
        connect climateComputer.temperatureController.ventDemandOut to climateComputer.ventController.temperatureDemandIn;
        connect climateComputer.ventController.ventStateOut to climateComputer.co2DosingController.ventStateIn;
        connect climateComputer.heartbeatOut to failSafeWatchdog.heartbeatIn;
        connect officeInterface.setpointOut to climateComputer.setpointStore.setpointIn;
        connect officeInterface.statusIn to climateComputer.setpointStore.setpointIn;
    }

    part greenhouseEnvironment : GreenhouseEnvironment;
    part greenhouseActuators : GreenhouseActuators;
    part grower : Grower;
    part greenhouseClimateSystem : GreenhouseClimateSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> dayNightTemperatureSetpoint {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
        subject setpointStoreSubject : SetpointStore;
    }

    requirement <'R-002'> roofVentHumidityOpening {
        doc /* The roof vents shall open when the humidity is too high. */
    }

    requirement <'R-003'> energyScreenNightClosure {
        doc /* The energy screen shall close at night to reduce heat loss. */
    }

    requirement <'CO2'> daylightCo2Dosing {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
    }

    requirement <'CO2-2'> growerSetpointChange {
        doc /* The grower shall be able to change setpoints from the office PC. */
    }

    requirement <'CO2-3'> minimiseEnergyUse {
        doc /* The system should use as little energy as possible. */
    }

    requirement <'R-007'> failSafeVentPosition {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
    }

    requirement <'R-008'> clearUnclutteredScreens {
        doc /* The screens of the software should be clear and not overloaded. */
    }

    // ---------------- Satisfaction ----------------
    satisfy dayNightTemperatureSetpoint by greenhouseClimateSystem.climateComputer.temperatureController;
    satisfy dayNightTemperatureSetpoint by greenhouseClimateSystem.climateComputer.setpointStore;
    satisfy roofVentHumidityOpening by greenhouseClimateSystem.climateComputer.ventController;
    satisfy energyScreenNightClosure by greenhouseClimateSystem.climateComputer.energyScreenController;
    satisfy daylightCo2Dosing by greenhouseClimateSystem.climateComputer.co2DosingController;
    satisfy growerSetpointChange by greenhouseClimateSystem.officeInterface;
    satisfy minimiseEnergyUse by greenhouseClimateSystem.climateComputer;
    satisfy failSafeVentPosition by greenhouseClimateSystem.failSafeWatchdog;
    satisfy clearUnclutteredScreens by greenhouseClimateSystem.officeInterface;

    // ---------------- Verification ----------------
    verification setpointTrackingTest {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify dayNightTemperatureSetpoint;
        }
    }

    verification humidityVentOpeningTest {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify roofVentHumidityOpening;
        }
    }

    verification nightScreenClosureTest {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify energyScreenNightClosure;
        }
    }

    verification daylightCo2DosingTest {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify daylightCo2Dosing;
        }
    }

    verification officeSetpointDemonstration {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify growerSetpointChange;
        }
    }

    verification energyUseAnalysis {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify minimiseEnergyUse;
        }
    }

    verification computerFailureFaultInjectionTest {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify failSafeVentPosition;
        }
    }

    verification screenUsabilityInspection {
        subject testSubject : GreenhouseClimateSystem;
        objective {
            verify clearUnclutteredScreens;
        }
    }
}
```