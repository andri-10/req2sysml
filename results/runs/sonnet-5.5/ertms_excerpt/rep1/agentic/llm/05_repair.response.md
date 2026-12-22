```sysml
package EtcsOnboardTracksideModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def BrakeCommand;
    item def FailureIndication;
    item def TrainStatus;
    item def PerformanceRestriction;
    item def TargetCheckRequest;
    item def TargetCheckResult;
    item def TrainMotionData;
    item def ExternalIntegrityInfo;
    item def IntegrityConfirmation;
    item def TrainDataConfirmation;
    item def RbcAreaEntryEvent;
    item def RadioSessionCommand;
    item def RadioMessage;
    item def DriverInput;
    item def DriverDisplay;
    item def TrackMessage;
    item def TrainIntegrityReport :> TrackMessage;
    item def TrainData :> TrackMessage;
    item def MaRevocationProposal :> TrackMessage;
    item def MaRevocationResponse :> TrackMessage;
    item def HandoverMessage :> TrackMessage;

    // ---------------- Ports ----------------
    port def BrakeCommandPort {
        out item brakeCommand : BrakeCommand;
    }
    port def DisplayPort {
        out item failureIndication : FailureIndication;
    }
    port def TrainStatusPort {
        out item trainStatus : TrainStatus;
    }
    port def RestrictionReportPort {
        out item performanceRestriction : PerformanceRestriction;
    }
    port def TargetCheckPort {
        out item targetCheckRequest : TargetCheckRequest;
        in item targetCheckResult : TargetCheckResult;
    }
    port def TrainMotionPort {
        out item trainMotionData : TrainMotionData;
    }
    port def IntegrityInputPort {
        out item externalIntegrityInfo : ExternalIntegrityInfo;
    }
    port def DriverConfirmationPort {
        out item integrityConfirmation : IntegrityConfirmation;
        out item trainDataConfirmation : TrainDataConfirmation;
    }
    port def TrackMessagePort {
        out item trackMessage : TrackMessage;
    }
    port def AreaEntryPort {
        out item areaEntryEvent : RbcAreaEntryEvent;
    }
    port def RadioControlPort {
        out item sessionCommand : RadioSessionCommand;
    }
    port def RadioLinkPort {
        inout item radioMessage : RadioMessage;
    }
    port def DriverInterfacePort {
        out item driverInput : DriverInput;
        in item driverDisplay : DriverDisplay;
    }

    // ---------------- Interface definitions ----------------
    interface def BrakeCommandInterface {
        end provider : BrakeCommandPort;
        end consumer : ~BrakeCommandPort;
    }
    interface def DisplayInterface {
        end provider : DisplayPort;
        end consumer : ~DisplayPort;
    }
    interface def TrainStatusInterface {
        end provider : TrainStatusPort;
        end consumer : ~TrainStatusPort;
    }
    interface def RestrictionReportInterface {
        end provider : RestrictionReportPort;
        end consumer : ~RestrictionReportPort;
    }
    interface def TargetCheckInterface {
        end provider : TargetCheckPort;
        end consumer : ~TargetCheckPort;
    }
    interface def IntegrityInputInterface {
        end provider : IntegrityInputPort;
        end consumer : ~IntegrityInputPort;
    }
    interface def DriverConfirmationInterface {
        end provider : DriverConfirmationPort;
        end consumer : ~DriverConfirmationPort;
    }
    interface def TrackMessageInterface {
        end provider : TrackMessagePort;
        end consumer : ~TrackMessagePort;
    }
    interface def AreaEntryInterface {
        end provider : AreaEntryPort;
        end consumer : ~AreaEntryPort;
    }
    interface def RadioControlInterface {
        end provider : RadioControlPort;
        end consumer : ~RadioControlPort;
    }
    interface def RadioLinkInterface {
        end provider : RadioLinkPort;
        end consumer : ~RadioLinkPort;
    }
    interface def DriverInterface {
        end provider : DriverInterfacePort;
        end consumer : ~DriverInterfacePort;
    }

    // ---------------- Part definitions ----------------
    part def OnboardSupervisor {
        port brakeCmdPort : BrakeCommandPort;
        port displayPort : DisplayPort;
        port statusPort : TrainStatusPort;
        port restrictionPort : RestrictionReportPort;
        port targetCheckPort : ~TargetCheckPort;
        port speedPort : ~TrainMotionPort;
        attribute safetyCompromised : Boolean;
        attribute standstill : Boolean;
    }

    part def TrainIntegrityHandler {
        port externalIntegrityPort : ~IntegrityInputPort;
        port driverConfirmPort : ~DriverConfirmationPort;
        port statusPort : ~TrainStatusPort;
        port integrityOutPort : TrackMessagePort;
    }

    part def TrainDataHandler {
        port driverConfirmPort : ~DriverConfirmationPort;
        port areaEntryPort : ~AreaEntryPort;
        port trainDataOutPort : TrackMessagePort;
    }

    part def MaRevocationHandler {
        port revocationInPort : ~TrackMessagePort;
        port revocationOutPort : TrackMessagePort;
        port targetCheckPort : TargetCheckPort;
        attribute currentTargetLocation : LengthValue;
    }

    part def RbcTransitionManager {
        port handoverPort : TrackMessagePort;
        port areaEntryPort : AreaEntryPort;
        port radioControlPort : RadioControlPort;
        attribute operationalRadioCount : Integer;
    }

    part def RadioCommunicationUnit {
        port integrityIn : ~TrackMessagePort;
        port trainDataIn : ~TrackMessagePort;
        port restrictionIn : ~RestrictionReportPort;
        port revocationToOnboard : TrackMessagePort;
        port revocationFromOnboard : ~TrackMessagePort;
        port handoverPort : ~TrackMessagePort;
        port radioControlPort : ~RadioControlPort;
        port rbcLink : RadioLinkPort;
    }

    part def Dmi {
        port displayPort : ~DisplayPort;
        port integrityConfirmOut : DriverConfirmationPort;
        port trainDataConfirmOut : DriverConfirmationPort;
        port driverPort : ~DriverInterfacePort;
    }

    part def Driver {
        port driverPort : DriverInterfacePort;
    }

    part def Rbc {
        port rbcLink : ~RadioLinkPort;
    }

    part def ExternalIntegritySystem {
        port integrityOut : IntegrityInputPort;
    }

    part def TrainBrake {
        port brakeCmdPort : ~BrakeCommandPort;
    }

    // ---------------- System ----------------
    part def EtcsOnboardTrackside {
        part onboardSupervisor : OnboardSupervisor;
        part trainIntegrityHandler : TrainIntegrityHandler;
        part trainDataHandler : TrainDataHandler;
        part maRevocationHandler : MaRevocationHandler;
        part rbcTransitionManager : RbcTransitionManager;
        part radioCommunicationUnit : RadioCommunicationUnit;
        part dmi : Dmi;
        part driver : Driver;
        part rbc : Rbc;
        part externalIntegritySystem : ExternalIntegritySystem;
        part trainBrake : TrainBrake;

        interface supervisorToBrake : BrakeCommandInterface connect
            provider ::> onboardSupervisor.brakeCmdPort to consumer ::> trainBrake.brakeCmdPort;
        interface supervisorToDmi : DisplayInterface connect
            provider ::> onboardSupervisor.displayPort to consumer ::> dmi.displayPort;
        interface supervisorStatusToIntegrity : TrainStatusInterface connect
            provider ::> onboardSupervisor.statusPort to consumer ::> trainIntegrityHandler.statusPort;
        interface supervisorRestrictionToRadio : RestrictionReportInterface connect
            provider ::> onboardSupervisor.restrictionPort to consumer ::> radioCommunicationUnit.restrictionIn;
        interface revocationTargetCheck : TargetCheckInterface connect
            provider ::> maRevocationHandler.targetCheckPort to consumer ::> onboardSupervisor.targetCheckPort;
        interface externalIntegrityToHandler : IntegrityInputInterface connect
            provider ::> externalIntegritySystem.integrityOut to consumer ::> trainIntegrityHandler.externalIntegrityPort;
        interface dmiIntegrityConfirm : DriverConfirmationInterface connect
            provider ::> dmi.integrityConfirmOut to consumer ::> trainIntegrityHandler.driverConfirmPort;
        interface dmiTrainDataConfirm : DriverConfirmationInterface connect
            provider ::> dmi.trainDataConfirmOut to consumer ::> trainDataHandler.driverConfirmPort;
        interface driverToDmi : DriverInterface connect
            provider ::> driver.driverPort to consumer ::> dmi.driverPort;
        interface integrityToRadio : TrackMessageInterface connect
            provider ::> trainIntegrityHandler.integrityOutPort to consumer ::> radioCommunicationUnit.integrityIn;
        interface trainDataToRadio : TrackMessageInterface connect
            provider ::> trainDataHandler.trainDataOutPort to consumer ::> radioCommunicationUnit.trainDataIn;
        interface radioToRevocation : TrackMessageInterface connect
            provider ::> radioCommunicationUnit.revocationToOnboard to consumer ::> maRevocationHandler.revocationInPort;
        interface revocationToRadio : TrackMessageInterface connect
            provider ::> maRevocationHandler.revocationOutPort to consumer ::> radioCommunicationUnit.revocationFromOnboard;
        interface handoverToRadio : TrackMessageInterface connect
            provider ::> rbcTransitionManager.handoverPort to consumer ::> radioCommunicationUnit.handoverPort;
        interface radioControl : RadioControlInterface connect
            provider ::> rbcTransitionManager.radioControlPort to consumer ::> radioCommunicationUnit.radioControlPort;
        interface areaEntryToTrainData : AreaEntryInterface connect
            provider ::> rbcTransitionManager.areaEntryPort to consumer ::> trainDataHandler.areaEntryPort;
        interface radioToRbc : RadioLinkInterface connect
            provider ::> radioCommunicationUnit.rbcLink to consumer ::> rbc.rbcLink;
    }

    part etcsOnboardTrackside : EtcsOnboardTrackside;

    // ---------------- Requirements ----------------
    requirement <'4.9.5.1'> externalIntegritySending {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
    }
    requirement <'4.9.5.4'> manualIntegrityConfirmation {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
    }
    requirement <'4.9.9.1'> trainDataSending {
        doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
    }
    requirement <'4.9.10.1'> cooperativeMaRevocation {
        doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
    }
    requirement <'4.9.10.2'> revocationToNewTarget {
        doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
    }
    requirement <'4.9.10.3'> newTargetAcceptanceCheck {
        doc /* The new target location shall be checked for acceptance by the on board. */
    }
    requirement <'4.9.10.4'> rejectUnreachableTarget {
        doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
    }
    requirement <'4.9.12.1'> automaticRbcTransition {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
    }
    requirement <'4.9.12.2'> twoRadioNoPenalty {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
    }
    requirement <'4.9.12.3'> singleRadioTransition {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
    }
    requirement <'5.2.1.1'> failureBrakeCommand {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
    }
    requirement <'5.2.1.2a'> failureDisplay {
        doc /* The occurrence of a failure shall be displayed on the DMI. */
    }
    requirement <'5.2.1.2c'> restrictionToRbc {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
    }

    // ---------------- Satisfaction ----------------
    satisfy externalIntegritySending by etcsOnboardTrackside.trainIntegrityHandler;
    satisfy manualIntegrityConfirmation by etcsOnboardTrackside.trainIntegrityHandler;
    satisfy trainDataSending by etcsOnboardTrackside.trainDataHandler;
    satisfy cooperativeMaRevocation by etcsOnboardTrackside.maRevocationHandler;
    satisfy revocationToNewTarget by etcsOnboardTrackside.maRevocationHandler;
    satisfy newTargetAcceptanceCheck by etcsOnboardTrackside.maRevocationHandler;
    satisfy rejectUnreachableTarget by etcsOnboardTrackside.maRevocationHandler;
    satisfy automaticRbcTransition by etcsOnboardTrackside.rbcTransitionManager;
    satisfy twoRadioNoPenalty by etcsOnboardTrackside.rbcTransitionManager;
    satisfy twoRadioNoPenalty by etcsOnboardTrackside.radioCommunicationUnit;
    satisfy singleRadioTransition by etcsOnboardTrackside.rbcTransitionManager;
    satisfy failureBrakeCommand by etcsOnboardTrackside.onboardSupervisor;
    satisfy failureDisplay by etcsOnboardTrackside.dmi;
    satisfy restrictionToRbc by etcsOnboardTrackside.onboardSupervisor;

    // ---------------- Verification ----------------
    verification externalIntegrityForwardingTest {
        doc /* Inject external integrity info and verify the report reaches the RBC. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify externalIntegritySending;
        }
    }
    verification manualIntegrityConfirmationTest {
        doc /* Driver confirmation is accepted at standstill and refused when moving. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify manualIntegrityConfirmation;
        }
    }
    verification trainDataTriggerTest {
        doc /* Train data sent after driver confirmation and on RBC area entry. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify trainDataSending;
        }
    }
    verification maRevocationTest {
        doc /* RBC proposes new targets: reachable one accepted; unreachable one rejected with old target retained. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify cooperativeMaRevocation;
            verify revocationToNewTarget;
            verify newTargetAcceptanceCheck;
            verify rejectUnreachableTarget;
        }
    }
    verification automaticHandoverTest {
        doc /* Run across an RBC boundary and observe no driver action. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify automaticRbcTransition;
        }
    }
    verification twoRadioHandoverPerformanceTest {
        doc /* Measure spacing and speed impact with two radios. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify twoRadioNoPenalty;
        }
    }
    verification singleRadioHandoverTest {
        doc /* Handover with a single radio completes, penalty measured. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify singleRadioTransition;
        }
    }
    verification failureBrakeTest {
        doc /* Inject safety-compromising failures and verify brake command and stop. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify failureBrakeCommand;
        }
    }
    verification failureDisplayTest {
        doc /* Inject failure and verify DMI indication. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify failureDisplay;
        }
    }
    verification restrictionReportTest {
        doc /* Inject performance-limiting failure and verify the restriction is sent to the RBC when radio is available. */
        subject testSubject : EtcsOnboardTrackside;
        objective {
            verify restrictionToRbc;
        }
    }
}
```