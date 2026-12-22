```sysml
package ChlorinationControlSystemModel {

    private import ScalarValues::*;

    // ---------- Items ----------
    item def WaterFlowValue;
    item def ChlorineValue;
    item def TankLevelValue;
    item def DoseCommand;
    item def ModeCommand;
    item def AlarmEvent;
    item def OperatorInput;
    item def ScadaTelemetry;
    item def RemoteSession;
    item def AccessSession;

    attribute def DurationValue :> Real;

    // ---------- Port definitions ----------
    port def FlowSignalPort { ref item flowValue : WaterFlowValue; }
    port def ChlorineSignalPort { ref item chlorineValue : ChlorineValue; }
    port def TankLevelSignalPort { ref item tankLevelValue : TankLevelValue; }
    port def DoseCommandPort { ref item doseCommand : DoseCommand; }
    port def ModeSelectPort { ref item modeCommand : ModeCommand; }
    port def AlarmPort { ref item alarmEvent : AlarmEvent; }
    port def ScadaLinkPort { ref item scadaTelemetry : ScadaTelemetry; }
    port def OperatorInterfacePort { ref item operatorInput : OperatorInput; }
    port def RemoteAccessPort { ref item remoteSession : RemoteSession; }
    port def ControllerAccessPort { ref item accessSession : AccessSession; }

    // ---------- System-internal part definitions ----------
    part def DosingController {
        attribute residualSetpoint : Real = 0.3;      // mg/L
        attribute zeroFlowThreshold : Real = 0;       // m3/h

        in port flowIn : FlowSignalPort;
        in port residualIn : ChlorineSignalPort;
        out port doseOut : DoseCommandPort;
        in port modeIn : ModeSelectPort;
        inout port accessIn : ControllerAccessPort;
    }

    part def ChlorineAnalyser {
        attribute measurementAccuracy : Real = 0.02;  // +/- mg/L

        out port residualOut : ChlorineSignalPort;
    }

    part def AlarmMonitor {
        attribute lowerAlarmLimit : Real = 0.1;       // mg/L
        attribute upperAlarmLimit : Real = 0.6;       // mg/L
        attribute alarmDelay : DurationValue = 5;     // min
        attribute tankLevelWarningLimit : Real = 15;  // %

        in port residualIn : ChlorineSignalPort;
        in port levelIn : TankLevelSignalPort;
        out port alarmOut : AlarmPort;
    }

    part def LocalHmi {
        out port modeOut : ModeSelectPort;
        in port alarmIn : AlarmPort;
        inout port operatorLink : OperatorInterfacePort;
    }

    part def ScadaGateway {
        in port valueIn : ChlorineSignalPort;
        in port alarmIn : AlarmPort;
        inout port scadaLink : ScadaLinkPort;
    }

    part def RemoteAccessGuard {
        attribute securityLevel : Integer = 2;        // IEC 62443 SL

        inout port remoteLink : RemoteAccessPort;
        inout port controllerLink : ControllerAccessPort;
    }

    part def ChlorineRecordStore {
        attribute retentionPeriod : Integer = 3;      // years

        in port recordIn : ChlorineSignalPort;
    }

    // ---------- External part definitions ----------
    part def WaterFlowMeter {
        out port flowOut : FlowSignalPort;
    }

    part def HypochloriteTankLevelSensor {
        out port levelOut : TankLevelSignalPort;
    }

    part def HypochloritePump {
        in port doseIn : DoseCommandPort;
    }

    part def UtilityScadaSystem {
        inout port scadaLink : ScadaLinkPort;
    }

    part def Operator {
        inout port operatorLink : OperatorInterfacePort;
    }

    part def RemoteEngineer {
        inout port remoteLink : RemoteAccessPort;
    }

    // ---------- System ----------
    part def ChlorinationControlSystem {

        // Internal parts (inside the system boundary)
        part dosingController : DosingController;
        part chlorineAnalyser : ChlorineAnalyser;
        part alarmMonitor : AlarmMonitor;
        part localHmi : LocalHmi;
        part scadaGateway : ScadaGateway;
        part remoteAccessGuard : RemoteAccessGuard;
        part chlorineRecordStore : ChlorineRecordStore;

        // External parts (outside the system boundary)
        ref part waterFlowMeter : WaterFlowMeter;
        ref part tankLevelSensor : HypochloriteTankLevelSensor;
        ref part hypochloritePump : HypochloritePump;
        ref part utilityScadaSystem : UtilityScadaSystem;
        ref part operator : Operator;
        ref part remoteEngineer : RemoteEngineer;

        // Connections
        connection flowToDosing connect waterFlowMeter.flowOut to dosingController.flowIn;
        connection residualToDosing connect chlorineAnalyser.residualOut to dosingController.residualIn;
        connection residualToAlarm connect chlorineAnalyser.residualOut to alarmMonitor.residualIn;
        connection residualToScada connect chlorineAnalyser.residualOut to scadaGateway.valueIn;
        connection residualToRecords connect chlorineAnalyser.residualOut to chlorineRecordStore.recordIn;
        connection levelToAlarm connect tankLevelSensor.levelOut to alarmMonitor.levelIn;
        connection doseToPump connect dosingController.doseOut to hypochloritePump.doseIn;
        connection alarmToScada connect alarmMonitor.alarmOut to scadaGateway.alarmIn;
        connection alarmToHmi connect alarmMonitor.alarmOut to localHmi.alarmIn;
        connection modeToDosing connect localHmi.modeOut to dosingController.modeIn;
        connection scadaLinkConn connect scadaGateway.scadaLink to utilityScadaSystem.scadaLink;
        connection remoteToGuard connect remoteEngineer.remoteLink to remoteAccessGuard.remoteLink;
        connection guardToController connect remoteAccessGuard.controllerLink to dosingController.accessIn;
        connection operatorToHmi connect operator.operatorLink to localHmi.operatorLink;
    }

    part chlorinationControlSystem : ChlorinationControlSystem;

    // ---------- Requirements ----------
    requirement <'WT-1'> WT1_ProportionalDosing {
        doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
    }

    requirement <'WT-2'> WT2_ResidualSetpointControl {
        doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
        subject sut : ChlorinationControlSystem;
        require constraint { sut.dosingController.residualSetpoint == 0.3 }
    }

    requirement <'WT-3'> WT3_ResidualAlarm {
        doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.alarmMonitor.lowerAlarmLimit == 0.1 and
            sut.alarmMonitor.upperAlarmLimit == 0.6 and
            sut.alarmMonitor.alarmDelay == 5
        }
    }

    requirement <'WT-4'> WT4_TankLevelWarning {
        doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
        subject sut : ChlorinationControlSystem;
        require constraint { sut.alarmMonitor.tankLevelWarningLimit == 15 }
    }

    requirement <'WT-5'> WT5_ScadaTransmission {
        doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
    }

    requirement <'WT-6'> WT6_ModeSwitching {
        doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
    }

    requirement <'WT-7'> WT7_ZeroFlowStop {
        doc /* Dosing shall stop automatically when the water flow is zero. */
        subject sut : ChlorinationControlSystem;
        require constraint { sut.dosingController.zeroFlowThreshold == 0 }
    }

    requirement <'WT-8'> WT8_AnalyserAccuracy {
        doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
        subject sut : ChlorinationControlSystem;
        require constraint { sut.chlorineAnalyser.measurementAccuracy == 0.02 }
    }

    requirement <'WT-9'> WT9_RemoteAccessSecurity {
        doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
        subject sut : ChlorinationControlSystem;
        require constraint { sut.remoteAccessGuard.securityLevel == 2 }
    }

    requirement <'WT-10'> WT10_RecordRetention {
        doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
        subject sut : ChlorinationControlSystem;
        require constraint { sut.chlorineRecordStore.retentionPeriod >= 3 }
    }

    // ---------- Satisfy (allocations) ----------
    satisfy WT1_ProportionalDosing by chlorinationControlSystem.dosingController;
    satisfy WT2_ResidualSetpointControl by chlorinationControlSystem.dosingController;
    satisfy WT3_ResidualAlarm by chlorinationControlSystem.alarmMonitor;
    satisfy WT4_TankLevelWarning by chlorinationControlSystem.alarmMonitor;
    satisfy WT5_ScadaTransmission by chlorinationControlSystem.scadaGateway;
    satisfy WT6_ModeSwitching by chlorinationControlSystem.localHmi;
    satisfy WT7_ZeroFlowStop by chlorinationControlSystem.dosingController;
    satisfy WT8_AnalyserAccuracy by chlorinationControlSystem.chlorineAnalyser;
    satisfy WT9_RemoteAccessSecurity by chlorinationControlSystem.remoteAccessGuard;
    satisfy WT10_RecordRetention by chlorinationControlSystem.chlorineRecordStore;

    // ---------- Verification cases ----------
    verification verifyProportionalDosing {
        doc /* Method: test. Step the simulated flow over its range and confirm the dose command tracks flow proportionally. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT1_ProportionalDosing; }
    }

    verification verifyResidualSetpointControl {
        doc /* Method: test. Run closed-loop tests with a simulated chlorine demand and confirm the outlet residual converges to 0.3 mg/L. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT2_ResidualSetpointControl; }
    }

    verification verifyResidualAlarm {
        doc /* Method: test. Inject residual values below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes and confirm alarm activation only beyond 5 minutes. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT3_ResidualAlarm; }
    }

    verification verifyTankLevelWarning {
        doc /* Method: test. Lower the simulated tank level through 15 % and confirm the operator warning is raised. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT4_TankLevelWarning; }
    }

    verification verifyScadaTransmission {
        doc /* Method: demonstration. Connect to a SCADA test client and observe received values and alarms during simulated events. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT5_ScadaTransmission; }
    }

    verification verifyModeSwitching {
        doc /* Method: demonstration. Operate the local HMI to switch between automatic and manual dosing and observe the resulting controller behaviour. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT6_ModeSwitching; }
    }

    verification verifyZeroFlowStop {
        doc /* Method: test. Set simulated flow to zero in automatic mode and confirm the dose command is stopped. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT7_ZeroFlowStop; }
    }

    verification verifyAnalyserAccuracy {
        doc /* Method: test. Compare analyser readings with certified reference standards across the range and confirm deviation within ±0.02 mg/L. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT8_AnalyserAccuracy; }
    }

    verification analyseRemoteAccessSecurity {
        doc /* Method: analysis. Assess the remote access design and its controls against IEC 62443 security level 2 requirements. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT9_RemoteAccessSecurity; }
    }

    verification inspectRecordRetention {
        doc /* Method: inspection. Inspect the record store configuration and confirm chlorine records are retained for at least 3 years. */
        subject sut : ChlorinationControlSystem;
        objective { verify WT10_RecordRetention; }
    }
}
```