```sysml
package ThemasModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TemperatureReading;
    item def UnitCommand;
    item def AlarmSignal;
    item def SettingChange;
    item def DeniedRequestEvent;
    item def ReportRequest;
    item def ReportData;

    // ---------------- Ports ----------------
    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def UnitCommandPort {
        out item command : UnitCommand;
    }
    port def AlarmPort {
        out item alarm : AlarmSignal;
    }
    port def SettingPort {
        out item setting : SettingChange;
    }
    port def EventPort {
        out item deniedEvent : DeniedRequestEvent;
    }
    port def ReportRequestPort {
        out item request : ReportRequest;
    }
    port def ReportPort {
        out item report : ReportData;
    }

    // ---------------- Structure ----------------
    part def Thermostat {
        port readingOut : TemperaturePort;
        port settingIn : ~SettingPort;
        attribute identifier : String;
        attribute reportedDeviation : Real;   // degrees Fahrenheit
        attribute currentTemperature : Real;  // degrees Fahrenheit
        attribute temperatureSetting : Real;  // degrees Fahrenheit
    }

    part def HeatingCoolingUnit {
        port commandIn : ~UnitCommandPort;
        port eventOut : EventPort;
        attribute isOn : Boolean;
    }

    part def InitializationFile {
        attribute unitDefinitions : String;
    }

    part def OperatingSystem {
        attribute name : String = "Microsoft Windows NT";
    }

    part def InitializationManager {
        port commandOut : UnitCommandPort;
        port readingIn : ~TemperaturePort;
        attribute turnsOffAllUnitsFirst : Boolean = true;
        attribute checksAllThermostatsAfterwards : Boolean = true;
    }

    part def UnitController {
        port commandOut : UnitCommandPort;
        port eventIn : ~EventPort;
        attribute maxUnitsOn : Integer;
        attribute unitsOn : Integer;
        attribute activationThreshold : Real;
    }

    part def TemperatureValidator {
        port readingIn : ~TemperaturePort;
        port validReadingOut : TemperaturePort;
        port alarmOut : AlarmPort;
        attribute minValidTemperature : Real;
        attribute maxValidTemperature : Real;
        attribute respondsOnlyToValidTemperatures : Boolean = true;
    }

    part def TemperatureMonitor {
        port readingIn : ~TemperaturePort;
        port commandOut : UnitCommandPort;
        port alarmOut : AlarmPort;
        port settingIn : ~SettingPort;
        attribute overtemperatureLimit : Real;
        attribute activationDifference : Real;
    }

    part def UtilizationRecorder {
        port eventIn : ~EventPort;
        port reportDataOut : ReportPort;
        attribute recordedEventCount : Integer;
    }

    part def AlarmManager {
        port alarmIn : ~AlarmPort;
        attribute alarmActive : Boolean;
    }

    part def SupervisorInterface {
        port settingOut : SettingPort;
        port reportRequestOut : ReportRequestPort;
        port reportIn : ~ReportPort;
        port alarmIn : ~AlarmPort;
        attribute reportTypeCount : Integer = 2;
        attribute historyMonths : Integer = 12;
    }

    part def ReportGenerator {
        port reportRequestIn : ~ReportRequestPort;
        port reportDataIn : ~ReportPort;
        port reportOut : ReportPort;
        attribute historyMonths : Integer = 12;
    }

    part def ThemasSystem {
        part operatingSystem : OperatingSystem;
        part initializationFile : InitializationFile;
        part thermostat : Thermostat;
        part unit : HeatingCoolingUnit;
        part initializationManager : InitializationManager;
        part unitController : UnitController;
        part temperatureValidator : TemperatureValidator;
        part temperatureMonitor : TemperatureMonitor;
        part utilizationRecorder : UtilizationRecorder;
        part alarmManager : AlarmManager;
        part supervisorInterface : SupervisorInterface;
        part reportGenerator : ReportGenerator;

        attribute maxDeviation : Real = 3;  // degrees Fahrenheit

        connect thermostat.readingOut to temperatureValidator.readingIn;
        connect temperatureValidator.validReadingOut to temperatureMonitor.readingIn;
        connect temperatureValidator.alarmOut to alarmManager.alarmIn;
        connect temperatureMonitor.alarmOut to alarmManager.alarmIn;
        connect temperatureMonitor.commandOut to unit.commandIn;
        connect supervisorInterface.settingOut to temperatureMonitor.settingIn;
        connect unit.eventOut to utilizationRecorder.eventIn;
        connect utilizationRecorder.reportDataOut to reportGenerator.reportDataIn;
        connect supervisorInterface.reportRequestOut to reportGenerator.reportRequestIn;
        connect reportGenerator.reportOut to supervisorInterface.reportIn;
    }

    part themasSystem : ThemasSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> windowsNtOperatingSystem {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
    }

    requirement <'R-002'> controlHeatingCoolingUnits {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. The definitions of the individual heating and cooling systems reside in an initialization file. */
    }

    requirement <'R-003'> uniqueThermostatIdentifier {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
    }

    requirement <'R-004'> maxUnitsOn {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
        subject controller : UnitController;
        require constraint { controller.unitsOn <= controller.maxUnitsOn }
    }

    requirement <'R-005'> maxTemperatureDeviation {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
        subject thermostat : Thermostat;
        attribute deviationLimit : Real = 3;
        require constraint { thermostat.reportedDeviation <= deviationLimit }
    }

    requirement <'R-006'> initializeSystem {
        doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
    }

    requirement <'R-007'> validateTemperature {
        doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
    }

    requirement <'R-008'> detectOvertemperature {
        doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
    }

    requirement <'R-009'> activateUnitOnDeviation {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
        subject monitor : TemperatureMonitor;
    }

    requirement <'R-010'> recordDeniedRequests {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports. */
    }

    requirement <'R-011'> generateAlarm {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }

    requirement <'R-012'> changeThermostatSetting {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
    }

    requirement <'R-013'> selectReportType {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
    }

    // ---------------- Satisfaction ----------------
    satisfy windowsNtOperatingSystem by themasSystem.operatingSystem;

    satisfy controlHeatingCoolingUnits by themasSystem.unitController;
    satisfy controlHeatingCoolingUnits by themasSystem.initializationFile;
    satisfy controlHeatingCoolingUnits by themasSystem.unit;

    satisfy uniqueThermostatIdentifier by themasSystem.thermostat;

    satisfy maxUnitsOn by themasSystem.unitController;

    satisfy maxTemperatureDeviation by themasSystem.temperatureValidator;
    satisfy maxTemperatureDeviation by themasSystem.thermostat;

    satisfy initializeSystem by themasSystem.initializationManager;

    satisfy validateTemperature by themasSystem.temperatureValidator;

    satisfy detectOvertemperature by themasSystem.temperatureMonitor;

    satisfy activateUnitOnDeviation by themasSystem.temperatureMonitor;
    satisfy activateUnitOnDeviation by themasSystem.unitController;

    satisfy recordDeniedRequests by themasSystem.utilizationRecorder;
    satisfy recordDeniedRequests by themasSystem.unit;

    satisfy generateAlarm by themasSystem.alarmManager;
    satisfy generateAlarm by themasSystem.temperatureValidator;
    satisfy generateAlarm by themasSystem.temperatureMonitor;

    satisfy changeThermostatSetting by themasSystem.supervisorInterface;
    satisfy changeThermostatSetting by themasSystem.temperatureMonitor;

    satisfy selectReportType by themasSystem.supervisorInterface;
    satisfy selectReportType by themasSystem.reportGenerator;

    // ---------------- Verification ----------------
    verification def PlatformVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify windowsNtOperatingSystem;
        }
    }
    verification platformVerification : PlatformVerification;

    verification initializationVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify controlHeatingCoolingUnits;
            verify initializeSystem;
        }
    }

    verification thermostatIdentityVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify uniqueThermostatIdentifier;
        }
    }

    verification unitLimitVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify maxUnitsOn;
        }
    }

    verification deviationVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify maxTemperatureDeviation;
        }
    }

    verification temperatureValidationVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify validateTemperature;
        }
    }

    verification monitoringVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify detectOvertemperature;
            verify activateUnitOnDeviation;
        }
    }

    verification utilizationVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify recordDeniedRequests;
        }
    }

    verification alarmVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify generateAlarm;
        }
    }

    verification supervisorSettingVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify changeThermostatSetting;
        }
    }

    verification reportVerification {
        subject testSubject : ThemasSystem;
        objective {
            verify selectReportType;
        }
    }
}
```