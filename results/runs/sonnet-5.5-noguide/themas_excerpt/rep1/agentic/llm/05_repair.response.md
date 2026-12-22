```sysml
package ThemasModel {
    private import ScalarValues::*;

    // ---------- Basic value types ----------
    attribute def DegreesFahrenheit :> Real;
    attribute def Months :> Integer;

    // ---------- Items exchanged ----------
    item def TemperatureReading {
        attribute thermostatId : String;
        attribute temperature : DegreesFahrenheit;
    }
    item def ValidatedReading {
        attribute thermostatId : String;
        attribute temperature : DegreesFahrenheit;
    }
    item def SettingChange {
        attribute thermostatId : String;
        attribute newSetting : DegreesFahrenheit;
    }
    item def UnitRequest {
        attribute unitOn : Boolean;
    }
    item def UnitCommand {
        attribute unitOn : Boolean;
    }
    item def ThemasEvent;
    item def HistoryRecord;
    item def HistoryQuery;
    item def HistoryData;
    item def ReportRequest;
    item def ReportDocument;
    item def AlarmNotice;

    // ---------- Port definitions ----------
    port def ReadingPort { out item reading : TemperatureReading; }
    port def ValidatedReadingPort { out item validated : ValidatedReading; }
    port def SettingPort { out item setting : SettingChange; }
    port def UnitRequestPort { out item request : UnitRequest; }
    port def UnitCommandPort { out item command : UnitCommand; }
    port def EventPort { out item evt : ThemasEvent; }
    port def RecordPort { out item record : HistoryRecord; }
    port def AlarmNoticePort { out item notice : AlarmNotice; }
    port def HistoryQueryPort {
        out item query : HistoryQuery;
        in item data : HistoryData;
    }
    port def ReportRequestPort {
        out item request : ReportRequest;
        in item document : ReportDocument;
    }
    port def SupervisorDialogPort {
        inout item settingChange : SettingChange;
        inout item reportRequest : ReportRequest;
        inout item reportDocument : ReportDocument;
        inout item alarmNotice : AlarmNotice;
    }

    // ---------- Interface definitions ----------
    interface def ReadingInterface { end supplier : ReadingPort; end consumer : ~ReadingPort; }
    interface def ValidatedReadingInterface { end supplier : ValidatedReadingPort; end consumer : ~ValidatedReadingPort; }
    interface def SettingInterface { end supplier : SettingPort; end consumer : ~SettingPort; }
    interface def UnitRequestInterface { end supplier : UnitRequestPort; end consumer : ~UnitRequestPort; }
    interface def UnitCommandInterface { end supplier : UnitCommandPort; end consumer : ~UnitCommandPort; }
    interface def EventInterface { end supplier : EventPort; end consumer : ~EventPort; }
    interface def RecordInterface { end supplier : RecordPort; end consumer : ~RecordPort; }
    interface def AlarmNoticeInterface { end supplier : AlarmNoticePort; end consumer : ~AlarmNoticePort; }
    interface def HistoryQueryInterface { end supplier : HistoryQueryPort; end consumer : ~HistoryQueryPort; }
    interface def ReportRequestInterface { end supplier : ReportRequestPort; end consumer : ~ReportRequestPort; }
    interface def SupervisorDialogInterface { end supplier : SupervisorDialogPort; end consumer : ~SupervisorDialogPort; }

    // ---------- External part definitions ----------
    part def Thermostat {
        doc /* External thermostat device that reports a temperature and holds a temperature setting. */
        attribute thermostatId : String;
        attribute currentSetting : DegreesFahrenheit;
        port readingOut : ReadingPort;
    }
    part def HeatingCoolingUnit {
        doc /* External heating or cooling unit switched on or off by THEMAS. */
        port commandIn : ~UnitCommandPort;
    }
    part def Supervisor {
        doc /* Human supervisor who changes settings and requests reports. */
        port consoleInOut : SupervisorDialogPort;
    }

    // ---------- Internal part definitions ----------
    part def ThermostatMonitor {
        doc /* Receives readings, associates each with the thermostat's unique identifier, checks valid range, maximum deviation and overtemperature limits, and forwards only valid readings. */
        attribute maxReportedDeviation : DegreesFahrenheit = 3;
        attribute validRangeMin : DegreesFahrenheit;
        attribute validRangeMax : DegreesFahrenheit;
        attribute overtemperatureLimit : DegreesFahrenheit;
        port readingIn : ~ReadingPort;
        port validatedOut : ValidatedReadingPort;
        port alarmTriggerOut : EventPort;
    }
    part def TemperatureController {
        doc /* Holds thermostat settings, applies setting changes, decides when to request unit activation, and runs the initialization sequence. */
        attribute activationDelta : DegreesFahrenheit;
        port validatedIn : ~ValidatedReadingPort;
        port settingIn : ~SettingPort;
        port unitRequestOut : UnitRequestPort;
        port alarmTriggerOut : EventPort;
    }
    part def UnitPowerLimiter {
        doc /* Switches units on or off, enforces the maximum number of units on at once, denies excess requests, and turns all units off on initialization. */
        attribute maxUnitsOn : Integer;
        port unitRequestIn : ~UnitRequestPort;
        port commandOut : UnitCommandPort;
        port denialOut : EventPort;
    }
    part def AlarmEventManager {
        doc /* Generates events and alarm conditions from triggers, notifies the console, and passes events to the history log. */
        port eventIn : ~EventPort;
        port recordOut : RecordPort;
        port alarmNoticeOut : AlarmNoticePort;
    }
    part def HistoryLog {
        doc /* Persistent store of events and operational data, retained for at least twelve months. */
        attribute retentionPeriodMonths : Months = 12;
        port recordIn : ~RecordPort;
        port queryIn : ~HistoryQueryPort;
    }
    part def ReportGenerator {
        doc /* Produces the twelve-month operational history report or the statistical summary for a selected month. */
        port requestIn : ~ReportRequestPort;
        port historyQueryOut : HistoryQueryPort;
    }
    part def SupervisorConsole {
        doc /* Supervisor interface for changing thermostat settings, selecting reports and receiving alarm notices. */
        port supervisorDialog : ~SupervisorDialogPort;
        port settingOut : SettingPort;
        port reportOut : ReportRequestPort;
        port alarmNoticeIn : ~AlarmNoticePort;
    }

    // ---------- System ----------
    part def ThemasSystem {
        doc /* THEMAS thermostat-driven heating and cooling management system hosted on Windows NT. */
        part thermostatMonitor : ThermostatMonitor;
        part temperatureController : TemperatureController;
        part unitPowerLimiter : UnitPowerLimiter;
        part alarmEventManager : AlarmEventManager;
        part historyLog : HistoryLog;
        part reportGenerator : ReportGenerator;
        part supervisorConsole : SupervisorConsole;

        interface monitorToController : ValidatedReadingInterface
            connect supplier ::> thermostatMonitor.validatedOut to consumer ::> temperatureController.validatedIn;
        interface monitorToAlarm : EventInterface
            connect supplier ::> thermostatMonitor.alarmTriggerOut to consumer ::> alarmEventManager.eventIn;
        interface controllerToAlarm : EventInterface
            connect supplier ::> temperatureController.alarmTriggerOut to consumer ::> alarmEventManager.eventIn;
        interface controllerToLimiter : UnitRequestInterface
            connect supplier ::> temperatureController.unitRequestOut to consumer ::> unitPowerLimiter.unitRequestIn;
        interface limiterToAlarm : EventInterface
            connect supplier ::> unitPowerLimiter.denialOut to consumer ::> alarmEventManager.eventIn;
        interface alarmToHistory : RecordInterface
            connect supplier ::> alarmEventManager.recordOut to consumer ::> historyLog.recordIn;
        interface alarmToConsole : AlarmNoticeInterface
            connect supplier ::> alarmEventManager.alarmNoticeOut to consumer ::> supervisorConsole.alarmNoticeIn;
        interface consoleToController : SettingInterface
            connect supplier ::> supervisorConsole.settingOut to consumer ::> temperatureController.settingIn;
        interface consoleToReports : ReportRequestInterface
            connect supplier ::> supervisorConsole.reportOut to consumer ::> reportGenerator.requestIn;
        interface reportsToHistory : HistoryQueryInterface
            connect supplier ::> reportGenerator.historyQueryOut to consumer ::> historyLog.queryIn;
    }

    // ---------- Context (system plus external actors) ----------
    part def ThemasContext {
        part thermostat : Thermostat[1..*];
        part heatingCoolingUnit : HeatingCoolingUnit[1..*];
        part supervisor : Supervisor;
        part themasSystem : ThemasSystem;

        interface thermostatToMonitor : ReadingInterface
            connect supplier ::> thermostat.readingOut to consumer ::> themasSystem.thermostatMonitor.readingIn;
        interface limiterToUnits : UnitCommandInterface
            connect supplier ::> themasSystem.unitPowerLimiter.commandOut to consumer ::> heatingCoolingUnit.commandIn;
        interface supervisorToConsole : SupervisorDialogInterface
            connect supplier ::> supervisor.consoleInOut to consumer ::> themasSystem.supervisorConsole.supervisorDialog;
    }

    part themasContext : ThemasContext;

    // ---------- Requirements ----------
    requirement <'R-001'> windowsNtPortability {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
    }
    requirement <'R-002'> controlUnits {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
    }
    requirement <'R-003'> uniqueThermostatId {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
    }
    requirement <'R-004'> maxUnitsOnLimit {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
    }
    requirement <'R-005'> maxReportedDeviationReq {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
        subject monitor : ThermostatMonitor;
        require constraint { monitor.maxReportedDeviation <= 3 }
    }
    requirement <'R-006'> initializationSequence {
        doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
    }
    requirement <'R-007'> validRangeResponse {
        doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
    }
    requirement <'R-008'> overtemperatureDetection {
        doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
    }
    requirement <'R-009'> activateUnit {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
    }
    requirement <'R-010'> deniedRequestEvent {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
    }
    requirement <'R-011'> alarmCondition {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }
    requirement <'R-012'> changeSetting {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
    }
    requirement <'R-013'> supervisorReports {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
        subject log : HistoryLog;
        require constraint { log.retentionPeriodMonths >= 12 }
    }

    // ---------- Satisfy (allocations) ----------
    satisfy windowsNtPortability by themasContext.themasSystem.thermostatMonitor;
    satisfy windowsNtPortability by themasContext.themasSystem.temperatureController;
    satisfy windowsNtPortability by themasContext.themasSystem.unitPowerLimiter;
    satisfy windowsNtPortability by themasContext.themasSystem.alarmEventManager;
    satisfy windowsNtPortability by themasContext.themasSystem.historyLog;
    satisfy windowsNtPortability by themasContext.themasSystem.reportGenerator;
    satisfy windowsNtPortability by themasContext.themasSystem.supervisorConsole;

    satisfy controlUnits by themasContext.themasSystem.temperatureController;
    satisfy controlUnits by themasContext.themasSystem.unitPowerLimiter;

    satisfy uniqueThermostatId by themasContext.themasSystem.thermostatMonitor;

    satisfy maxUnitsOnLimit by themasContext.themasSystem.unitPowerLimiter;

    satisfy maxReportedDeviationReq by themasContext.themasSystem.thermostatMonitor;

    satisfy initializationSequence by themasContext.themasSystem.temperatureController;
    satisfy initializationSequence by themasContext.themasSystem.unitPowerLimiter;

    satisfy validRangeResponse by themasContext.themasSystem.thermostatMonitor;

    satisfy overtemperatureDetection by themasContext.themasSystem.thermostatMonitor;
    satisfy overtemperatureDetection by themasContext.themasSystem.temperatureController;

    satisfy activateUnit by themasContext.themasSystem.temperatureController;

    satisfy deniedRequestEvent by themasContext.themasSystem.unitPowerLimiter;
    satisfy deniedRequestEvent by themasContext.themasSystem.alarmEventManager;
    satisfy deniedRequestEvent by themasContext.themasSystem.historyLog;

    satisfy alarmCondition by themasContext.themasSystem.alarmEventManager;

    satisfy changeSetting by themasContext.themasSystem.supervisorConsole;
    satisfy changeSetting by themasContext.themasSystem.temperatureController;

    satisfy supervisorReports by themasContext.themasSystem.supervisorConsole;
    satisfy supervisorReports by themasContext.themasSystem.reportGenerator;
    satisfy supervisorReports by themasContext.themasSystem.historyLog;

    // ---------- Verification cases ----------
    verification def VerifyPlatformPortability {
        doc /* Method: demonstration. Install and run the system on Windows NT and exercise the main functions. */
        subject sut : ThemasSystem;
        objective { verify windowsNtPortability; }
    }
    verification def VerifyUnitControlAndInit {
        doc /* Method: test. Simulate thermostats and units. Check that activation occurs at the pre-defined deviation, and that initialization turns all units off before re-evaluating the thermostats. */
        subject sut : ThemasSystem;
        objective {
            verify controlUnits;
            verify initializationSequence;
            verify activateUnit;
        }
    }
    verification def VerifyThermostatIdentity {
        doc /* Method: inspection. Inspect the configuration and data model to confirm unique thermostat identifiers. */
        subject sut : ThemasSystem;
        objective { verify uniqueThermostatId; }
    }
    verification def VerifyMaxUnitsOn {
        doc /* Method: test. Request more units than the maximum. Verify that excess requests are denied and that a denial event is generated and recorded. */
        subject sut : ThemasSystem;
        objective {
            verify maxUnitsOnLimit;
            verify deniedRequestEvent;
        }
    }
    verification def VerifyReportedDeviation {
        doc /* Method: analysis. Analyse the reported temperature against a reference to confirm the deviation is no more than 3 degrees Fahrenheit. */
        subject sut : ThemasSystem;
        objective { verify maxReportedDeviationReq; }
    }
    verification def VerifyRangeAndLimits {
        doc /* Method: test. Inject valid, invalid and overtemperature readings and setting changes. Verify that only valid readings are acted on and that alarms are raised for invalid or over-limit values. */
        subject sut : ThemasSystem;
        objective {
            verify validRangeResponse;
            verify overtemperatureDetection;
            verify alarmCondition;
        }
    }
    verification def VerifySettingChange {
        doc /* Method: demonstration. Supervisor changes the setting of any thermostat and the new setting takes effect. */
        subject sut : ThemasSystem;
        objective { verify changeSetting; }
    }
    verification def VerifyReports {
        doc /* Method: test. Generate the twelve-month history report and the statistical summary for a selected month from seeded history data. */
        subject sut : ThemasSystem;
        objective { verify supervisorReports; }
    }
}
```