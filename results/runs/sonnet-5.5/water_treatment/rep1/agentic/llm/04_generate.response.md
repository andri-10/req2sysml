```sysml
package ChlorineDosingSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def FlowMeasurement;
    item def ChlorineMeasurement;
    item def TankLevelMeasurement;
    item def DoseCommand;
    item def ModeRequest;
    item def OperatorDisplayData;
    item def ProcessData;
    item def AlarmEvent;
    item def EngineeringAccessData;
    item def RemoteSession;
    item def ScadaTelegram;
    item def OperatorInteraction;

    // ---------------- Ports ----------------
    port def FlowSignalPort {
        out item flowMeasurement : FlowMeasurement;
    }
    port def ChlorineSignalPort {
        out item chlorineMeasurement : ChlorineMeasurement;
    }
    port def LevelSignalPort {
        out item tankLevelMeasurement : TankLevelMeasurement;
    }
    port def PumpCommandPort {
        out item doseCommand : DoseCommand;
    }
    port def HmiDataPort {
        inout item modeRequest : ModeRequest;
        inout item operatorDisplayData : OperatorDisplayData;
    }
    port def ProcessDataPort {
        out item processData : ProcessData;
        out item alarmEvent : AlarmEvent;
    }
    port def RemoteAccessPort {
        inout item engineeringAccessData : EngineeringAccessData;
    }
    port def RemoteLinkPort {
        inout item remoteSession : RemoteSession;
    }
    port def ScadaLinkPort {
        out item scadaTelegram : ScadaTelegram;
    }
    port def OperatorInteractionPort {
        inout item operatorInteraction : OperatorInteraction;
    }

    // ---------------- Interfaces ----------------
    interface def FlowSignalInterface {
        end supplierEnd : FlowSignalPort;
        end consumerEnd : ~FlowSignalPort;
    }
    interface def ChlorineSignalInterface {
        end supplierEnd : ChlorineSignalPort;
        end consumerEnd : ~ChlorineSignalPort;
    }
    interface def LevelSignalInterface {
        end supplierEnd : LevelSignalPort;
        end consumerEnd : ~LevelSignalPort;
    }
    interface def PumpCommandInterface {
        end supplierEnd : PumpCommandPort;
        end consumerEnd : ~PumpCommandPort;
    }
    interface def HmiInterface {
        end controllerEnd : HmiDataPort;
        end hmiEnd : ~HmiDataPort;
    }
    interface def ProcessDataInterface {
        end supplierEnd : ProcessDataPort;
        end consumerEnd : ~ProcessDataPort;
    }
    interface def RemoteAccessInterface {
        end controllerEnd : RemoteAccessPort;
        end guardEnd : ~RemoteAccessPort;
    }
    interface def ScadaInterface {
        end gatewayEnd : ScadaLinkPort;
        end scadaEnd : ~ScadaLinkPort;
    }
    interface def OperatorInterface {
        end hmiEnd : OperatorInteractionPort;
        end operatorEnd : ~OperatorInteractionPort;
    }

    // ---------------- Part definitions ----------------
    part def DosingController {
        port flowIn : ~FlowSignalPort;
        port chlorineIn : ~ChlorineSignalPort;
        port levelIn : ~LevelSignalPort;
        port pumpCmdOut : PumpCommandPort;
        port hmiPort : HmiDataPort;
        port dataOut : ProcessDataPort;
        port remoteAccessPort : RemoteAccessPort;

        attribute chlorineSetpoint : Real = 0.3;          // mg/L
        attribute lowChlorineAlarmThreshold : Real = 0.1; // mg/L
        attribute highChlorineAlarmThreshold : Real = 0.6; // mg/L
        attribute alarmDelay : DurationValue = 5 [min];
        attribute lowTankLevelWarning : Real = 15;        // percent
        attribute zeroFlowStopThreshold : Real = 0;
    }

    part def FlowMeter {
        port flowOut : FlowSignalPort;
    }

    part def ChlorineAnalyser {
        port chlorineOut : ChlorineSignalPort;
        attribute measurementAccuracy : Real = 0.02;      // mg/L
    }

    part def TankLevelSensor {
        port levelOut : LevelSignalPort;
    }

    part def DosingPump {
        port pumpCmdIn : ~PumpCommandPort;
    }

    part def LocalHmi {
        port controllerPort : ~HmiDataPort;
        port operatorPort : OperatorInteractionPort;
    }

    part def ScadaGateway {
        port dataIn : ~ProcessDataPort;
        port scadaPort : ScadaLinkPort;
    }

    part def RemoteAccessGuard {
        port controllerSide : ~RemoteAccessPort;
        port remoteSide : RemoteLinkPort;
        attribute securityLevel : Integer = 2;
    }

    part def DataHistorian {
        port recordIn : ~ProcessDataPort;
        attribute retentionPeriodYears : Real = 3;
    }

    part def Operator {
        port hmiSide : ~OperatorInteractionPort;
    }

    part def UtilityScada {
        port gatewaySide : ~ScadaLinkPort;
    }

    part def ChlorineDosingSystem {
        part dosingController : DosingController;
        part flowMeter : FlowMeter;
        part chlorineAnalyser : ChlorineAnalyser;
        part tankLevelSensor : TankLevelSensor;
        part dosingPump : DosingPump;
        part localHmi : LocalHmi;
        part scadaGateway : ScadaGateway;
        part remoteAccessGuard : RemoteAccessGuard;
        part dataHistorian : DataHistorian;
        part operator : Operator;
        part utilityScada : UtilityScada;

        interface flowToController : FlowSignalInterface connect
            supplierEnd ::> flowMeter.flowOut to consumerEnd ::> dosingController.flowIn;
        interface chlorineToController : ChlorineSignalInterface connect
            supplierEnd ::> chlorineAnalyser.chlorineOut to consumerEnd ::> dosingController.chlorineIn;
        interface levelToController : LevelSignalInterface connect
            supplierEnd ::> tankLevelSensor.levelOut to consumerEnd ::> dosingController.levelIn;
        interface controllerToPump : PumpCommandInterface connect
            supplierEnd ::> dosingController.pumpCmdOut to consumerEnd ::> dosingPump.pumpCmdIn;
        interface controllerToHmi : HmiInterface connect
            controllerEnd ::> dosingController.hmiPort to hmiEnd ::> localHmi.controllerPort;
        interface controllerToGateway : ProcessDataInterface connect
            supplierEnd ::> dosingController.dataOut to consumerEnd ::> scadaGateway.dataIn;
        interface controllerToHistorian : ProcessDataInterface connect
            supplierEnd ::> dosingController.dataOut to consumerEnd ::> dataHistorian.recordIn;
        interface controllerToRemoteGuard : RemoteAccessInterface connect
            controllerEnd ::> dosingController.remoteAccessPort to guardEnd ::> remoteAccessGuard.controllerSide;
        interface operatorToHmi : OperatorInterface connect
            hmiEnd ::> localHmi.operatorPort to operatorEnd ::> operator.hmiSide;
        interface gatewayToScada : ScadaInterface connect
            gatewayEnd ::> scadaGateway.scadaPort to scadaEnd ::> utilityScada.gatewaySide;
    }

    part chlorineDosingSystem : ChlorineDosingSystem;

    // ---------------- Requirements ----------------
    requirement <'WT-1'> flowProportionalDosing {
        doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
    }

    requirement <'WT-2'> residualChlorineControl {
        doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
        subject controller : DosingController;
        attribute targetResidual : Real = 0.3;
        require constraint { controller.chlorineSetpoint == targetResidual }
    }

    requirement <'WT-3'> residualChlorineAlarm {
        doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
        subject controller : DosingController;
        attribute lowLimit : Real = 0.1;
        attribute highLimit : Real = 0.6;
        attribute delayLimit : DurationValue = 5 [min];
        require constraint { controller.lowChlorineAlarmThreshold == lowLimit }
        require constraint { controller.highChlorineAlarmThreshold == highLimit }
        require constraint { controller.alarmDelay == delayLimit }
    }

    requirement <'WT-4'> lowTankLevelWarning {
        doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
        subject controller : DosingController;
        attribute levelLimit : Real = 15;
        require constraint { controller.lowTankLevelWarning == levelLimit }
    }

    requirement <'WT-5'> scadaTransmission {
        doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
    }

    requirement <'WT-6'> autoManualSwitching {
        doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
    }

    requirement <'WT-7'> zeroFlowDosingStop {
        doc /* Dosing shall stop automatically when the water flow is zero. */
    }

    requirement <'WT-8'> analyserAccuracy {
        doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
        subject analyser : ChlorineAnalyser;
        attribute maxAccuracyError : Real = 0.02;
        require constraint { analyser.measurementAccuracy <= maxAccuracyError }
    }

    requirement <'WT-9'> remoteAccessSecurity {
        doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
        subject guard : RemoteAccessGuard;
        attribute requiredLevel : Integer = 2;
        require constraint { guard.securityLevel >= requiredLevel }
    }

    requirement <'WT-10'> recordRetention {
        doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
        subject historian : DataHistorian;
        attribute minRetentionYears : Real = 3;
        require constraint { historian.retentionPeriodYears >= minRetentionYears }
    }

    // ---------------- Satisfaction ----------------
    satisfy flowProportionalDosing by chlorineDosingSystem.dosingController;
    satisfy residualChlorineControl by chlorineDosingSystem.dosingController;
    satisfy residualChlorineAlarm by chlorineDosingSystem.dosingController;
    satisfy lowTankLevelWarning by chlorineDosingSystem.dosingController;
    satisfy scadaTransmission by chlorineDosingSystem.scadaGateway;
    satisfy autoManualSwitching by chlorineDosingSystem.localHmi;
    satisfy zeroFlowDosingStop by chlorineDosingSystem.dosingController;
    satisfy analyserAccuracy by chlorineDosingSystem.chlorineAnalyser;
    satisfy remoteAccessSecurity by chlorineDosingSystem.remoteAccessGuard;
    satisfy recordRetention by chlorineDosingSystem.dataHistorian;

    // ---------------- Verification ----------------
    verification verifyFlowProportionalDosing {
        doc /* Test: step the simulated flow signal and check the dose command scales proportionally. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify flowProportionalDosing;
        }
    }

    verification verifyResidualControl {
        doc /* Test: closed-loop test or simulation showing outlet residual settles at 0.3 mg/L after disturbances. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify residualChlorineControl;
        }
    }

    verification verifyChlorineAlarms {
        doc /* Test: inject residual values below 0.1 and above 0.6 mg/L; check alarm only after more than 5 minutes. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify residualChlorineAlarm;
        }
    }

    verification verifyTankLevelWarning {
        doc /* Test: lower simulated level below 15 % and check the operator warning. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify lowTankLevelWarning;
        }
    }

    verification verifyScadaTransmission {
        doc /* Test: check values and alarms arrive at a SCADA test endpoint. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify scadaTransmission;
        }
    }

    verification verifyModeSwitching {
        doc /* Demonstration: operator switches auto/manual on the local HMI and dosing behaviour changes accordingly. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify autoManualSwitching;
        }
    }

    verification verifyZeroFlowStop {
        doc /* Test: set flow to zero in auto mode and confirm dosing stops. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify zeroFlowDosingStop;
        }
    }

    verification verifyAnalyserAccuracy {
        doc /* Test: calibrate against reference standards and confirm error within ±0.02 mg/L. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify analyserAccuracy;
        }
    }

    verification verifyRemoteAccessSecurity {
        doc /* Analysis: IEC 62443-3-3 SL2 assessment of remote access, supported by penetration testing/inspection of the guard. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify remoteAccessSecurity;
        }
    }

    verification verifyRecordRetention {
        doc /* Inspection: inspect historian storage sizing and retention configuration for at least 3 years. */
        subject testSubject : ChlorineDosingSystem;
        objective {
            verify recordRetention;
        }
    }
}
```