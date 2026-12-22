```sysml
package ChlorinationControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ===== Attribute / item definitions =====
    attribute def ChlorineConcentration :> ScalarQuantityValue;
    attribute def FlowRate :> ScalarQuantityValue;
    attribute def Percentage :> ScalarQuantityValue;

    enum def DosingMode { enum automatic; enum manual; }

    item def WaterFlowSignal { attribute flow : Real; }
    item def ChlorineSignal { attribute concentration : Real; }
    item def TankLevelSignal { attribute levelPercent : Real; }
    item def DosingCommand { attribute rate : Real; }
    item def AlarmMessage { attribute alarmText : String; }
    item def MeasuredData { attribute value : Real; attribute timestamp : String; }
    item def OperatorWarning { attribute warningText : String; }
    item def ModeCommand { attribute mode : DosingMode; }

    // ===== Ports =====
    port def FlowInPort { in item flowIn : WaterFlowSignal; }
    port def ChlorineInPort { in item chlorineIn : ChlorineSignal; }
    port def LevelInPort { in item levelIn : TankLevelSignal; }
    port def DosingOutPort { out item doseOut : DosingCommand; }
    port def DosingInPort { in item doseIn : DosingCommand; }
    port def ScadaPort { out item dataOut : MeasuredData; out item alarmOut : AlarmMessage; }
    port def ScadaInPort { in item dataIn : MeasuredData; in item alarmIn : AlarmMessage; }
    port def HmiPort { out item modeOut : ModeCommand; in item warningIn : OperatorWarning; }
    port def HmiCtrlPort { in item modeIn : ModeCommand; out item warningOut : OperatorWarning; }
    port def RemoteAccessPort { }

    // ===== Part definitions =====
    part def FlowMeter { port flowOut : ~FlowInPort; }
    part def ChlorineAnalyser {
        attribute accuracy : Real = 0.02; // mg/L
        port chlorineOut : ~ChlorineInPort;
    }
    part def TankLevelSensor { port levelOut : ~LevelInPort; }
    part def DosingPump { port doseIn : DosingInPort; }
    part def LocalHMI { port ctrlPort : HmiPort; }
    part def DataLogger {
        attribute retentionYears : Real = 3;
        port dataIn : ScadaInPort;
    }
    part def Controller {
        attribute setpointChlorine : Real = 0.3;   // mg/L
        attribute alarmLow : Real = 0.1;           // mg/L
        attribute alarmHigh : Real = 0.6;          // mg/L
        attribute alarmDelayMin : Real = 5;        // minutes
        attribute tankLowLevel : Real = 15;        // percent
        attribute securityLevel : Integer = 2;     // IEC 62443 SL
        attribute currentMode : DosingMode = DosingMode::automatic;
        port flowIn : FlowInPort;
        port chlorineIn : ChlorineInPort;
        port levelIn : LevelInPort;
        port doseOut : DosingOutPort;
        port scadaOut : ScadaPort;
        port hmiPort : HmiCtrlPort;
        port logOut : ScadaPort;
        port remoteAccess : RemoteAccessPort;
    }
    part def ScadaSystem { port scadaIn : ScadaInPort; }
    part def WaterTreatmentPlant;

    part def ChlorinationControlSystem {
        part controller : Controller;
        part flowMeter : FlowMeter;
        part analyser : ChlorineAnalyser;
        part levelSensor : TankLevelSensor;
        part pump : DosingPump;
        part hmi : LocalHMI;
        part logger : DataLogger;

        connection flowConn connect flowMeter.flowOut to controller.flowIn;
        connection chlorineConn connect analyser.chlorineOut to controller.chlorineIn;
        connection levelConn connect levelSensor.levelOut to controller.levelIn;
        connection doseConn connect controller.doseOut to pump.doseIn;
        connection hmiConn connect hmi.ctrlPort to controller.hmiPort;
        connection logConn connect controller.logOut to logger.dataIn;
    }

    // ===== Requirements =====
    requirement def ChlorinationRequirement { doc /* Base requirement */ }

    requirement <'WT-1'> proportionalDosing : ChlorinationRequirement {
        doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
    }
    requirement <'WT-2'> residualChlorineControl : ChlorinationRequirement {
        doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
        attribute setpoint : Real = 0.3;
    }
    requirement <'WT-3'> chlorineAlarm : ChlorinationRequirement {
        doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
        attribute lowLimit : Real = 0.1;
        attribute highLimit : Real = 0.6;
        attribute delayMin : Real = 5;
    }
    requirement <'WT-4'> tankLevelWarning : ChlorinationRequirement {
        doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
        attribute threshold : Real = 15;
    }
    requirement <'WT-5'> scadaTransmission : ChlorinationRequirement {
        doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
    }
    requirement <'WT-6'> modeSwitching : ChlorinationRequirement {
        doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
    }
    requirement <'WT-7'> stopOnZeroFlow : ChlorinationRequirement {
        doc /* Dosing shall stop automatically when the water flow is zero. */
    }
    requirement <'WT-8'> analyserAccuracy : ChlorinationRequirement {
        doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
        attribute accuracy : Real = 0.02;
    }
    requirement <'WT-9'> remoteAccessSecurity : ChlorinationRequirement {
        doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
        attribute requiredSecurityLevel : Integer = 2;
    }
    requirement <'WT-10'> recordRetention : ChlorinationRequirement {
        doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
        attribute minRetentionYears : Real = 3;
    }

    // ===== Constraints =====
    constraint def AlarmCondition {
        in chlorine : Real; in lowLimit : Real; in highLimit : Real;
        in durationMin : Real; in delayMin : Real;
        (chlorine < lowLimit or chlorine > highLimit) and durationMin > delayMin
    }
    constraint def ProportionalDose {
        in dose : Real; in flow : Real; in k : Real;
        dose == k * flow
    }
    constraint def ZeroFlowStop {
        in flow : Real; in dose : Real;
        flow == 0 implies dose == 0
    }
    constraint def LowTankWarning {
        in level : Real; in threshold : Real;
        level < threshold
    }
    constraint def AccuracyBound {
        in accuracy : Real;
        accuracy <= 0.02
    }
    constraint def RetentionBound {
        in years : Real;
        years >= 3
    }

    // ===== System usage =====
    part plant : WaterTreatmentPlant {
        part chlorination : ChlorinationControlSystem;
        part scada : ScadaSystem;
        connection scadaConn connect chlorination.controller.scadaOut to scada.scadaIn;
    }

    // ===== Satisfaction =====
    satisfy requirement 'WT-1' by plant.chlorination.controller;
    satisfy requirement 'WT-2' by plant.chlorination.controller;
    satisfy requirement 'WT-3' by plant.chlorination.controller;
    satisfy requirement 'WT-4' by plant.chlorination.controller;
    satisfy requirement 'WT-5' by plant.chlorination.controller;
    satisfy requirement 'WT-6' by plant.chlorination.hmi;
    satisfy requirement 'WT-7' by plant.chlorination.controller;
    satisfy requirement 'WT-8' by plant.chlorination.analyser;
    satisfy requirement 'WT-9' by plant.chlorination.controller;
    satisfy requirement 'WT-10' by plant.chlorination.logger;

    // ===== Verification =====
    part def TestSystem;

    verification def VerifyProportionalDosing {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-1'; }
    }
    verification def VerifyResidualControl {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-2'; }
    }
    verification def VerifyChlorineAlarm {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-3'; }
    }
    verification def VerifyTankWarning {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-4'; }
    }
    verification def VerifyScadaTransmission {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-5'; }
    }
    verification def VerifyModeSwitching {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-6'; }
    }
    verification def VerifyZeroFlowStop {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-7'; }
    }
    verification def VerifyAnalyserAccuracy {
        subject sut : ChlorineAnalyser;
        objective { verify 'WT-8'; }
    }
    verification def VerifyRemoteAccessSecurity {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-9'; }
    }
    verification def VerifyRecordRetention {
        subject sut : ChlorinationControlSystem;
        objective { verify 'WT-10'; }
    }

    verification verifyWT1 : VerifyProportionalDosing;
    verification verifyWT2 : VerifyResidualControl;
    verification verifyWT3 : VerifyChlorineAlarm;
    verification verifyWT4 : VerifyTankWarning;
    verification verifyWT5 : VerifyScadaTransmission;
    verification verifyWT6 : VerifyModeSwitching;
    verification verifyWT7 : VerifyZeroFlowStop;
    verification verifyWT8 : VerifyAnalyserAccuracy;
    verification verifyWT9 : VerifyRemoteAccessSecurity;
    verification verifyWT10 : VerifyRecordRetention;
}
```