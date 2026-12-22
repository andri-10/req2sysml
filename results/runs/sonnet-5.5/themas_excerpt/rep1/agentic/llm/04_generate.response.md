```sysml
package ThemasSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TemperatureReading;
    item def ValidatedReading;
    item def AlarmTrigger;
    item def AlarmNotification;
    item def SetpointChange;
    item def UnitRequest;
    item def UnitCommand;
    item def SystemEvent;
    item def HistoryQuery;
    item def HistoryData;
    item def ReportRequest;
    item def Report;

    // ---------------- Port definitions ----------------
    port def TemperatureReportPort { out item reading : TemperatureReading; }
    port def ValidatedReadingPort { out item reading : ValidatedReading; }
    port def AlarmTriggerPort { out item trigger : AlarmTrigger; }
    port def AlarmNotificationPort { out item notification : AlarmNotification; }
    port def SetpointPort { out item change : SetpointChange; }
    port def UnitRequestPort { out item request : UnitRequest; }
    port def UnitCommandPort { out item command : UnitCommand; }
    port def EventRecordPort { out item record : SystemEvent; }
    port def ReportDataPort {
        out item query : HistoryQuery;
        in item data : HistoryData;
    }
    port def ReportServicePort {
        out item request : ReportRequest;
        in item report : Report;
    }
    port def SupervisorConsolePort {
        out item setpointChange : SetpointChange;
        out item reportRequest : ReportRequest;
        in item report : Report;
        in item alarm : AlarmNotification;
    }

    // ---------------- Interface definitions ----------------
    interface def TemperatureReportInterface {
        end source : TemperatureReportPort;
        end target : ~TemperatureReportPort;
    }
    interface def ValidatedReadingInterface {
        end source : ValidatedReadingPort;
        end target : ~ValidatedReadingPort;
    }
    interface def AlarmTriggerInterface {
        end source : AlarmTriggerPort;
        end target : ~AlarmTriggerPort;
    }
    interface def AlarmNotificationInterface {
        end source : AlarmNotificationPort;
        end target : ~AlarmNotificationPort;
    }
    interface def SetpointInterface {
        end source : SetpointPort;
        end target : ~SetpointPort;
    }
    interface def UnitRequestInterface {
        end source : UnitRequestPort;
        end target : ~UnitRequestPort;
    }
    interface def UnitCommandInterface {
        end source : UnitCommandPort;
        end target : ~UnitCommandPort;
    }
    interface def EventRecordInterface {
        end source : EventRecordPort;
        end target : ~EventRecordPort;
    }
    interface def ReportDataInterface {
        end source : ReportDataPort;
        end target : ~ReportDataPort;
    }
    interface def ReportServiceInterface {
        end source : ReportServicePort;
        end target : ~ReportServicePort;
    }
    interface def SupervisorConsoleInterface {
        end source : SupervisorConsolePort;
        end target : ~SupervisorConsolePort;
    }

    // ---------------- Part definitions ----------------
    part def ThermostatMonitor {
        port rawReadingIn : ~TemperatureReportPort;
        port validReadingOut : ValidatedReadingPort;
        port invalidReadingOut : AlarmTriggerPort;
        attribute thermostatId : String;
        // degrees Fahrenheit (no predefined unit)
        attribute maxReportedDeviation : Real = 3;
        attribute validRangeMin : Real;
        attribute validRangeMax : Real;
    }

    part def ControlLogic {
        port validReadingIn : ~ValidatedReadingPort;
        port setpointIn : ~SetpointPort;
        port unitRequestOut : UnitRequestPort;
        port limitAlarmOut : AlarmTriggerPort;
        // degrees Fahrenheit (no predefined unit)
        attribute overtemperatureLimit : Real;
        attribute activationThreshold : Real;
    }

    part def UnitController {
        port unitRequestIn : ~UnitRequestPort;
        port unitCommandOut : UnitCommandPort;
        port denialEventOut : EventRecordPort;
        attribute maxUnitsOn : Integer;
    }

    part def AlarmManager {
        port invalidReadingIn : ~AlarmTriggerPort;
        port limitAlarmIn : ~AlarmTriggerPort;
        port alarmOut : AlarmNotificationPort;
        port alarmEventOut : EventRecordPort;
    }

    part def HistoryStore {
        port denialEventIn : ~EventRecordPort;
        port alarmEventIn : ~EventRecordPort;
        port dataQueryPort : ~ReportDataPort;
        attribute retentionPeriodMonths : Integer = 12;
    }

    part def ReportGenerator {
        port reportServicePort : ~ReportServicePort;
        port dataQueryPort : ReportDataPort;
        attribute historyReportPeriod : Integer = 12;
    }

    part def SupervisorInterface {
        port consolePort : ~SupervisorConsolePort;
        port setpointOut : SetpointPort;
        port reportServicePort : ReportServicePort;
        port alarmIn : ~AlarmNotificationPort;
    }

    part def Supervisor {
        port consolePort : SupervisorConsolePort;
    }

    part def ThermostatDevice {
        port readingOut : TemperatureReportPort;
    }

    part def HeatingCoolingUnit {
        port commandIn : ~UnitCommandPort;
    }

    part def ThemasSystem {
        part thermostatMonitor : ThermostatMonitor;
        part controlLogic : ControlLogic;
        part unitController : UnitController;
        part alarmManager : AlarmManager;
        part historyStore : HistoryStore;
        part reportGenerator : ReportGenerator;
        part supervisorInterface : SupervisorInterface;

        // external actors
        part supervisor : Supervisor;
        part thermostatDevice : ThermostatDevice [1..*];
        part heatingCoolingUnit : HeatingCoolingUnit [1..*];

        interface thermostatToMonitor : TemperatureReportInterface connect
            source ::> thermostatDevice.readingOut to target ::> thermostatMonitor.rawReadingIn;
        interface monitorToControl : ValidatedReadingInterface connect
            source ::> thermostatMonitor.validReadingOut to target ::> controlLogic.validReadingIn;
        interface monitorToAlarm : AlarmTriggerInterface connect
            source ::> thermostatMonitor.invalidReadingOut to target ::> alarmManager.invalidReadingIn;
        interface controlToAlarm : AlarmTriggerInterface connect
            source ::> controlLogic.limitAlarmOut to target ::> alarmManager.limitAlarmIn;
        interface controlToUnits : UnitRequestInterface connect
            source ::> controlLogic.unitRequestOut to target ::> unitController.unitRequestIn;
        interface unitControllerToUnit : UnitCommandInterface connect
            source ::> unitController.unitCommandOut to target ::> heatingCoolingUnit.commandIn;
        interface denialToHistory : EventRecordInterface connect
            source ::> unitController.denialEventOut to target ::> historyStore.denialEventIn;
        interface alarmToHistory : EventRecordInterface connect
            source ::> alarmManager.alarmEventOut to target ::> historyStore.alarmEventIn;
        interface alarmToSupervisorInterface : AlarmNotificationInterface connect
            source ::> alarmManager.alarmOut to target ::> supervisorInterface.alarmIn;
        interface setpointToControl : SetpointInterface connect
            source ::> supervisorInterface.setpointOut to target ::> controlLogic.setpointIn;
        interface reportRequestPath : ReportServiceInterface connect
            source ::> supervisorInterface.reportServicePort to target ::> reportGenerator.reportServicePort;
        interface reportDataPath : ReportDataInterface connect
            source ::> reportGenerator.dataQueryPort to target ::> historyStore.dataQueryPort;
        interface supervisorConsoleLink : SupervisorConsoleInterface connect
            source ::> supervisor.consolePort to target ::> supervisorInterface.consolePort;
    }

    part themas : ThemasSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> windowsNtPlatform {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
    }

    requirement <'R-002'> controlHeatingCoolingUnits {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
    }

    requirement <'R-003'> uniqueThermostatIdentifier {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
    }

    requirement <'R-004'> maxUnitsOnLimit {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
    }

    requirement <'R-005'> maxReportedDeviationLimit {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
        subject monitor : ThermostatMonitor;
        attribute maxDeviationLimit : Real = 3;
        require constraint { monitor.maxReportedDeviation <= maxDeviationLimit }
    }

    requirement <'R-006'> initializationSequence {
        doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
    }

    requirement <'R-007'> validTemperatureRangeOnly {
        doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
    }

    requirement <'R-008'> overtemperatureDetection {
        doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
    }

    requirement <'R-009'> activateUnitOnThreshold {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
    }

    requirement <'R-010'> deniedRequestEvent {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
    }

    requirement <'R-011'> alarmConditions {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }

    requirement <'R-012'> supervisorChangeSetting {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
    }

    requirement <'R-013'> supervisorReports {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
        subject generator : ReportGenerator;
        attribute requiredPeriodMonths : Integer = 12;
        require constraint { generator.historyReportPeriod == requiredPeriodMonths }
    }

    // ---------------- Satisfaction ----------------
    satisfy windowsNtPlatform by themas.thermostatMonitor;
    satisfy windowsNtPlatform by themas.controlLogic;
    satisfy windowsNtPlatform by themas.unitController;
    satisfy windowsNtPlatform by themas.alarmManager;
    satisfy windowsNtPlatform by themas.historyStore;
    satisfy windowsNtPlatform by themas.reportGenerator;
    satisfy windowsNtPlatform by themas.supervisorInterface;

    satisfy controlHeatingCoolingUnits by themas.unitController;

    satisfy uniqueThermostatIdentifier by themas.thermostatMonitor;

    satisfy maxUnitsOnLimit by themas.unitController;

    satisfy maxReportedDeviationLimit by themas.thermostatMonitor;

    satisfy initializationSequence by themas.controlLogic;
    satisfy initializationSequence by themas.unitController;

    satisfy validTemperatureRangeOnly by themas.thermostatMonitor;

    satisfy overtemperatureDetection by themas.controlLogic;

    satisfy activateUnitOnThreshold by themas.controlLogic;

    satisfy deniedRequestEvent by themas.unitController;
    satisfy deniedRequestEvent by themas.historyStore;

    satisfy alarmConditions by themas.alarmManager;

    satisfy supervisorChangeSetting by themas.supervisorInterface;
    satisfy supervisorChangeSetting by themas.controlLogic;

    satisfy supervisorReports by themas.reportGenerator;
    satisfy supervisorReports by themas.supervisorInterface;

    // ---------------- Verification ----------------
    verification verifyPlatform {
        doc /* Method: test. Install and execute the full system on Windows NT and run the functional test suite. */
        subject testSubject : ThemasSystem;
        objective {
            verify windowsNtPlatform;
        }
    }

    verification verifyUnitControl {
        doc /* Method: test. Command all defined units and attempt to exceed the maximum number on; confirm the excess requests are denied. */
        subject testSubject : ThemasSystem;
        objective {
            verify controlHeatingCoolingUnits;
            verify maxUnitsOnLimit;
        }
    }

    verification verifyThermostatIdentity {
        doc /* Method: inspection. Inspect the configuration and the readings to confirm each thermostat has a unique ID. */
        subject testSubject : ThemasSystem;
        objective {
            verify uniqueThermostatIdentifier;
        }
    }

    verification verifyReportedDeviation {
        doc /* Method: analysis. Analyse reported versus reference temperature to show the deviation is at most 3 degrees Fahrenheit. */
        subject testSubject : ThemasSystem;
        objective {
            verify maxReportedDeviationLimit;
        }
    }

    verification verifyInitialization {
        doc /* Method: test. Initialize with units on and thermostats demanding heat or cooling; confirm all units go off first and the required units are then turned on. */
        subject testSubject : ThemasSystem;
        objective {
            verify initializationSequence;
        }
    }

    verification verifyRangeFiltering {
        doc /* Method: test. Inject in-range, out-of-range and over-limit readings; confirm only in-range readings drive control and the invalid or over-limit ones raise alarms. */
        subject testSubject : ThemasSystem;
        objective {
            verify validTemperatureRangeOnly;
            verify alarmConditions;
        }
    }

    verification verifyOvertemperatureDetection {
        doc /* Method: test. Vary readings and settings around the overtemperature limit and the activation threshold; confirm detection and unit activation. */
        subject testSubject : ThemasSystem;
        objective {
            verify overtemperatureDetection;
            verify activateUnitOnThreshold;
        }
    }

    verification verifyDenialEvent {
        doc /* Method: test. Force a denied on-request and confirm an event is generated and recorded in the history. */
        subject testSubject : ThemasSystem;
        objective {
            verify deniedRequestEvent;
        }
    }

    verification verifySetpointChange {
        doc /* Method: demonstration. Supervisor changes the setting of each thermostat and the new setting takes effect. */
        subject testSubject : ThemasSystem;
        objective {
            verify supervisorChangeSetting;
        }
    }

    verification verifyReports {
        doc /* Method: test. Request the twelve-month operational history and a statistical summary for a selected month; check the content and period. */
        subject testSubject : ThemasSystem;
        objective {
            verify supervisorReports;
        }
    }
}
```