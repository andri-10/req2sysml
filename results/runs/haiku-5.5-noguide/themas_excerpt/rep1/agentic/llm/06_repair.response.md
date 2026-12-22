```sysml
package ThemasModel {

    // ---------------- Items ----------------
    item def TemperatureReading {
        attribute thermostatId : ScalarValues::String;
        attribute temperature : ScalarValues::Real;     // degF
    }
    item def ThermostatSetting {
        attribute thermostatId : ScalarValues::String;
        attribute setting : ScalarValues::Real;         // degF
    }
    item def SetpointCommand {
        attribute thermostatId : ScalarValues::String;
        attribute newSetting : ScalarValues::Real;      // degF
    }
    item def HeatingCoolingDemand;
    item def UnitCommand;
    item def AlarmCondition;
    item def SystemEvent;
    item def ReportRequest;
    item def Report;

    // ---------------- Port definitions ----------------
    port def ReadingPort {
        ref item reading : TemperatureReading;
    }
    port def SettingPort {
        ref item setting : ThermostatSetting;
        ref item setpointCommand : SetpointCommand;
    }
    port def DemandPort {
        ref item demand : HeatingCoolingDemand;
    }
    port def AlarmPort {
        ref item alarm : AlarmCondition;
    }
    port def CommandPort {
        ref item command : UnitCommand;
    }
    port def EventPort {
        ref item systemEvent : SystemEvent;
    }
    port def ReportPort {
        ref item reportRequest : ReportRequest;
        ref item report : Report;
    }

    // ---------------- Requirements ----------------
    requirement <'R-001'> platformRequirement {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
    }
    requirement <'R-002'> heatingCoolingControlRequirement {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
    }
    requirement <'R-003'> uniqueThermostatIdRequirement {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
    }
    requirement <'R-004'> concurrentUnitLimitRequirement {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
    }
    requirement <'R-005'> deviationLimitRequirement {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
    }
    requirement <'R-006'> initializationRequirement {
        doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
    }
    requirement <'R-007'> validRangeRequirement {
        doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
    }
    requirement <'R-008'> overtemperatureRequirement {
        doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
    }
    requirement <'R-009'> activationRequirement {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
    }
    requirement <'R-010'> deniedRequestEventRequirement {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
    }
    requirement <'R-011'> alarmRequirement {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }
    requirement <'R-012'> setpointChangeRequirement {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
    }
    requirement <'R-013'> reportRequirement {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
    }

    // ---------------- Internal component definitions ----------------
    part def ThermostatManager {
        in port readingIn : ReadingPort;
        out port readingOut : ReadingPort;
        out port settingOut : SettingPort;
        in port setpointCmdIn : SettingPort;

        attribute maxDeviation : ScalarValues::Real = 3.0;   // degF
        attribute validRangeMin : ScalarValues::Real;         // degF, not specified in requirements
        attribute validRangeMax : ScalarValues::Real;         // degF, not specified in requirements

        constraint deviationLimit { maxDeviation <= 3.0 }
    }

    part def TemperatureMonitor {
        in port readingIn : ReadingPort;
        in port settingIn : SettingPort;
        out port demandOut : DemandPort;
        out port alarmOut : AlarmPort;

        attribute overtemperatureLimit : ScalarValues::Real;  // degF, not specified in requirements
        attribute activationOffset : ScalarValues::Real;      // degF, not specified in requirements
    }

    part def HvacUnitController {
        in port demandIn : DemandPort;
        out port unitCmdOut : CommandPort;
        out port eventOut : EventPort;

        attribute maxConcurrentUnits : ScalarValues::Integer;  // not specified in requirements
    }

    part def EventRecorder {
        in port eventIn : EventPort;
        out port historyOut : EventPort;

        attribute retentionPeriod : ScalarValues::Integer = 12;  // months
    }

    part def ReportGenerator {
        in port reportReqIn : ReportPort;
        in port historyIn : EventPort;
        out port reportOut : ReportPort;
    }

    part def SupervisorConsole {
        out port setpointCmdOut : SettingPort;
        out port reportReqOut : ReportPort;
        in port alarmIn : AlarmPort;
        in port reportIn : ReportPort;
    }

    // ---------------- System of interest ----------------
    part def ThemasSystem {
        attribute targetOperatingSystem : ScalarValues::String = "Microsoft Windows NT";

        part thermostatManager : ThermostatManager;
        part temperatureMonitor : TemperatureMonitor;
        part hvacUnitController : HvacUnitController;
        part eventRecorder : EventRecorder;
        part reportGenerator : ReportGenerator;
        part supervisorConsole : SupervisorConsole;

        connect thermostatManager.readingOut to temperatureMonitor.readingIn;
        connect thermostatManager.settingOut to temperatureMonitor.settingIn;
        connect supervisorConsole.setpointCmdOut to thermostatManager.setpointCmdIn;
        connect temperatureMonitor.demandOut to hvacUnitController.demandIn;
        connect temperatureMonitor.alarmOut to supervisorConsole.alarmIn;
        connect hvacUnitController.eventOut to eventRecorder.eventIn;
        connect supervisorConsole.reportReqOut to reportGenerator.reportReqIn;
        connect eventRecorder.historyOut to reportGenerator.historyIn;
        connect reportGenerator.reportOut to supervisorConsole.reportIn;
    }

    // ---------------- External component definitions ----------------
    part def Thermostat {
        out port readingOut : ReadingPort;
        attribute thermostatId : ScalarValues::String;
    }

    part def HeatingCoolingUnit {
        in port cmdIn : CommandPort;
    }

    part def Supervisor;

    // ---------------- Context, allocations, and verification ----------------
    part def ThemasContext {
        part themas : ThemasSystem;
        part thermostat : Thermostat[1..*];
        part heatingCoolingUnit : HeatingCoolingUnit[1..*];
        part supervisor : Supervisor;

        connect thermostat.readingOut to themas.thermostatManager.readingIn;
        connect themas.hvacUnitController.unitCmdOut to heatingCoolingUnit.cmdIn;

        satisfy platformRequirement by themas;
        satisfy heatingCoolingControlRequirement by themas.hvacUnitController;
        satisfy uniqueThermostatIdRequirement by themas.thermostatManager;
        satisfy concurrentUnitLimitRequirement by themas.hvacUnitController;
        satisfy deviationLimitRequirement by themas.thermostatManager;
        satisfy initializationRequirement by themas.hvacUnitController;
        satisfy validRangeRequirement by themas.thermostatManager;
        satisfy overtemperatureRequirement by themas.temperatureMonitor;
        satisfy activationRequirement by themas.hvacUnitController;
        satisfy deniedRequestEventRequirement by themas.eventRecorder;
        satisfy alarmRequirement by themas.temperatureMonitor;
        satisfy setpointChangeRequirement by themas.supervisorConsole;
        satisfy reportRequirement by themas.reportGenerator;

        verification verifyPlatformCompatibility {
            doc /* Method: inspection. Confirm the build targets and runs on Microsoft Windows NT. */
            subject themas;
            objective { verify platformRequirement; }
        }
        verification verifyHeatingCoolingControl {
            doc /* Method: demonstration. Demonstrate commands switching each defined heating and cooling unit on and off. */
            subject themas;
            objective { verify heatingCoolingControlRequirement; }
        }
        verification verifyUniqueThermostatIds {
            doc /* Method: test. Register multiple thermostats and confirm each is addressed by a unique identifier and duplicates are rejected. */
            subject sut = themas.thermostatManager;
            objective { verify uniqueThermostatIdRequirement; }
        }
        verification verifyConcurrentUnitLimit {
            doc /* Method: test. Issue more activation requests than the maximum and confirm no more than the limit are on at once. */
            subject sut = themas.hvacUnitController;
            objective { verify concurrentUnitLimitRequirement; }
        }
        verification verifyDeviationLimit {
            doc /* Method: test. Inject readings with deviations at and beyond 3 degF and confirm the limit is enforced. */
            subject sut = themas.thermostatManager;
            objective { verify deviationLimitRequirement; }
        }
        verification verifyInitializationSequence {
            doc /* Method: test. Start the system and confirm all units are turned off before thermostats are evaluated and units are activated. */
            subject sut = themas.hvacUnitController;
            objective { verify initializationRequirement; }
        }
        verification verifyValidRangeFiltering {
            doc /* Method: test. Inject readings inside and outside the valid range and confirm only valid readings drive control. */
            subject sut = themas.thermostatManager;
            objective { verify validRangeRequirement; }
        }
        verification verifyOvertemperatureDetection {
            doc /* Method: test. Inject readings and setting changes above and below the overtemperature limits and confirm correct detection. */
            subject sut = themas.temperatureMonitor;
            objective { verify overtemperatureRequirement; }
        }
        verification verifyActivationOnDeviation {
            doc /* Method: demonstration. Raise temperature above setting by the predefined amount and confirm the correct unit activates. */
            subject sut = themas.hvacUnitController;
            objective { verify activationRequirement; }
        }
        verification verifyDeniedRequestEvent {
            doc /* Method: test. Force a unit activation to be denied and confirm an event is generated and stored. */
            subject sut = themas.eventRecorder;
            objective { verify deniedRequestEventRequirement; }
        }
        verification verifyAlarmGeneration {
            doc /* Method: test. Inject invalid readings and over-limit temperatures and confirm alarm conditions are raised. */
            subject sut = themas.temperatureMonitor;
            objective { verify alarmRequirement; }
        }
        verification verifySetpointChange {
            doc /* Method: demonstration. Supervisor changes the setting of each thermostat and the new setting takes effect. */
            subject sut = themas.supervisorConsole;
            objective { verify setpointChangeRequirement; }
        }
        verification verifyReportSelection {
            doc /* Method: demonstration. Supervisor requests the twelve-month history and a monthly statistical summary and both reports are correct. */
            subject sut = themas.reportGenerator;
            objective { verify reportRequirement; }
        }
    }
}
```