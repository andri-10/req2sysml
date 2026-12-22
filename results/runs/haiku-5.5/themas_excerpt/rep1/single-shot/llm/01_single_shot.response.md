```sysml
package THEMASModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TemperatureReading;
    item def TemperatureSetting;
    item def ThermostatEvent;
    item def ReportRequest;

    // ---------------- Ports ----------------
    port def ThermostatPort {
        out item reading : TemperatureReading;
    }
    port def UnitCommandPort {
        out item command : ThermostatEvent;
    }
    port def EventPort {
        out item event : ThermostatEvent;
    }
    port def SupervisorPort {
        out item settingChange : TemperatureSetting;
    }
    port def ReportRequestPort {
        out item request : ReportRequest;
    }

    // ---------------- Structure ----------------
    part def Thermostat {
        attribute thermostatId : String;
        attribute reportedTemperature : Real;
        attribute temperatureSetting : Real;
        attribute temperatureDeviation : Real;
        port readingOut : ThermostatPort;
    }

    part def TemperatureController {
        attribute respondedTemperature : Real;
        attribute minValidTemperature : Real;
        attribute maxValidTemperature : Real;
        attribute overtemperatureLimit : Real;
        attribute preDefinedAmount : Real;
        attribute activeUnitCount : Integer;
        attribute maxActiveUnits : Integer;
        port readingIn : ~ThermostatPort;
        port heatingCommandOut : UnitCommandPort;
        port coolingCommandOut : UnitCommandPort;
        port eventOut : EventPort;
        port alarmOut : EventPort;
        port settingIn : ~SupervisorPort;
    }

    part def HeatingUnit {
        attribute isOn : Boolean;
        port commandIn : ~UnitCommandPort;
    }

    part def CoolingUnit {
        attribute isOn : Boolean;
        port commandIn : ~UnitCommandPort;
    }

    part def EventRecorder {
        port eventIn : ~EventPort;
    }

    part def AlarmMonitor {
        attribute alarmActive : Boolean;
        port alarmIn : ~EventPort;
    }

    part def Supervisor {
        port settingOut : SupervisorPort;
        port reportOut : ReportRequestPort;
    }

    part def ReportGenerator {
        port requestIn : ~ReportRequestPort;
    }

    part def ThemasSystem {
        attribute targetOperatingSystem : String = "Microsoft Windows NT";

        part controller : TemperatureController;
        part thermostat : Thermostat;
        part heatingUnit : HeatingUnit;
        part coolingUnit : CoolingUnit;
        part eventRecorder : EventRecorder;
        part alarmMonitor : AlarmMonitor;
        part supervisor : Supervisor;
        part reportGenerator : ReportGenerator;

        connect thermostat.readingOut to controller.readingIn;
        connect controller.heatingCommandOut to heatingUnit.commandIn;
        connect controller.coolingCommandOut to coolingUnit.commandIn;
        connect controller.eventOut to eventRecorder.eventIn;
        connect controller.alarmOut to alarmMonitor.alarmIn;
        connect supervisor.settingOut to controller.settingIn;
        connect supervisor.reportOut to reportGenerator.requestIn;
    }

    part themas : ThemasSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> operatingSystemAssumption {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
    }

    requirement <'R-002'> controlUnits {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
    }

    requirement <'R-003'> thermostatIdentifier {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
    }

    requirement <'R-004'> maxActiveUnits {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
        subject controller : TemperatureController;
        require constraint { controller.activeUnitCount <= controller.maxActiveUnits }
    }

    requirement <'R-005'> maxTemperatureDeviation {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
        subject thermostat : Thermostat;
        attribute maxDeviation : Real = 3.0;
        require constraint { thermostat.temperatureDeviation <= maxDeviation }
    }

    requirement <'R-006'> initializeSystem {
        doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
    }

    requirement <'R-007'> validTemperatureRange {
        doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
        subject controller : TemperatureController;
        require constraint {
            controller.respondedTemperature >= controller.minValidTemperature and
            controller.respondedTemperature <= controller.maxValidTemperature
        }
    }

    requirement <'R-008'> determineLimitExceedance {
        doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
    }

    requirement <'R-009'> activateUnitOnExceed {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
    }

    requirement <'R-010'> unitRequestDeniedEvent {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
    }

    requirement <'R-011'> alarmCondition {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }

    requirement <'R-012'> changeThermostatSetting {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
    }

    requirement <'R-013'> selectReportType {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
    }

    // ---------------- Satisfaction ----------------
    satisfy operatingSystemAssumption by themas;

    satisfy controlUnits by themas.controller;
    satisfy controlUnits by themas.heatingUnit;
    satisfy controlUnits by themas.coolingUnit;

    satisfy thermostatIdentifier by themas.thermostat;

    satisfy maxActiveUnits by themas.controller;

    satisfy maxTemperatureDeviation by themas.thermostat;

    satisfy initializeSystem by themas.controller;
    satisfy initializeSystem by themas.heatingUnit;
    satisfy initializeSystem by themas.coolingUnit;

    satisfy validTemperatureRange by themas.controller;

    satisfy determineLimitExceedance by themas.controller;

    satisfy activateUnitOnExceed by themas.controller;
    satisfy activateUnitOnExceed by themas.heatingUnit;
    satisfy activateUnitOnExceed by themas.coolingUnit;

    satisfy unitRequestDeniedEvent by themas.controller;
    satisfy unitRequestDeniedEvent by themas.eventRecorder;

    satisfy alarmCondition by themas.controller;
    satisfy alarmCondition by themas.alarmMonitor;

    satisfy changeThermostatSetting by themas.supervisor;
    satisfy changeThermostatSetting by themas.controller;

    satisfy selectReportType by themas.reportGenerator;

    // ---------------- Verification ----------------
    verification verifyOperatingSystemAssumption {
        subject testSubject : ThemasSystem;
        objective {
            verify operatingSystemAssumption;
        }
    }

    verification verifyControlUnits {
        subject testSubject : ThemasSystem;
        objective {
            verify controlUnits;
        }
    }

    verification verifyThermostatIdentifier {
        subject testSubject : ThemasSystem;
        objective {
            verify thermostatIdentifier;
        }
    }

    verification verifyMaxActiveUnits {
        subject testSubject : ThemasSystem;
        objective {
            verify maxActiveUnits;
        }
    }

    verification verifyMaxTemperatureDeviation {
        subject testSubject : ThemasSystem;
        objective {
            verify maxTemperatureDeviation;
        }
    }

    verification verifyInitializeSystem {
        subject testSubject : ThemasSystem;
        objective {
            verify initializeSystem;
        }
    }

    verification verifyValidTemperatureRange {
        subject testSubject : ThemasSystem;
        objective {
            verify validTemperatureRange;
        }
    }

    verification verifyDetermineLimitExceedance {
        subject testSubject : ThemasSystem;
        objective {
            verify determineLimitExceedance;
        }
    }

    verification verifyActivateUnitOnExceed {
        subject testSubject : ThemasSystem;
        objective {
            verify activateUnitOnExceed;
        }
    }

    verification verifyUnitRequestDeniedEvent {
        subject testSubject : ThemasSystem;
        objective {
            verify unitRequestDeniedEvent;
        }
    }

    verification verifyAlarmCondition {
        subject testSubject : ThemasSystem;
        objective {
            verify alarmCondition;
        }
    }

    verification verifyChangeThermostatSetting {
        subject testSubject : ThemasSystem;
        objective {
            verify changeThermostatSetting;
        }
    }

    verification verifySelectReportType {
        subject testSubject : ThemasSystem;
        objective {
            verify selectReportType;
        }
    }
}
```