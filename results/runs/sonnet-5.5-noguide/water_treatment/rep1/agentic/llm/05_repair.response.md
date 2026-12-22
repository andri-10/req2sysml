```sysml
package ChlorineDosingModel {
    private import ScalarValues::*;

    // ---------- Items ----------
    item def FlowValue;
    item def ChlorineValue;
    item def TankLevelValue;
    item def DoseRateCommand;
    item def ModeSelection;
    item def ManualDoseRate;
    item def DosingStatus;
    item def AlarmEvent;
    item def ScadaTelemetry;
    item def RemoteSession;

    // ---------- Port definitions ----------
    port def FlowSignalPort { out item flowValue : FlowValue; }
    port def ChlorineSignalPort { out item chlorineValue : ChlorineValue; }
    port def LevelSignalPort { out item tankLevelValue : TankLevelValue; }
    port def PumpCommandPort { out item doseRateCommand : DoseRateCommand; }
    port def OperatorInterfacePort {
        out item modeSelection : ModeSelection;
        out item manualDoseRate : ManualDoseRate;
    }
    port def ProcessDataPort {
        out item flowValue : FlowValue;
        out item chlorineValue : ChlorineValue;
        out item dosingStatus : DosingStatus;
    }
    port def AlarmPort { out item alarmEvent : AlarmEvent; }
    port def ScadaLinkPort { out item scadaTelemetry : ScadaTelemetry; }
    port def RemoteAccessPort { inout item remoteSession : RemoteSession; }

    // ---------- Interface definitions ----------
    interface def FlowSignalInterface { end src : FlowSignalPort; end dst : ~FlowSignalPort; }
    interface def ChlorineSignalInterface { end src : ChlorineSignalPort; end dst : ~ChlorineSignalPort; }
    interface def LevelSignalInterface { end src : LevelSignalPort; end dst : ~LevelSignalPort; }
    interface def PumpCommandInterface { end src : PumpCommandPort; end dst : ~PumpCommandPort; }
    interface def OperatorInterface { end src : OperatorInterfacePort; end dst : ~OperatorInterfacePort; }
    interface def ProcessDataInterface { end src : ProcessDataPort; end dst : ~ProcessDataPort; }
    interface def AlarmInterface { end src : AlarmPort; end dst : ~AlarmPort; }
    interface def ScadaLinkInterface { end src : ScadaLinkPort; end dst : ~ScadaLinkPort; }
    interface def RemoteAccessInterface { end src : RemoteAccessPort; end dst : ~RemoteAccessPort; }

    // ---------- Part definitions ----------
    part def FlowMeter {
        doc /* Measures the water flow in the treatment line and provides it to the controller. */
        port flowSignalOut : FlowSignalPort;
    }

    part def ChlorineAnalyser {
        doc /* Measures residual free chlorine at the outlet. */
        port chlorineSignalOut : ChlorineSignalPort;
        attribute measurementAccuracy : Real = 0.02;  // mg/L (WT-8)
    }

    part def TankLevelSensor {
        doc /* Measures the fill level of the hypochlorite tank. */
        port levelSignalOut : LevelSignalPort;
    }

    part def DosingPump {
        doc /* Metering pump that injects hypochlorite at the commanded rate. */
        port pumpCommandIn : ~PumpCommandPort;
    }

    part def DosingController {
        doc /* PLC implementing flow-proportional dosing, residual trim, zero-flow stop and auto/manual handling. */
        port flowIn : ~FlowSignalPort;
        port chlorineIn : ~ChlorineSignalPort;
        port pumpCommandOut : PumpCommandPort;
        port modeIn : ~OperatorInterfacePort;
        port processDataOut : ProcessDataPort;
        attribute chlorineSetpoint : Real = 0.3;   // mg/L (WT-2)
        attribute zeroFlowThreshold : Real = 0;    // WT-7
    }

    part def AlarmManager {
        doc /* Evaluates residual chlorine and tank level against limits and issues alarms and warnings. */
        port chlorineIn : ~ChlorineSignalPort;
        port levelIn : ~LevelSignalPort;
        port alarmOut : AlarmPort;
        attribute lowChlorineLimit : Real = 0.1;   // mg/L (WT-3)
        attribute highChlorineLimit : Real = 0.6;  // mg/L (WT-3)
        attribute alarmDelay : Real = 5;           // minutes (WT-3)
        attribute lowTankLevelLimit : Real = 15;   // percent (WT-4)
    }

    part def LocalHmi {
        doc /* Local operator panel for auto/manual selection and presentation of alarms and warnings. */
        port operatorCommandOut : OperatorInterfacePort;
        port alarmIn : ~AlarmPort;
    }

    part def DataHistorian {
        doc /* Stores time-stamped chlorine values for regulatory retention. */
        port processDataIn : ~ProcessDataPort;
        attribute retentionPeriod : Real = 3;      // years (WT-10)
    }

    part def ScadaGateway {
        doc /* Forwards measured values and alarms to the utility SCADA. */
        port processDataIn : ~ProcessDataPort;
        port alarmIn : ~AlarmPort;
        port scadaLinkOut : ScadaLinkPort;
    }

    part def RemoteAccessGateway {
        doc /* Secured entry point for remote access to the controller, IEC 62443 SL2. */
        port remoteLink : ~RemoteAccessPort;
        port controllerAccessOut : OperatorInterfacePort;
        attribute securityLevel : Integer = 2;     // WT-9
    }

    part def UtilityScada {
        doc /* External utility SCADA system receiving telemetry and alarms. */
        port scadaLinkIn : ~ScadaLinkPort;
    }

    part def RemoteEngineer {
        doc /* External remote user accessing the controller. */
        port remoteLinkOut : RemoteAccessPort;
    }

    part def ChlorineDosingSystem {
        doc /* Local control system dosing sodium hypochlorite into a water treatment line. */

        part flowMeter : FlowMeter;
        part chlorineAnalyser : ChlorineAnalyser;
        part tankLevelSensor : TankLevelSensor;
        part dosingPump : DosingPump;
        part dosingController : DosingController;
        part alarmManager : AlarmManager;
        part localHmi : LocalHmi;
        part dataHistorian : DataHistorian;
        part scadaGateway : ScadaGateway;
        part remoteAccessGateway : RemoteAccessGateway;

        interface flowToController : FlowSignalInterface
            connect src ::> flowMeter.flowSignalOut to dst ::> dosingController.flowIn;
        interface chlorineToController : ChlorineSignalInterface
            connect src ::> chlorineAnalyser.chlorineSignalOut to dst ::> dosingController.chlorineIn;
        interface chlorineToAlarms : ChlorineSignalInterface
            connect src ::> chlorineAnalyser.chlorineSignalOut to dst ::> alarmManager.chlorineIn;
        interface levelToAlarms : LevelSignalInterface
            connect src ::> tankLevelSensor.levelSignalOut to dst ::> alarmManager.levelIn;
        interface controllerToPump : PumpCommandInterface
            connect src ::> dosingController.pumpCommandOut to dst ::> dosingPump.pumpCommandIn;
        interface hmiToController : OperatorInterface
            connect src ::> localHmi.operatorCommandOut to dst ::> dosingController.modeIn;
        interface remoteToController : OperatorInterface
            connect src ::> remoteAccessGateway.controllerAccessOut to dst ::> dosingController.modeIn;
        interface alarmsToHmi : AlarmInterface
            connect src ::> alarmManager.alarmOut to dst ::> localHmi.alarmIn;
        interface alarmsToGateway : AlarmInterface
            connect src ::> alarmManager.alarmOut to dst ::> scadaGateway.alarmIn;
        interface dataToGateway : ProcessDataInterface
            connect src ::> dosingController.processDataOut to dst ::> scadaGateway.processDataIn;
        interface dataToHistorian : ProcessDataInterface
            connect src ::> dosingController.processDataOut to dst ::> dataHistorian.processDataIn;
    }

    // ---------- System and external actors ----------
    part chlorineDosingSystem : ChlorineDosingSystem;
    part utilityScada : UtilityScada;
    part remoteEngineer : RemoteEngineer;

    interface gatewayToScada : ScadaLinkInterface
        connect src ::> chlorineDosingSystem.scadaGateway.scadaLinkOut to dst ::> utilityScada.scadaLinkIn;
    interface remoteSessionLink : RemoteAccessInterface
        connect src ::> remoteEngineer.remoteLinkOut to dst ::> chlorineDosingSystem.remoteAccessGateway.remoteLink;

    // ---------- Requirements ----------
    requirement <'WT-1'> flowProportionalDosing {
        doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
    }

    requirement <'WT-2'> residualChlorineControl {
        doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
        subject controller : DosingController;
        require constraint { controller.chlorineSetpoint == 0.3 }
    }

    requirement <'WT-3'> residualChlorineAlarm {
        doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
        subject alarms : AlarmManager;
        require constraint { alarms.lowChlorineLimit == 0.1 }
        require constraint { alarms.highChlorineLimit == 0.6 }
        require constraint { alarms.alarmDelay == 5 }
    }

    requirement <'WT-4'> tankLowLevelWarning {
        doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
        subject alarms : AlarmManager;
        require constraint { alarms.lowTankLevelLimit == 15 }
    }

    requirement <'WT-5'> scadaTransmission {
        doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
    }

    requirement <'WT-6'> autoManualSwitch {
        doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
    }

    requirement <'WT-7'> zeroFlowDosingStop {
        doc /* Dosing shall stop automatically when the water flow is zero. */
        subject controller : DosingController;
        require constraint { controller.zeroFlowThreshold == 0 }
    }

    requirement <'WT-8'> analyserAccuracy {
        doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
        subject analyser : ChlorineAnalyser;
        require constraint { analyser.measurementAccuracy <= 0.02 }
    }

    requirement <'WT-9'> remoteAccessSecurity {
        doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
        subject gateway : RemoteAccessGateway;
        require constraint { gateway.securityLevel == 2 }
    }

    requirement <'WT-10'> chlorineRecordRetention {
        doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
        subject historian : DataHistorian;
        require constraint { historian.retentionPeriod >= 3 }
    }

    // ---------- Allocations ----------
    satisfy flowProportionalDosing by chlorineDosingSystem.dosingController;
    satisfy flowProportionalDosing by chlorineDosingSystem.flowMeter;
    satisfy flowProportionalDosing by chlorineDosingSystem.dosingPump;
    satisfy residualChlorineControl by chlorineDosingSystem.dosingController;
    satisfy residualChlorineAlarm by chlorineDosingSystem.alarmManager;
    satisfy tankLowLevelWarning by chlorineDosingSystem.alarmManager;
    satisfy tankLowLevelWarning by chlorineDosingSystem.tankLevelSensor;
    satisfy scadaTransmission by chlorineDosingSystem.scadaGateway;
    satisfy autoManualSwitch by chlorineDosingSystem.localHmi;
    satisfy autoManualSwitch by chlorineDosingSystem.dosingController;
    satisfy zeroFlowDosingStop by chlorineDosingSystem.dosingController;
    satisfy analyserAccuracy by chlorineDosingSystem.chlorineAnalyser;
    satisfy remoteAccessSecurity by chlorineDosingSystem.remoteAccessGateway;
    satisfy chlorineRecordRetention by chlorineDosingSystem.dataHistorian;

    // ---------- Verification ----------
    verification def VerifyFlowProportionalDosing {
        doc /* Method: test. Step the simulated flow and check the pump command scales proportionally. */
        subject sut : ChlorineDosingSystem;
        objective { verify flowProportionalDosing; }
    }

    verification def VerifyResidualTrim {
        doc /* Method: test. Disturb the process and confirm residual settles at 0.3 mg/L. */
        subject sut : ChlorineDosingSystem;
        objective { verify residualChlorineControl; }
    }

    verification def VerifyChlorineAlarms {
        doc /* Method: test. Inject values below 0.1 and above 0.6 mg/L; confirm alarm only after more than 5 minutes. */
        subject sut : ChlorineDosingSystem;
        objective { verify residualChlorineAlarm; }
    }

    verification def VerifyTankLowWarning {
        doc /* Method: test. Simulate tank level crossing 15 % and confirm the operator warning. */
        subject sut : ChlorineDosingSystem;
        objective { verify tankLowLevelWarning; }
    }

    verification def VerifyScadaTransmission {
        doc /* Method: test. Confirm values and alarms arrive at a SCADA test endpoint. */
        subject sut : ChlorineDosingSystem;
        objective { verify scadaTransmission; }
    }

    verification def VerifyModeSwitch {
        doc /* Method: demonstration. Operator switches between automatic and manual on the local HMI and dosing follows. */
        subject sut : ChlorineDosingSystem;
        objective { verify autoManualSwitch; }
    }

    verification def VerifyZeroFlowStop {
        doc /* Method: test. Set flow to zero in auto mode and confirm dosing stops. */
        subject sut : ChlorineDosingSystem;
        objective { verify zeroFlowDosingStop; }
    }

    verification def VerifyAnalyserAccuracy {
        doc /* Method: test. Calibrate against reference standards and confirm error within ±0.02 mg/L. */
        subject sut : ChlorineDosingSystem;
        objective { verify analyserAccuracy; }
    }

    verification def VerifyRemoteAccessSecurity {
        doc /* Method: analysis. Assess the remote access path against IEC 62443-3-3 SL2, supported by penetration testing. */
        subject sut : ChlorineDosingSystem;
        objective { verify remoteAccessSecurity; }
    }

    verification def VerifyRecordRetention {
        doc /* Method: inspection. Inspect historian configuration and storage sizing for at least 3 years of retention. */
        subject sut : ChlorineDosingSystem;
        objective { verify chlorineRecordRetention; }
    }
}
```