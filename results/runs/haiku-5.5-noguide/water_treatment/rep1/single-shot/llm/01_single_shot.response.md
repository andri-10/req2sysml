```sysml
package DrinkingWaterChlorinationControl {

    private import ScalarValues::*;

    // ---------- Value types ----------
    attribute def ChlorineConcentration :> Real;   // mg/L
    attribute def TankLevel :> Real;               // %
    attribute def VolumetricFlow :> Real;          // plant flow unit
    attribute def DoseRate :> Real;                // hypochlorite dose rate
    attribute def DurationMinutes :> Real;         // min
    attribute def AnalyserAccuracy :> Real;        // mg/L (+/-)
    attribute def RetentionYears :> Integer;       // years

    enum def DosingMode {
        enum automatic;
        enum manual;
    }

    // ---------- Item types ----------
    item def WaterFlow;
    item def ChlorineMeasurement;
    item def TankLevelReading;
    item def DoseCommand;
    item def OperatorCommand;
    item def ScadaMessage;
    item def ChlorineRecord;

    // ---------- Port definitions ----------
    port def FlowSignalPort { out item flow : WaterFlow; }
    port def MeasurementPort { out item measurement : ChlorineMeasurement; }
    port def LevelSignalPort { out item level : TankLevelReading; }
    port def DosingCommandPort { in item doseCommand : DoseCommand; }
    port def HmiPort { inout item command : OperatorCommand; }
    port def ScadaPort { inout item message : ScadaMessage; }
    port def RecordPort { out item record : ChlorineRecord; }

    // ---------- Context ----------
    part def TreatmentPlant {
        attribute inhabitants : Integer = 15000;
    }

    // ---------- Part definitions ----------
    part def ChlorineAnalyser {
        attribute accuracy : AnalyserAccuracy = 0.02;
        port measOut : MeasurementPort;
    }

    part def FlowMeter {
        port flowOut : FlowSignalPort;
    }

    part def TankLevelSensor {
        port levelOut : LevelSignalPort;
    }

    part def HypochloriteTank {
        attribute level : TankLevel;
    }

    part def DosingPump {
        attribute doseRate : DoseRate;
        port cmdIn : DosingCommandPort;
    }

    part def LocalHMI {
        port ctrlPort : ~HmiPort;
    }

    part def DataLogger {
        attribute retentionYears : RetentionYears = 3;
        port recordIn : ~RecordPort;
    }

    part def ChlorinationController {
        attribute measuredFlow : VolumetricFlow;
        attribute residualChlorine : ChlorineConcentration;
        attribute tankLevel : TankLevel;
        attribute doseFactor : DoseRate;
        attribute doseRate : DoseRate;
        attribute setpoint : ChlorineConcentration = 0.3;
        attribute alarmLowLimit : ChlorineConcentration = 0.1;
        attribute alarmHighLimit : ChlorineConcentration = 0.6;
        attribute alarmDelay : DurationMinutes = 5.0;
        attribute tankWarningLevel : TankLevel = 15.0;
        attribute mode : DosingMode = DosingMode::automatic;
        attribute securityLevel : Integer = 2;

        port flowIn : ~FlowSignalPort;
        port analyserIn : ~MeasurementPort;
        port levelIn : ~LevelSignalPort;
        port pumpOut : ~DosingCommandPort;
        port hmiPort : HmiPort;
        port scadaPort : ScadaPort;
        port recordOut : RecordPort;
    }

    part def UtilityScada {
        port link : ~ScadaPort;
    }

    part def ChlorinationControlSystem {
        part analyser : ChlorineAnalyser;
        part flowMeter : FlowMeter;
        part levelSensor : TankLevelSensor;
        part tank : HypochloriteTank;
        part pump : DosingPump;
        part controller : ChlorinationController;
        part hmi : LocalHMI;
        part logger : DataLogger;

        connect analyser.measOut to controller.analyserIn;
        connect flowMeter.flowOut to controller.flowIn;
        connect levelSensor.levelOut to controller.levelIn;
        connect controller.pumpOut to pump.cmdIn;
        connect hmi.ctrlPort to controller.hmiPort;
        connect controller.recordOut to logger.recordIn;
    }

    // ---------- Usages and external context ----------
    part plant : TreatmentPlant;
    part chlorinationSystem : ChlorinationControlSystem;
    part utilityScada : UtilityScada;

    connect chlorinationSystem.controller.scadaPort to utilityScada.link;

    // ---------- System requirements ----------
    requirement <'WT-1'> dosingProportionalToFlow {
        doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.controller.doseRate == sut.controller.doseFactor * sut.controller.measuredFlow
        }
    }

    requirement <'WT-2'> residualChlorineCorrection {
        doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.controller.setpoint == 0.3
        }
    }

    requirement <'WT-3'> chlorineAlarm {
        doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.controller.alarmLowLimit == 0.1 and
            sut.controller.alarmHighLimit == 0.6 and
            sut.controller.alarmDelay == 5.0
        }
    }

    requirement <'WT-4'> tankLevelWarning {
        doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.controller.tankWarningLevel == 15.0
        }
    }

    requirement <'WT-5'> scadaTransmission {
        doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
        subject sut : ChlorinationControlSystem;
    }

    requirement <'WT-6'> operatorModeSelection {
        doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.controller.mode == DosingMode::automatic or
            sut.controller.mode == DosingMode::manual
        }
    }

    requirement <'WT-7'> dosingStopOnZeroFlow {
        doc /* Dosing shall stop automatically when the water flow is zero. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            (sut.controller.measuredFlow != 0.0) or (sut.pump.doseRate == 0.0)
        }
    }

    requirement <'WT-8'> analyserAccuracy {
        doc /* The chlorine analyser shall have a measurement accuracy of +/-0.02 mg/L. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.analyser.accuracy <= 0.02
        }
    }

    requirement <'WT-9'> remoteAccessSecurity {
        doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.controller.securityLevel >= 2
        }
    }

    requirement <'WT-10'> recordRetention {
        doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
        subject sut : ChlorinationControlSystem;
        require constraint {
            sut.logger.retentionYears >= 3
        }
    }

    // ---------- Satisfaction relationships ----------
    satisfy dosingProportionalToFlow by chlorinationSystem.controller;
    satisfy dosingProportionalToFlow by chlorinationSystem.pump;
    satisfy residualChlorineCorrection by chlorinationSystem.controller;
    satisfy chlorineAlarm by chlorinationSystem.controller;
    satisfy tankLevelWarning by chlorinationSystem.controller;
    satisfy scadaTransmission by chlorinationSystem.controller;
    satisfy operatorModeSelection by chlorinationSystem.hmi;
    satisfy operatorModeSelection by chlorinationSystem.controller;
    satisfy dosingStopOnZeroFlow by chlorinationSystem.controller;
    satisfy dosingStopOnZeroFlow by chlorinationSystem.pump;
    satisfy analyserAccuracy by chlorinationSystem.analyser;
    satisfy remoteAccessSecurity by chlorinationSystem.controller;
    satisfy recordRetention by chlorinationSystem.logger;

    // ---------- Verification cases ----------
    verification def VerifyWT1 {
        doc /* Inject a range of flow values and check that the dose rate tracks flow proportionally. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement dosingProportionalToFlow; }
    }

    verification def VerifyWT2 {
        doc /* Run the dosing loop with a disturbed outlet chlorine value and check return to 0.3 mg/L. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement residualChlorineCorrection; }
    }

    verification def VerifyWT3 {
        doc /* Apply chlorine values below 0.1 and above 0.6 mg/L for durations around 5 minutes and check alarm timing. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement chlorineAlarm; }
    }

    verification def VerifyWT4 {
        doc /* Lower the tank level below 15 % and check that the operator warning is raised. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement tankLevelWarning; }
    }

    verification def VerifyWT5 {
        doc /* Generate measurements and alarms and check they arrive at the utility SCADA system. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement scadaTransmission; }
    }

    verification def VerifyWT6 {
        doc /* Switch between automatic and manual modes on the local HMI and check the controller mode changes. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement operatorModeSelection; }
    }

    verification def VerifyWT7 {
        doc /* Set the measured flow to zero and check that the pump dose rate goes to zero. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement dosingStopOnZeroFlow; }
    }

    verification def VerifyWT8 {
        doc /* Compare analyser readings against a certified reference standard and check the error stays within +/-0.02 mg/L. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement analyserAccuracy; }
    }

    verification def VerifyWT9 {
        doc /* Audit remote access controls and check conformance to IEC 62443 security level 2. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement remoteAccessSecurity; }
    }

    verification def VerifyWT10 {
        doc /* Inspect the data logger configuration and check chlorine records are retained for at least 3 years. */
        subject sut : ChlorinationControlSystem;
        objective { verify requirement recordRetention; }
    }
}
```