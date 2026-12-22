```sysml
package ClimateControlSystemModel {

    // ---------------- Items ----------------
    item def SensorReading;
    item def ActuatorCommand;
    item def Setpoint;
    item def Heartbeat;
    item def SetpointRequest;
    item def UiRequest;

    // ---------------- Port definitions ----------------
    port def SensorDataPort {
        out item sensorReading : SensorReading;
    }
    port def ActuatorCommandPort {
        out item actuatorCommand : ActuatorCommand;
    }
    port def SetpointPort {
        out item setpoint : Setpoint;
    }
    port def HeartbeatPort {
        out item heartbeat : Heartbeat;
    }
    port def UiRequestPort {
        out item uiRequest : UiRequest;
    }
    port def SetpointRequestPort {
        out item setpointRequest : SetpointRequest;
    }

    // ---------------- Requirements ----------------
    requirement <'R-001'> temperatureSetpointControl {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
    }

    requirement <'R-002'> humidityVentOpening {
        doc /* The roof vents shall open when the humidity is too high. */
    }

    requirement <'R-003'> nightEnergyScreenClosure {
        doc /* The energy screen shall close at night to reduce heat loss. */
    }

    requirement <'CO2'> co2DosingConditions {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
    }

    requirement <'CO2-2'> officeSetpointChange {
        doc /* The grower shall be able to change setpoints from the office PC. */
    }

    requirement <'CO2-3'> energyEfficientControl {
        doc /* The system should use as little energy as possible. */
    }

    requirement <'R-007'> failsafeVentPosition {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
    }

    requirement <'R-008'> userScreenClarity {
        doc /* The screens of the software should be clear and not overloaded. */
    }

    // ---------------- Internal part definitions ----------------
    part def ClimateComputer {
        port sensorIn : ~SensorDataPort;
        port setpointIn : ~SetpointPort;
        port ventCmdOut : ActuatorCommandPort;
        port screenCmdOut : ActuatorCommandPort;
        port co2CmdOut : ActuatorCommandPort;
        port heartbeatOut : HeartbeatPort;

        attribute dayTemperatureSetpoint : ScalarValues::Real;     // degC
        attribute nightTemperatureSetpoint : ScalarValues::Real;   // degC
        attribute humidityHighThreshold : ScalarValues::Real;      // percent
    }

    part def VentDrive {
        port cmdIn : ~ActuatorCommandPort;
        port failsafeIn : ~ActuatorCommandPort;
    }

    part def EnergyScreenDrive {
        port cmdIn : ~ActuatorCommandPort;
    }

    part def Co2Doser {
        port cmdIn : ~ActuatorCommandPort;
    }

    part def FailsafeWatchdog {
        port heartbeatIn : ~HeartbeatPort;
        port safeCmdOut : ActuatorCommandPort;

        attribute heartbeatTimeout : ScalarValues::Real;           // s (value not specified in requirements)
    }

    part def SetpointEditor {
        port requestIn : ~SetpointRequestPort;
        port setpointOut : SetpointPort;
    }

    part def ClimateUserInterface {
        port screenIn : ~UiRequestPort;
        port requestOut : SetpointRequestPort;
    }

    // ---------------- Internal system ----------------
    part def ClimateControlSystem {
        part climateComputer : ClimateComputer;
        part ventDrive : VentDrive;
        part energyScreenDrive : EnergyScreenDrive;
        part co2Doser : Co2Doser;
        part failsafeWatchdog : FailsafeWatchdog;
        part setpointEditor : SetpointEditor;
        part userInterface : ClimateUserInterface;

        connection ventCommand connect climateComputer.ventCmdOut to ventDrive.cmdIn;
        connection screenCommand connect climateComputer.screenCmdOut to energyScreenDrive.cmdIn;
        connection co2Command connect climateComputer.co2CmdOut to co2Doser.cmdIn;
        connection heartbeatLink connect climateComputer.heartbeatOut to failsafeWatchdog.heartbeatIn;
        connection failsafeVentOverride connect failsafeWatchdog.safeCmdOut to ventDrive.failsafeIn;
        connection setpointRequest connect userInterface.requestOut to setpointEditor.requestIn;
        connection setpointUpdate connect setpointEditor.setpointOut to climateComputer.setpointIn;
    }

    // ---------------- External actors ----------------
    part def Grower {
        doc /* External actor who selects setpoints and monitors the greenhouse. */
    }

    part def OfficePc {
        port uiOut : UiRequestPort;
    }

    part def GreenhouseEnvironment {
        port sensorOut : SensorDataPort;
    }

    // ---------------- System context ----------------
    part def ClimateControlContext {
        part climateControlSystem : ClimateControlSystem;
        part grower : Grower;
        part officePc : OfficePc;
        part greenhouseEnvironment : GreenhouseEnvironment;

        connection sensorFeed connect greenhouseEnvironment.sensorOut to climateControlSystem.climateComputer.sensorIn;
        connection uiToOffice connect officePc.uiOut to climateControlSystem.userInterface.screenIn;
    }

    part climateControlContext : ClimateControlContext;

    // ---------------- Allocations (requirement satisfaction) ----------------
    satisfy temperatureSetpointControl by climateControlContext.climateControlSystem.climateComputer;
    satisfy humidityVentOpening by climateControlContext.climateControlSystem.ventDrive;
    satisfy nightEnergyScreenClosure by climateControlContext.climateControlSystem.energyScreenDrive;
    satisfy co2DosingConditions by climateControlContext.climateControlSystem.co2Doser;
    satisfy officeSetpointChange by climateControlContext.climateControlSystem.setpointEditor;
    satisfy energyEfficientControl by climateControlContext.climateControlSystem.climateComputer;
    satisfy failsafeVentPosition by climateControlContext.climateControlSystem.failsafeWatchdog;
    satisfy userScreenClarity by climateControlContext.climateControlSystem.userInterface;

    // ---------------- Verification cases ----------------
    verification verifyTemperatureSetpointTracking {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: test. Simulate greenhouse thermal response and confirm air temperature stays within tolerance of day and night setpoints. */
        }
        verify requirement temperatureSetpointControl;
    }

    verification verifyHumidityVentOpening {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: test. Inject high humidity readings and confirm the vents open. */
        }
        verify requirement humidityVentOpening;
    }

    verification verifyNightScreenClosure {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: test. Trigger night mode and confirm the energy screen closes. */
        }
        verify requirement nightEnergyScreenClosure;
    }

    verification verifyCo2DosingConditions {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: test. Confirm CO2 is dosed only in daylight with vents closed and not otherwise. */
        }
        verify requirement co2DosingConditions;
    }

    verification verifySetpointChangeFromOfficePc {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: demonstration. From the office PC, change day and night setpoints and confirm the climate computer applies them. */
        }
        verify requirement officeSetpointChange;
    }

    verification verifyEnergyConsumption {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: analysis. Simulate a season with the control strategy and compare energy use against a baseline. */
        }
        verify requirement energyEfficientControl;
    }

    verification verifyVentSafePositionOnFailure {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: test. Stop the heartbeat and confirm the watchdog moves the vents to the safe position within the timeout. */
        }
        verify requirement failsafeVentPosition;
    }

    verification inspectUserScreenClarity {
        subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
        objective {
            doc /* Method: inspection. Review the user screens against usability heuristics for clarity and uncluttered layout. */
        }
        verify requirement userScreenClarity;
    }
}
```