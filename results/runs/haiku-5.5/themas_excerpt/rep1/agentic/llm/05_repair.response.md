```sysml
package ThemasSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def ValidatedReading;
    item def TemperatureSetpoint;
    item def ThermostatRecord;
    item def UnitCommand;
    item def CommandResponse;
    item def SystemEvent;
    item def AlarmCondition;
    item def SetpointChangeRequest;
    item def ReportRequest;
    item def OperationalHistory;
    item def StatisticalSummary;

    port def SensorFeedPort {
        out item reading : TemperatureReading;
    }
    port def ValidReadingPort {
        out item reading : TemperatureReading;
    }
    port def SetpointPort {
        out item setpoint : TemperatureSetpoint;
    }
    port def RegistryPort {
        out item record : ThermostatRecord;
    }
    port def ActuatorCommandPort {
        inout item command : UnitCommand;
        inout item response : CommandResponse;
    }
    port def EventPort {
        out item systemEvent : SystemEvent;
        out item alarm : AlarmCondition;
    }
    port def ReportPort {
        inout item request : ReportRequest;
        inout item history : OperationalHistory;
        inout item summary : StatisticalSummary;
    }
    port def SupervisorCommandPort {
        inout item setpointChange : SetpointChangeRequest;
        inout item reportRequest : ReportRequest;
    }

    // ---------------- Structure ----------------
    part def ThermostatRegistry {
        attribute thermostatId : String;
        port setpointIn : SetpointPort;
        port registryPort : RegistryPort;
    }

    part def TemperatureMonitor {
        attribute maxDeviation : Real = 3;
        attribute validRangeLimit : Real;
        attribute overtemperatureLimit : Real;
        port sensorIn : ~SensorFeedPort;
        port validatedOut : ValidReadingPort;
        port alarmOut : EventPort;
    }

    part def HvacController {
        attribute maxUnitsOn : Integer;
        attribute activationDelta : Real;
        port validatedIn : ~ValidReadingPort;
        port registryIn : ~RegistryPort;
        port unitLink : ActuatorCommandPort;
        port eventOut : EventPort;
    }

    part def HeatingCoolingUnit {
        port controlLink : ~ActuatorCommandPort;
    }

    part def EventLogger {
        attribute historyPeriod : Integer = 12;
        port eventIn : ~EventPort;
        port reportPort : ReportPort;
    }

    part def SupervisorConsole {
        attribute reportTypeCount : Integer = 2;
        port supervisorLink : SupervisorCommandPort;
        port setpointOut : SetpointPort;
        port reportLink : ReportPort;
    }

    part def ThermostatDevice {
        port reportOut : SensorFeedPort;
    }

    part def Supervisor {
        port interaction : SupervisorCommandPort;
    }

    part def ThemasSystem {
        attribute operatingSystem : String = "Microsoft Windows NT";
        part thermostatRegistry : ThermostatRegistry;
        part temperatureMonitor : TemperatureMonitor;
        part hvacController : HvacController;
        part heatingCoolingUnit : HeatingCoolingUnit [0..*];
        part eventLogger : EventLogger;
        part supervisorConsole : SupervisorConsole;

        connect temperatureMonitor.validatedOut to hvacController.validatedIn;
        connect thermostatRegistry.registryPort to hvacController.registryIn;
        connect hvacController.unitLink to heatingCoolingUnit.controlLink;
        connect temperatureMonitor.alarmOut to eventLogger.eventIn;
        connect hvacController.eventOut to eventLogger.eventIn;
        connect supervisorConsole.setpointOut to thermostatRegistry.setpointIn;
        connect supervisorConsole.reportLink to eventLogger.reportPort;
    }

    part themas : ThemasSystem;
    part thermostat : ThermostatDevice [0..*];
    part supervisor : Supervisor;

    // ---------------- Requirements ----------------
    requirement <'R-001'> windowsNtPortability {
        doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
    }

    requirement <'R-002'> unitControl {
        doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
    }

    requirement <'R-003'> uniqueThermostatIdentifier {
        doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
    }

    requirement <'R-004'> maxActiveUnits {
        doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
    }

    requirement <'R-005'> temperatureDeviationLimit {
        doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
        subject temperatureMonitor : TemperatureMonitor;
        attribute maxDeviationLimit : Real = 3;
        require constraint { temperatureMonitor.maxDeviation <= maxDeviationLimit }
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

    requirement <'R-009'> activationThreshold {
        doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
    }

    requirement <'R-010'> deniedRequestEvent {
        doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
    }

    requirement <'R-011'> invalidReadingAlarm {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }

    requirement <'R-012'> outOfLimitAlarm {
        doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
    }

    requirement <'R-013'> supervisorSetpointChange {
        doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
    }

    requirement <'R-014'> supervisorReportSelection {
        doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
        subject eventLogger : EventLogger;
        attribute reportPeriod : Integer = 12;
        require constraint { eventLogger.historyPeriod == reportPeriod }
    }

    // ---------------- Satisfaction ----------------
    satisfy windowsNtPortability by themas;
    satisfy unitControl by themas.hvacController;
    satisfy uniqueThermostatIdentifier by themas.thermostatRegistry;
    satisfy maxActiveUnits by themas.hvacController;
    satisfy temperatureDeviationLimit by themas.temperatureMonitor;
    satisfy initializationSequence by themas.hvacController;
    satisfy validRangeResponse by themas.temperatureMonitor;
    satisfy overtemperatureDetection by themas.temperatureMonitor;
    satisfy activationThreshold by themas.hvacController;
    satisfy deniedRequestEvent by themas.hvacController;
    satisfy deniedRequestEvent by themas.eventLogger;
    satisfy invalidReadingAlarm by themas.temperatureMonitor;
    satisfy outOfLimitAlarm by themas.temperatureMonitor;
    satisfy supervisorSetpointChange by themas.supervisorConsole;
    satisfy supervisorSetpointChange by themas.thermostatRegistry;
    satisfy supervisorReportSelection by themas.eventLogger;
    satisfy supervisorReportSelection by themas.supervisorConsole;

    // ---------------- Verification ----------------
    verification verifyWindowsNtDeployment {
        subject testSubject : ThemasSystem;
        objective {
            verify windowsNtPortability;
        }
    }

    verification verifyUnitControl {
        subject testSubject : HvacController;
        objective {
            verify unitControl;
        }
    }

    verification verifyUniqueThermostatIds {
        subject testSubject : ThermostatRegistry;
        objective {
            verify uniqueThermostatIdentifier;
        }
    }

    verification verifyMaxActiveUnits {
        subject testSubject : HvacController;
        objective {
            verify maxActiveUnits;
        }
    }

    verification verifyTemperatureDeviation {
        subject testSubject : TemperatureMonitor;
        objective {
            verify temperatureDeviationLimit;
        }
    }

    verification verifyInitializationSequence {
        subject testSubject : ThemasSystem;
        objective {
            verify initializationSequence;
        }
    }

    verification verifyValidRangeFilter {
        subject testSubject : TemperatureMonitor;
        objective {
            verify validRangeResponse;
        }
    }

    verification verifyOvertemperatureDetection {
        subject testSubject : TemperatureMonitor;
        objective {
            verify overtemperatureDetection;
        }
    }

    verification verifyActivationThreshold {
        subject testSubject : HvacController;
        objective {
            verify activationThreshold;
        }
    }

    verification verifyDeniedRequestEvent {
        subject testSubject : ThemasSystem;
        objective {
            verify deniedRequestEvent;
        }
    }

    verification verifyInvalidReadingAlarm {
        subject testSubject : TemperatureMonitor;
        objective {
            verify invalidReadingAlarm;
        }
    }

    verification verifyOutOfLimitAlarm {
        subject testSubject : TemperatureMonitor;
        objective {
            verify outOfLimitAlarm;
        }
    }

    verification verifySetpointChange {
        subject testSubject : SupervisorConsole;
        objective {
            verify supervisorSetpointChange;
        }
    }

    verification verifyReportSelection {
        subject testSubject : SupervisorConsole;
        objective {
            verify supervisorReportSelection;
        }
    }
}
```