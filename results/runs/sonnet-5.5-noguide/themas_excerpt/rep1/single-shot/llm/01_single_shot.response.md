```sysml
package THEMAS_Model {
    import ScalarValues::*;

    // ---------- Basic types ----------
    attribute def TemperatureF :> Real;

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

    attribute def DeniedRequestEvent {
        attribute unitId : String;
        attribute timestamp : String;
    }

    // ---------- Ports ----------
    port def TemperatureReadingPort {
        out attribute temperature : TemperatureF;
    }
    port def UnitCommandPort {
        out attribute turnOn : Boolean;
        in attribute granted : Boolean;
    }
    port def SettingPort {
        out attribute newSetting : TemperatureF;
    }
    port def ReportRequestPort {
        out attribute requestedType : ReportType;
        out attribute month : Integer;
    }
    port def AlarmPort {
        out attribute cause : AlarmCause;
    }

    // ---------- Part definitions ----------
    part def Thermostat {
        attribute id : String;
        attribute reportedTemp : TemperatureF;
        attribute setting : TemperatureF;
        port tempOut : TemperatureReadingPort;
        port settingIn : ~SettingPort;
    }

    part def HeatingCoolingUnit {
        attribute unitId : String;
        attribute kind : UnitKind;
        attribute isOn : Boolean;
        port cmdIn : ~UnitCommandPort;
    }

    part def InitializationFile {
        attribute unitDefinitions : String[0..*];
    }

    part def EventLog {
        attribute deniedEvents : DeniedRequestEvent[0..*];
    }

    part def SupervisorInterface {
        port settingCmd : SettingPort;
        port reportRequest : ReportRequestPort;
        port alarmIn : ~AlarmPort;
    }

    part def ThemasController {
        attribute operatingSystem : String = "Microsoft Windows NT";
        attribute maxDeviationF : TemperatureF = 3.0;
        attribute maxUnitsOn : Integer;
        attribute unitsOn : Integer;
        attribute validRangeMin : TemperatureF;
        attribute validRangeMax : TemperatureF;
        attribute overtemperatureLimit : TemperatureF;
        attribute activationDelta : TemperatureF;
        attribute historyMonths : Integer = 12;

        port tempIn : ~TemperatureReadingPort;
        port unitCmd : UnitCommandPort;
        port settingIn : ~SettingPort;
        port settingOut : SettingPort;
        port reportIn : ~ReportRequestPort;
        port alarmOut : AlarmPort;

        action initializeSystem;
        action validateTemperature;
        action monitorTemperature;
        action recordDeniedRequest;
        action generateAlarm;
        action changeThermostatSetting;
        action generateReport;
    }

    part def ThemasSystem {
        attribute floors : Integer;
        attribute quadrantsPerFloor : Integer = 4;

        part controller : ThemasController;
        part initFile : InitializationFile;
        part eventLog : EventLog;
        part supervisorInterface : SupervisorInterface;
        part thermostats : Thermostat[1..*];
        part units : HeatingCoolingUnit[1..*];

        connection tempConn connect thermostats.tempOut to controller.tempIn;
        connection cmdConn connect controller.unitCmd to units.cmdIn;
        connection supSettingConn connect supervisorInterface.settingCmd to controller.settingIn;
        connection thermSettingConn connect controller.settingOut to thermostats.settingIn;
        connection reportConn connect supervisorInterface.reportRequest to controller.reportIn;
        connection alarmConn connect controller.alarmOut to supervisorInterface.alarmIn;
    }

    // ---------- Constraint definitions ----------
    constraint def MaxDeviationConstraint {
        in deviation : TemperatureF;
        in maxDeviation : TemperatureF;
        deviation <= maxDeviation
    }
    constraint def MaxUnitsOnConstraint {
        in unitsOn : Integer;
        in maxUnitsOn : Integer;
        unitsOn <= maxUnitsOn
    }
    constraint def ValidRangeConstraint {
        in temp : TemperatureF;
        in minValid : TemperatureF;
        in maxValid : TemperatureF;
        temp >= minValid and temp <= maxValid
    }

    // ---------- Requirements ----------
    package Requirements {

        requirement <'R-001'> operatingSystemReq {
            doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
            subject sys : ThemasSystem;
            require constraint { sys.controller.operatingSystem == "Microsoft Windows NT" }
        }

        requirement <'R-002'> controlUnitsReq {
            doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. The definitions of the individual heating and cooling systems reside in an initialization file. */
            subject sys : ThemasSystem;
        }

        requirement <'R-003'> thermostatUniqueIdReq {
            doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
            subject sys : ThemasSystem;
        }

        requirement <'R-004'> maxUnitsOnReq {
            doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
            subject sys : ThemasSystem;
            require constraint { sys.controller.unitsOn <= sys.controller.maxUnitsOn }
        }

        requirement <'R-005'> maxDeviationReq {
            doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
            subject sys : ThemasSystem;
            require constraint { sys.controller.maxDeviationF <= 3.0 }
        }

        requirement <'R-006'> initializeSystemReq {
            doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
            subject sys : ThemasSystem;
        }

        requirement <'R-007'> validateTemperatureReq {
            doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
            subject sys : ThemasSystem;
        }

        requirement <'R-008'> monitorOvertemperatureReq {
            doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
            subject sys : ThemasSystem;
        }

        requirement <'R-009'> activateUnitReq {
            doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
            subject sys : ThemasSystem;
        }

        requirement <'R-010'> recordDeniedRequestReq {
            doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports. */
            subject sys : ThemasSystem;
        }

        requirement <'R-011'> generateAlarmReq {
            doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
            subject sys : ThemasSystem;
        }

        requirement <'R-012'> changeSettingReq {
            doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
            subject sys : ThemasSystem;
        }

        requirement <'R-013'> generateReportsReq {
            doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
            subject sys : ThemasSystem;
        }
    }

    // ---------- System usage ----------
    part themas : ThemasSystem;

    // ---------- Satisfaction ----------
    satisfy Requirements::operatingSystemReq by themas;
    satisfy Requirements::controlUnitsReq by themas;
    satisfy Requirements::thermostatUniqueIdReq by themas;
    satisfy Requirements::maxUnitsOnReq by themas;
    satisfy Requirements::maxDeviationReq by themas;
    satisfy Requirements::initializeSystemReq by themas;
    satisfy Requirements::validateTemperatureReq by themas;
    satisfy Requirements::monitorOvertemperatureReq by themas;
    satisfy Requirements::activateUnitReq by themas;
    satisfy Requirements::recordDeniedRequestReq by themas;
    satisfy Requirements::generateAlarmReq by themas;
    satisfy Requirements::changeSettingReq by themas;
    satisfy Requirements::generateReportsReq by themas;

    // ---------- Verification cases ----------
    package Verification {
        import Requirements::*;

        verification def VerifyOperatingSystem {
            subject sys : ThemasSystem;
            objective { verify Requirements::operatingSystemReq; }
        }
        verification def VerifyControlUnits {
            subject sys : ThemasSystem;
            objective { verify Requirements::controlUnitsReq; }
        }
        verification def VerifyThermostatUniqueId {
            subject sys : ThemasSystem;
            objective { verify Requirements::thermostatUniqueIdReq; }
        }
        verification def VerifyMaxUnitsOn {
            subject sys : ThemasSystem;
            objective { verify Requirements::maxUnitsOnReq; }
        }
        verification def VerifyMaxDeviation {
            subject sys : ThemasSystem;
            objective { verify Requirements::maxDeviationReq; }
        }
        verification def VerifyInitializeSystem {
            subject sys : ThemasSystem;
            objective { verify Requirements::initializeSystemReq; }
        }
        verification def VerifyValidateTemperature {
            subject sys : ThemasSystem;
            objective { verify Requirements::validateTemperatureReq; }
        }
        verification def VerifyMonitorOvertemperature {
            subject sys : ThemasSystem;
            objective { verify Requirements::monitorOvertemperatureReq; }
        }
        verification def VerifyActivateUnit {
            subject sys : ThemasSystem;
            objective { verify Requirements::activateUnitReq; }
        }
        verification def VerifyRecordDeniedRequest {
            subject sys : ThemasSystem;
            objective { verify Requirements::recordDeniedRequestReq; }
        }
        verification def VerifyGenerateAlarm {
            subject sys : ThemasSystem;
            objective { verify Requirements::generateAlarmReq; }
        }
        verification def VerifyChangeSetting {
            subject sys : ThemasSystem;
            objective { verify Requirements::changeSettingReq; }
        }
        verification def VerifyGenerateReports {
            subject sys : ThemasSystem;
            objective { verify Requirements::generateReportsReq; }
        }

        verification verifyOperatingSystem : VerifyOperatingSystem;
        verification verifyControlUnits : VerifyControlUnits;
        verification verifyThermostatUniqueId : VerifyThermostatUniqueId;
        verification verifyMaxUnitsOn : VerifyMaxUnitsOn;
        verification verifyMaxDeviation : VerifyMaxDeviation;
        verification verifyInitializeSystem : VerifyInitializeSystem;
        verification verifyValidateTemperature : VerifyValidateTemperature;
        verification verifyMonitorOvertemperature : VerifyMonitorOvertemperature;
        verification verifyActivateUnit : VerifyActivateUnit;
        verification verifyRecordDeniedRequest : VerifyRecordDeniedRequest;
        verification verifyGenerateAlarm : VerifyGenerateAlarm;
        verification verifyChangeSetting : VerifyChangeSetting;
        verification verifyGenerateReports : VerifyGenerateReports;
    }
}
```