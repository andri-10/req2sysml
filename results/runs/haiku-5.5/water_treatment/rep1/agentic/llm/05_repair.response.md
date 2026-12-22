```sysml
package ChlorineDosingControlSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def Measurement;
    item def FlowMeasurement :> Measurement;
    item def ChlorineMeasurement :> Measurement;
    item def AlarmEvent;
    item def DoseCommand;
    item def ModeCommand;
    item def RemoteSession;
    item def OperatorInput;
    item def ScadaMessage;

    // ---------------- Port definitions ----------------
    port def MeasurementPort {
        out item measurement : Measurement;
    }
    port def AlarmPort {
        out item alarm : AlarmEvent;
    }
    port def DoseCommandPort {
        out item doseCommand : DoseCommand;
    }
    port def ModeCommandPort {
        out item modeCommand : ModeCommand;
    }
    port def ScadaPort {
        inout item scadaMessage : ScadaMessage;
    }
    port def RemoteAccessPort {
        inout item session : RemoteSession;
    }
    port def OperatorPort {
        inout item input : OperatorInput;
    }

    // ---------------- Component part definitions ----------------
    part def FlowMeter {
        port flowOut : MeasurementPort;
    }

    part def ChlorineAnalyser {
        port residualOut : MeasurementPort;
        attribute measurementAccuracy : Real = 0.02; // mg/L
    }

    part def HypochloriteTankMonitor {
        port warningOut : AlarmPort;
        attribute levelWarningThreshold : Real = 15; // %
    }

    part def DosingController {
        port flowIn : ~MeasurementPort;
        port residualIn : ~MeasurementPort;
        port modeIn : ~ModeCommandPort;
        port doseCmdOut : DoseCommandPort;
        port remoteIn : ~RemoteAccessPort;
        attribute setpointResidualChlorine : Real = 0.3; // mg/L
        attribute zeroFlowThreshold : Real = 0;
    }

    part def DosingPump {
        port doseCmdIn : ~DoseCommandPort;
    }

    part def AlarmManager {
        port residualIn : ~MeasurementPort;
        port alarmOut : AlarmPort;
        attribute lowerAlarmLimit : Real = 0.1; // mg/L
        attribute upperAlarmLimit : Real = 0.6; // mg/L
        attribute alarmDelay : DurationValue = 5 [min];
    }

    part def LocalHmi {
        port modeOut : ModeCommandPort;
        port alarmIn : ~AlarmPort;
        port operatorPort : OperatorPort;
    }

    part def ScadaGateway {
        port dataIn : ~MeasurementPort;
        port alarmIn : ~AlarmPort;
        port utilityPort : ScadaPort;
    }

    part def RemoteAccessGateway {
        port remotePort : ~RemoteAccessPort;
        port controllerPort : RemoteAccessPort;
        attribute securityLevel : Integer = 2; // IEC 62443 SL
    }

    part def DataHistorian {
        port recordIn : ~MeasurementPort;
        attribute retentionPeriod : Real = 3; // years
    }

    // ---------------- External part definitions ----------------
    part def UtilitySystem {
        port scadaPort : ~ScadaPort;
    }

    part def PlantOperator {
        port operatorPort : ~OperatorPort;
    }

    part def RemoteEngineer {
        port remotePort : RemoteAccessPort;
    }

    // ---------------- System part definition ----------------
    part def ChlorineDosingControlSystem {
        part flowMeter : FlowMeter;
        part chlorineAnalyser : ChlorineAnalyser;
        part hypochloriteTankMonitor : HypochloriteTankMonitor;
        part dosingController : DosingController;
        part dosingPump : DosingPump;
        part alarmManager : AlarmManager;
        part localHmi : LocalHmi;
        part scadaGateway : ScadaGateway;
        part remoteAccessGateway : RemoteAccessGateway;
        part dataHistorian : DataHistorian;

        connect flowMeter.flowOut to dosingController.flowIn;
        connect chlorineAnalyser.residualOut to dosingController.residualIn;
        connect chlorineAnalyser.residualOut to alarmManager.residualIn;
        connect chlorineAnalyser.residualOut to dataHistorian.recordIn;
        connect flowMeter.flowOut to scadaGateway.dataIn;
        connect chlorineAnalyser.residualOut to scadaGateway.dataIn;
        connect dosingController.doseCmdOut to dosingPump.doseCmdIn;
        connect localHmi.modeOut to dosingController.modeIn;
        connect alarmManager.alarmOut to localHmi.alarmIn;
        connect alarmManager.alarmOut to scadaGateway.alarmIn;
        connect hypochloriteTankMonitor.warningOut to localHmi.alarmIn;
        connect hypochloriteTankMonitor.warningOut to scadaGateway.alarmIn;
        connect remoteAccessGateway.controllerPort to dosingController.remoteIn;
    }

    // ---------------- Top-level usages ----------------
    part chlorineDosingControlSystem : ChlorineDosingControlSystem;
    part utilityScada : UtilitySystem;
    part operator : PlantOperator;
    part remoteEngineer : RemoteEngineer;

    // External connections
    connect chlorineDosingControlSystem.scadaGateway.utilityPort to utilityScada.scadaPort;
    connect chlorineDosingControlSystem.localHmi.operatorPort to operator.operatorPort;
    connect remoteEngineer.remotePort to chlorineDosingControlSystem.remoteAccessGateway.remotePort;

    // ---------------- Requirements ----------------
    requirement <'WT-1'> proportionalDosing {
        doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
    }

    requirement <'WT-2'> residualSetpointControl {
        doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
        subject dosingController : DosingController;
        attribute setpoint : Real = 0.3; // mg/L
        require constraint { dosingController.setpointResidualChlorine == setpoint }
    }

    requirement <'WT-3'> residualAlarm {
        doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
        subject alarmManager : AlarmManager;
        attribute lowerLimit : Real = 0.1; // mg/L
        attribute upperLimit : Real = 0.6; // mg/L
        attribute delayLimit : DurationValue = 5 [min];
        require constraint {
            alarmManager.lowerAlarmLimit == lowerLimit and
            alarmManager.upperAlarmLimit == upperLimit and
            alarmManager.alarmDelay == delayLimit
        }
    }

    requirement <'WT-4'> tankLevelWarning {
        doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
        subject hypochloriteTankMonitor : HypochloriteTankMonitor;
        attribute levelThreshold : Real = 15; // %
        require constraint { hypochloriteTankMonitor.levelWarningThreshold == levelThreshold }
    }

    requirement <'WT-5'> scadaReporting {
        doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
    }

    requirement <'WT-6'> localModeSelection {
        doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
    }

    requirement <'WT-7'> zeroFlowStop {
        doc /* Dosing shall stop automatically when the water flow is zero. */
    }

    requirement <'WT-8'> analyserAccuracy {
        doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
        subject chlorineAnalyser : ChlorineAnalyser;
        attribute accuracyLimit : Real = 0.02; // mg/L
        require constraint { chlorineAnalyser.measurementAccuracy == accuracyLimit }
    }

    requirement <'WT-9'> remoteAccessSecurity {
        doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
        subject remoteAccessGateway : RemoteAccessGateway;
        attribute requiredSecurityLevel : Integer = 2;
        require constraint { remoteAccessGateway.securityLevel == requiredSecurityLevel }
    }

    requirement <'WT-10'> recordRetention {
        doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
        subject dataHistorian : DataHistorian;
        attribute minRetentionYears : Real = 3; // years
        require constraint { dataHistorian.retentionPeriod >= minRetentionYears }
    }

    // ---------------- Satisfaction ----------------
    satisfy proportionalDosing by chlorineDosingControlSystem.dosingPump;
    satisfy residualSetpointControl by chlorineDosingControlSystem.dosingController;
    satisfy residualAlarm by chlorineDosingControlSystem.alarmManager;
    satisfy tankLevelWarning by chlorineDosingControlSystem.hypochloriteTankMonitor;
    satisfy scadaReporting by chlorineDosingControlSystem.scadaGateway;
    satisfy localModeSelection by chlorineDosingControlSystem.localHmi;
    satisfy zeroFlowStop by chlorineDosingControlSystem.dosingController;
    satisfy analyserAccuracy by chlorineDosingControlSystem.chlorineAnalyser;
    satisfy remoteAccessSecurity by chlorineDosingControlSystem.remoteAccessGateway;
    satisfy recordRetention by chlorineDosingControlSystem.dataHistorian;

    // ---------------- Verification ----------------
    verification verifyProportionalDosing {
        doc /* Method: test. Step the simulated flow through a range and confirm the pump dose rate is proportional to flow. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify proportionalDosing;
        }
    }

    verification verifyResidualSetpointControl {
        doc /* Method: test. Closed-loop simulation confirms the outlet residual converges to 0.3 mg/L under disturbances. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify residualSetpointControl;
        }
    }

    verification verifyResidualAlarm {
        doc /* Method: test. Inject residuals below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes; confirm alarm only after more than 5 minutes. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify residualAlarm;
        }
    }

    verification verifyTankLevelWarning {
        doc /* Method: test. Lower simulated tank level through 15 % and confirm the warning is raised. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify tankLevelWarning;
        }
    }

    verification verifyScadaTransmission {
        doc /* Method: demonstration. Demonstrate values and alarms received at the utility SCADA test instance. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify scadaReporting;
        }
    }

    verification verifyLocalModeSwitch {
        doc /* Method: test. Switch between automatic and manual on the local HMI and confirm the controller mode changes. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify localModeSelection;
        }
    }

    verification verifyZeroFlowStop {
        doc /* Method: test. Set flow to zero during automatic dosing and confirm dosing stops. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify zeroFlowStop;
        }
    }

    verification verifyAnalyserAccuracy {
        doc /* Method: analysis. Calibrate against reference standards and confirm the error is within ±0.02 mg/L. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify analyserAccuracy;
        }
    }

    verification verifyRemoteAccessSecurity {
        doc /* Method: inspection. Assess remote access controls against IEC 62443 security level 2 requirements. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify remoteAccessSecurity;
        }
    }

    verification verifyRecordRetention {
        doc /* Method: inspection. Confirm the historian configuration retains chlorine records for at least 3 years. */
        subject testSubject : ChlorineDosingControlSystem;
        objective {
            verify recordRetention;
        }
    }
}
```