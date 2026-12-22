```sysml
package GreenhouseClimateControl {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------- Value types ----------
    attribute def DurationValue :> ScalarValues::Real;

    // ---------- Items ----------
    item def GrowerInput;
    item def DisplayContent;
    item def SetpointSet;
    item def TemperatureReading;
    item def HumidityReading;
    item def LightLevelReading;
    item def HeatCommand;
    item def VentCommand;
    item def ScreenCommand;
    item def Co2DoseCommand;
    item def Heartbeat;
    item def SafePositionCommand;

    // ---------- Port definitions ----------
    port def UserInteractionPort {
        inout item growerInput : GrowerInput;
        inout item displayContent : DisplayContent;
    }
    port def SetpointPort {
        out item setpointSet : SetpointSet;
    }
    port def SetpointInPort {
        in item setpointSet : SetpointSet;
    }
    port def SensorSignalOutPort {
        out item reading;
    }
    port def TemperatureOutPort :> SensorSignalOutPort {
        out item temperatureReading : TemperatureReading;
    }
    port def HumidityOutPort :> SensorSignalOutPort {
        out item humidityReading : HumidityReading;
    }
    port def LightOutPort :> SensorSignalOutPort {
        out item lightLevelReading : LightLevelReading;
    }
    port def TemperatureInPort {
        in item temperatureReading : TemperatureReading;
    }
    port def HumidityInPort {
        in item humidityReading : HumidityReading;
    }
    port def LightInPort {
        in item lightLevelReading : LightLevelReading;
    }
    port def HeatOutPort { out item heatCommand : HeatCommand; }
    port def HeatInPort { in item heatCommand : HeatCommand; }
    port def VentOutPort { out item ventCommand : VentCommand; }
    port def VentInPort { in item ventCommand : VentCommand; }
    port def ScreenOutPort { out item screenCommand : ScreenCommand; }
    port def ScreenInPort { in item screenCommand : ScreenCommand; }
    port def Co2OutPort { out item co2DoseCommand : Co2DoseCommand; }
    port def Co2InPort { in item co2DoseCommand : Co2DoseCommand; }
    port def HeartbeatOutPort { out item heartbeat : Heartbeat; }
    port def HeartbeatInPort { in item heartbeat : Heartbeat; }
    port def SafeCommandOutPort { out item safePositionCommand : SafePositionCommand; }
    port def SafeCommandInPort { in item safePositionCommand : SafePositionCommand; }

    // ---------- Interface definitions ----------
    interface def UserInteractionInterface {
        end port grower : UserInteractionPort;
        end port ui : ~UserInteractionPort;
    }
    interface def SetpointInterface {
        end port source : SetpointPort;
        end port target : SetpointInPort;
    }
    interface def TemperatureSignalInterface {
        end port source : TemperatureOutPort;
        end port target : TemperatureInPort;
    }
    interface def HumiditySignalInterface {
        end port source : HumidityOutPort;
        end port target : HumidityInPort;
    }
    interface def LightSignalInterface {
        end port source : LightOutPort;
        end port target : LightInPort;
    }
    interface def HeatCommandInterface {
        end port source : HeatOutPort;
        end port target : HeatInPort;
    }
    interface def VentCommandInterface {
        end port source : VentOutPort;
        end port target : VentInPort;
    }
    interface def ScreenCommandInterface {
        end port source : ScreenOutPort;
        end port target : ScreenInPort;
    }
    interface def Co2CommandInterface {
        end port source : Co2OutPort;
        end port target : Co2InPort;
    }
    interface def HeartbeatInterface {
        end port source : HeartbeatOutPort;
        end port target : HeartbeatInPort;
    }
    interface def SafeCommandInterface {
        end port source : SafeCommandOutPort;
        end port target : SafeCommandInPort;
    }

    // ---------- Part definitions ----------
    part def GreenhouseSystem;

    part def Grower {
        port uiPort : UserInteractionPort;
    }
    part def SetpointUi {
        port growerPort : ~UserInteractionPort;
        port setpointOut : SetpointPort;
        attribute maxItemsPerScreen : Integer;
    }
    part def ClimateController {
        port setpointIn : SetpointInPort;
        port temperatureIn : TemperatureInPort;
        port humidityIn : HumidityInPort;
        port lightIn : LightInPort;
        port heatOut : HeatOutPort;
        port ventOut : VentOutPort;
        port screenOut : ScreenOutPort;
        port co2Out : Co2OutPort;
        port heartbeatOut : HeartbeatOutPort;
        attribute airTemperatureSetpointDay : Real;      // degC
        attribute airTemperatureSetpointNight : Real;    // degC
        attribute humidityHighLimit : Real;              // percent
        attribute daylightThreshold : Real;              // W/m2
        attribute nightThreshold : Real;                 // W/m2
        attribute heartbeatPeriod : DurationValue;       // s
    }
    part def VentFailsafeMonitor {
        port heartbeatIn : HeartbeatInPort;
        port safeOut : SafeCommandOutPort;
        attribute heartbeatTimeout : DurationValue;      // s
        attribute safeVentPosition : String = "Closed";
    }
    part def AirTemperatureSensor {
        port readingOut : TemperatureOutPort;
    }
    part def HumiditySensor {
        port readingOut : HumidityOutPort;
    }
    part def LightSensor {
        port readingOut : LightOutPort;
    }
    part def HeatingActuator {
        port commandIn : HeatInPort;
    }
    part def VentActuator {
        port commandIn : VentInPort;
        port safeIn : SafeCommandInPort;
    }
    part def ScreenActuator {
        port commandIn : ScreenInPort;
    }
    part def Co2Doser {
        port commandIn : Co2InPort;
    }

    // ---------- Requirements ----------
    requirement def GreenhouseRequirement;

    requirement <'R-001'> temperatureSetpointHolding : GreenhouseRequirement {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
    }
    requirement <'R-002'> humidityVenting : GreenhouseRequirement {
        doc /* The roof vents shall open when the humidity is too high. */
    }
    requirement <'R-003'> nightScreenClosing : GreenhouseRequirement {
        doc /* The energy screen shall close at night to reduce heat loss. */
    }
    requirement <'CO2'> co2Dosing : GreenhouseRequirement {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
    }
    requirement <'CO2-2'> setpointChangeFromOfficePc : GreenhouseRequirement {
        doc /* The grower shall be able to change setpoints from the office PC. */
    }
    requirement <'CO2-3'> minimalEnergyUse : GreenhouseRequirement {
        doc /* The system should use as little energy as possible. */
    }
    requirement <'R-007'> ventFailsafe : GreenhouseRequirement {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
    }
    requirement <'R-008'> clearSoftwareScreens : GreenhouseRequirement {
        doc /* The screens of the software should be clear and not overloaded. */
    }

    // ---------- System ----------
    part greenhouseClimateControlSystem : GreenhouseSystem {
        part grower : Grower;
        part setpointUi : SetpointUi;
        part climateController : ClimateController;
        part ventFailsafeMonitor : VentFailsafeMonitor;
        part airTemperatureSensor : AirTemperatureSensor;
        part humiditySensor : HumiditySensor;
        part lightSensor : LightSensor;
        part heatingActuator : HeatingActuator;
        part ventActuator : VentActuator;
        part screenActuator : ScreenActuator;
        part co2Doser : Co2Doser;

        interface growerToUi : UserInteractionInterface
            connect grower.uiPort to setpointUi.growerPort;
        interface uiToController : SetpointInterface
            connect source ::> setpointUi.setpointOut to target ::> climateController.setpointIn;
        interface temperatureToController : TemperatureSignalInterface
            connect source ::> airTemperatureSensor.readingOut to target ::> climateController.temperatureIn;
        interface humidityToController : HumiditySignalInterface
            connect source ::> humiditySensor.readingOut to target ::> climateController.humidityIn;
        interface lightToController : LightSignalInterface
            connect source ::> lightSensor.readingOut to target ::> climateController.lightIn;
        interface controllerToHeating : HeatCommandInterface
            connect source ::> climateController.heatOut to target ::> heatingActuator.commandIn;
        interface controllerToVents : VentCommandInterface
            connect source ::> climateController.ventOut to target ::> ventActuator.commandIn;
        interface controllerToScreen : ScreenCommandInterface
            connect source ::> climateController.screenOut to target ::> screenActuator.commandIn;
        interface controllerToCo2 : Co2CommandInterface
            connect source ::> climateController.co2Out to target ::> co2Doser.commandIn;
        interface controllerHeartbeat : HeartbeatInterface
            connect source ::> climateController.heartbeatOut to target ::> ventFailsafeMonitor.heartbeatIn;
        interface failsafeToVents : SafeCommandInterface
            connect source ::> ventFailsafeMonitor.safeOut to target ::> ventActuator.safeIn;

        // ---------- Allocations ----------
        satisfy 'R-001' by greenhouseClimateControlSystem.climateController;
        satisfy 'R-001' by greenhouseClimateControlSystem.airTemperatureSensor;
        satisfy 'R-001' by greenhouseClimateControlSystem.heatingActuator;
        satisfy 'R-002' by greenhouseClimateControlSystem.climateController;
        satisfy 'R-002' by greenhouseClimateControlSystem.humiditySensor;
        satisfy 'R-002' by greenhouseClimateControlSystem.ventActuator;
        satisfy 'R-003' by greenhouseClimateControlSystem.climateController;
        satisfy 'R-003' by greenhouseClimateControlSystem.lightSensor;
        satisfy 'R-003' by greenhouseClimateControlSystem.screenActuator;
        satisfy 'CO2' by greenhouseClimateControlSystem.climateController;
        satisfy 'CO2' by greenhouseClimateControlSystem.co2Doser;
        satisfy 'CO2-2' by greenhouseClimateControlSystem.setpointUi;
        satisfy 'CO2-3' by greenhouseClimateControlSystem.climateController;
        satisfy 'R-007' by greenhouseClimateControlSystem.ventFailsafeMonitor;
        satisfy 'R-007' by greenhouseClimateControlSystem.ventActuator;
        satisfy 'R-008' by greenhouseClimateControlSystem.setpointUi;
    }

    // ---------- Verification cases ----------
    verification def VerificationCase {
        subject system : GreenhouseSystem;
    }

    verification verifyTemperatureHolding : VerificationCase {
        doc /* Method: test. Apply day and night setpoints with disturbances and check that air temperature stays within the agreed tolerance of the setpoint. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'R-001'; }
    }
    verification verifyHumidityVenting : VerificationCase {
        doc /* Method: test. Raise the humidity signal above the limit and check that the vent command opens the vents. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'R-002'; }
    }
    verification verifyNightScreen : VerificationCase {
        doc /* Method: test. Simulate light level falling below the night threshold and check that the screen closes. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'R-003'; }
    }
    verification verifyCo2Dosing : VerificationCase {
        doc /* Method: test. Check that CO2 is dosed only when it is daylight and the vents are closed. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'CO2'; }
    }
    verification verifySetpointChange : VerificationCase {
        doc /* Method: demonstration. Grower changes a setpoint at the office PC and the new value takes effect in the controller. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'CO2-2'; }
    }
    verification verifyEnergyUse : VerificationCase {
        doc /* Method: analysis. Compare energy consumption of the control strategy with a baseline for the same climate outcome. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'CO2-3'; }
    }
    verification verifyFailsafeVents : VerificationCase {
        doc /* Method: test. Stop the controller heartbeat and check that the vents reach the safe position within the timeout. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'R-007'; }
    }
    verification verifyScreenUsability : VerificationCase {
        doc /* Method: inspection. Review screens against a usability checklist and with grower feedback. */
        subject system : GreenhouseSystem = greenhouseClimateControlSystem;
        objective { verify 'R-008'; }
    }
}
```