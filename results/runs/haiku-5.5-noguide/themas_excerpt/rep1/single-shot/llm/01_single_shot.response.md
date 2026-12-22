```sysml
package THEMAS {

    doc /*
     * THEMAS - The Energy Management System (SRS excerpt, D_THEMAS_SRS_001).
     * Only statements using "shall" are modelled as binding requirements.
     * The source has no requirement IDs, so R-001 .. R-014 are assigned in document order.
     */

    private import ScalarValues::*;

    // ------------------------------------------------------------------
    // Enumerations
    // ------------------------------------------------------------------

    enum def UnitKind {
        enum heating;
        enum cooling;
    }

    enum def ReportType {
        enum operationalHistory;
        enum statisticalSummary;
    }

    enum def AlarmCause {
        enum invalidTemperature;
        enum limitExceeded;
    }

    // ------------------------------------------------------------------
    // Items (information exchanged over ports)
    // ------------------------------------------------------------------

    item def TemperatureReading {
        attribute thermostatId : String;
        attribute temperature : Real;
        attribute isValid : Boolean;
    }

    item def UnitCommand {
        attribute unitId : String;
        attribute turnOn : Boolean;
    }

    item def SettingChange {
        attribute thermostatId : String;
        attribute newSetting : Real;
    }

    item def ReportRequest {
        attribute reportType : ReportType;
        attribute selectedMonth : String;
    }

    item def UtilizationEvent {
        attribute unitId : String;
        attribute unitKind : UnitKind;
        attribute timestamp : String;
    }

    item def AlarmEvent {
        attribute cause : AlarmCause;
        attribute thermostatId : String;
    }

    // ------------------------------------------------------------------
    // Port definitions
    // ------------------------------------------------------------------

    port def ThermostatOutPort {
        out item reading : TemperatureReading;
    }

    port def ThermostatInPort {
        in item reading : TemperatureReading;
    }

    port def UnitCommandInPort {
        in item command : UnitCommand;
    }

    port def UnitCommandOutPort {
        out item command : UnitCommand;
    }

    port def SupervisorOutPort {
        out item settingChange : SettingChange;
        out item reportRequest : ReportRequest;
    }

    port def SupervisorInPort {
        in item settingChange : SettingChange;
        in item reportRequest : ReportRequest;
    }

    port def UtilizationEventOutPort {
        out item event : UtilizationEvent;
    }

    port def UtilizationEventInPort {
        in item event : UtilizationEvent;
    }

    port def AlarmOutPort {
        out item event : AlarmEvent;
    }

    port def AlarmInPort {
        in item event : AlarmEvent;
    }

    // ------------------------------------------------------------------
    // Behaviour
    // ------------------------------------------------------------------

    action def InitializeSystem {
        action turnOffAllUnits;
        action checkThermostatSettings;
        first turnOffAllUnits then checkThermostatSettings;
    }

    action def MonitorTemperature {
        action validateReading;
        action compareWithSetting;
        action activateUnit;
        first validateReading then compareWithSetting;
        first compareWithSetting then activateUnit;
    }

    // ------------------------------------------------------------------
    // Part definitions
    // ------------------------------------------------------------------

    part def InitializationFile {
        attribute fileName : String;
    }

    part def Thermostat {
        attribute thermostatId : String;
        attribute reportedTemperature : Real;
        attribute temperatureSetting : Real;
        port readingOut : ThermostatOutPort;
    }

    part def HeatingCoolingUnit {
        attribute unitId : String;
        attribute unitKind : UnitKind;
        attribute isOn : Boolean = false;
        port commandIn : UnitCommandInPort;
    }

    part def Supervisor {
        port supervisorOut : SupervisorOutPort;
    }

    part def UtilizationRecorder {
        attribute recordedEventCount : Integer;
        port eventIn : UtilizationEventInPort;
    }

    part def AlarmManager {
        attribute alarmActive : Boolean = false;
        port alarmIn : AlarmInPort;
    }

    part def THEMASController {
        attribute maxConcurrentUnits : Integer;
        attribute maxDeviationF : Real;
        attribute validMinTemp : Real;
        attribute validMaxTemp : Real;
        attribute overtemperatureMargin : Real;

        port readingIn1 : ThermostatInPort;
        port readingIn2 : ThermostatInPort;
        port commandOut1 : UnitCommandOutPort;
        port commandOut2 : UnitCommandOutPort;
        port supervisorIn : SupervisorInPort;
        port utilizationEventOut : UtilizationEventOutPort;
        port alarmOut : AlarmOutPort;

        perform action initialize : InitializeSystem;
        perform action monitor : MonitorTemperature;
    }

    part def THEMASSystem {
        attribute operatingSystem : String = "Microsoft Windows NT";

        part initFile : InitializationFile;
        part controller : THEMASController;
        part thermostat1 : Thermostat;
        part thermostat2 : Thermostat;
        part unit1 : HeatingCoolingUnit {
            :>> unitKind = UnitKind::heating;
        }
        part unit2 : HeatingCoolingUnit {
            :>> unitKind = UnitKind::cooling;
        }
        part supervisor : Supervisor;
        part recorder : UtilizationRecorder;
        part alarmManager : AlarmManager;

        connect thermostat1.readingOut to controller.readingIn1;
        connect thermostat2.readingOut to controller.readingIn2;
        connect controller.commandOut1 to unit1.commandIn;
        connect controller.commandOut2 to unit2.commandIn;
        connect supervisor.supervisorOut to controller.supervisorIn;
        connect controller.utilizationEventOut to recorder.eventIn;
        connect controller.alarmOut to alarmManager.alarmIn;
    }

    part theMAS : THEMASSystem;

    // ------------------------------------------------------------------
    // Requirements (one usage per binding "shall" statement)
    // ------------------------------------------------------------------

    requirement <'R-001'> runsOnWindowsNT {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
        subject sut : THEMASSystem;
        require constraint { sut.operatingSystem == "Microsoft Windows NT" }
    }

    requirement <'R-002'> controlsHeatingCoolingUnits {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
        subject sut : THEMASSystem;
    }

    requirement <'R-003'> uniqueThermostatIdentifier {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
        subject thermostat : Thermostat;
    }

    requirement <'R-004'> maxConcurrentUnitsLimit {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
        subject sut : THEMASSystem;
        attribute activeUnitCount : Integer;
        require constraint { activeUnitCount <= sut.controller.maxConcurrentUnits }
    }

    requirement <'R-005'> temperatureDeviationLimit {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
        subject sut : THEMASSystem;
        attribute measuredDeviationF : Real;
        attribute maxDeviationLimitF : Real = 3.0;
        require constraint { measuredDeviationF <= maxDeviationLimitF }
    }

    requirement <'R-006'> initializeTurnOffAllUnits {
        doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. */
        subject sut : THEMASSystem;
    }

    requirement <'R-007'> initializeCheckThermostatSettings {
        doc /* Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
        subject sut : THEMASSystem;
    }

    requirement <'R-008'> validTemperatureRangeOnly {
        doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
        subject sut : THEMASSystem;
        attribute readingTemperature : Real;
        require constraint {
            readingTemperature >= sut.controller.validMinTemp and
            readingTemperature <= sut.controller.validMaxTemp
        }
    }

    requirement <'R-009'> monitorOvertemperatureLimits {
        doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
        subject sut : THEMASSystem;
    }

    requirement <'R-010'> activateUnitOnPredefinedMargin {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
        subject sut : THEMASSystem;
        attribute currentTemperature : Real;
        attribute currentSetting : Real;
        require constraint {
            currentTemperature - currentSetting > sut.controller.overtemperatureMargin
        }
    }

    requirement <'R-011'> recordDenialEvent {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports. */
        subject sut : THEMASSystem;
        attribute requestDenied : Boolean;
    }

    requirement <'R-012'> alarmOnEventCondition {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
        subject sut : THEMASSystem;
    }

    requirement <'R-013'> changeThermostatSettingMechanism {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
        subject sut : THEMASSystem;
    }

    requirement <'R-014'> reportSelection {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
        subject sut : THEMASSystem;
    }

    // ------------------------------------------------------------------
    // Satisfaction relationships
    // ------------------------------------------------------------------

    satisfy requirement runsOnWindowsNT by theMAS;
    satisfy requirement controlsHeatingCoolingUnits by theMAS.controller;
    satisfy requirement uniqueThermostatIdentifier by theMAS.thermostat1;
    satisfy requirement uniqueThermostatIdentifier by theMAS.thermostat2;
    satisfy requirement maxConcurrentUnitsLimit by theMAS.controller;
    satisfy requirement temperatureDeviationLimit by theMAS.controller;
    satisfy requirement initializeTurnOffAllUnits by theMAS.controller;
    satisfy requirement initializeCheckThermostatSettings by theMAS.controller;
    satisfy requirement validTemperatureRangeOnly by theMAS.controller;
    satisfy requirement monitorOvertemperatureLimits by theMAS.controller;
    satisfy requirement activateUnitOnPredefinedMargin by theMAS.controller;
    satisfy requirement recordDenialEvent by theMAS.recorder;
    satisfy requirement alarmOnEventCondition by theMAS.alarmManager;
    satisfy requirement changeThermostatSettingMechanism by theMAS.supervisor;
    satisfy requirement reportSelection by theMAS.supervisor;

    // ------------------------------------------------------------------
    // Verification cases (one per requirement)
    // ------------------------------------------------------------------

    verification verifyRunsOnWindowsNT {
        doc /* Method: Inspection of the design baseline and platform configuration. */
        objective { verify requirement runsOnWindowsNT; }
    }

    verification verifyControlsHeatingCoolingUnits {
        doc /* Method: Test. Confirm the controller commands every unit defined in the initialization file. */
        objective { verify requirement controlsHeatingCoolingUnits; }
    }

    verification verifyUniqueThermostatIdentifier {
        doc /* Method: Inspection of the initialization file and test of identifier uniqueness. */
        objective { verify requirement uniqueThermostatIdentifier; }
    }

    verification verifyMaxConcurrentUnitsLimit {
        doc /* Method: Test. Attempt to exceed the configured maximum; verify the limit holds. */
        objective { verify requirement maxConcurrentUnitsLimit; }
    }

    verification verifyTemperatureDeviationLimit {
        doc /* Method: Test. Inject reported temperatures at 3 F and above the reference; verify the limit is enforced. */
        objective { verify requirement temperatureDeviationLimit; }
    }

    verification verifyInitializeTurnOffAllUnits {
        doc /* Method: Test. Initialize the system and verify all units are off before any other action. */
        objective { verify requirement initializeTurnOffAllUnits; }
    }

    verification verifyInitializeCheckThermostatSettings {
        doc /* Method: Test. Initialize with thermostat settings requiring activation; verify the correct units turn on. */
        objective { verify requirement initializeCheckThermostatSettings; }
    }

    verification verifyValidTemperatureRangeOnly {
        doc /* Method: Test. Report out-of-range temperatures and verify no response is produced. */
        objective { verify requirement validTemperatureRangeOnly; }
    }

    verification verifyMonitorOvertemperatureLimits {
        doc /* Method: Test. Change a setting and a reading past the overtemperature limits; verify detection. */
        objective { verify requirement monitorOvertemperatureLimits; }
    }

    verification verifyActivateUnitOnPredefinedMargin {
        doc /* Method: Test. Vary temperature relative to setting around the pre-defined margin; verify unit activation. */
        objective { verify requirement activateUnitOnPredefinedMargin; }
    }

    verification verifyRecordDenialEvent {
        doc /* Method: Test. Deny a unit request; verify an event is generated and stored. */
        objective { verify requirement recordDenialEvent; }
    }

    verification verifyAlarmOnEventCondition {
        doc /* Method: Test. Inject an invalid reading and a limit violation; verify an alarm is raised for each. */
        objective { verify requirement alarmOnEventCondition; }
    }

    verification verifyChangeThermostatSettingMechanism {
        doc /* Method: Demonstration. Supervisor changes the setting of each thermostat. */
        objective { verify requirement changeThermostatSettingMechanism; }
    }

    verification verifyReportSelection {
        doc /* Method: Demonstration. Supervisor selects operational history (12 months) and monthly statistical summary. */
        objective { verify requirement reportSelection; }
    }
}
```