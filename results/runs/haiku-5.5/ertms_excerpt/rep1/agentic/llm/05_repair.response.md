```sysml
package EtcsOnboardModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def IntegrityStatus;
    item def DriverCommand;
    item def TracksideMessage;
    item def TrainData;
    item def RbcAreaEvent;
    item def RadioMessage;
    item def BrakeCommand;
    item def FailureIndication;

    // ---------------- Port definitions ----------------
    port def TrainIntegrityPort {
        out item integrity : IntegrityStatus;
    }
    port def DriverInputPort {
        out item command : DriverCommand;
    }
    port def DisplayPort {
        out item indication : FailureIndication;
    }
    port def TracksideLinkPort {
        inout item trackMessage : TracksideMessage;
    }
    port def RadioLinkPort {
        inout item radioMsg : RadioMessage;
    }
    port def RbcAreaPort {
        out item areaEvent : RbcAreaEvent;
    }
    port def BrakeCommandPort {
        out item brake : BrakeCommand;
    }

    // ---------------- Component part definitions ----------------
    part def TrainIntegrityManager {
        port integrityIn : TrainIntegrityPort;
        port driverConfirm : DriverInputPort;
        port integrityStatusOut : TrainIntegrityPort;
        port trackside : TracksideLinkPort;

        attribute trainSpeed : SpeedValue = 0 [km/h];
        attribute integrityConfirmed : Boolean;
    }

    part def TrainDataReporter {
        port confirmIn : TrainIntegrityPort;
        port rbcAreaIn : RbcAreaPort;
        port trackside : TracksideLinkPort;
    }

    part def MovementAuthorityManager {
        port trackside : TracksideLinkPort;
    }

    part def RbcTransitionManager {
        port areaOut : RbcAreaPort;
        port radioLink : RadioLinkPort;
    }

    part def RadioManager {
        attribute radioCount : Integer;
        port onboardBus : TracksideLinkPort;
        port rbcLink : TracksideLinkPort;
        port rbcTransitionCtl : RadioLinkPort;
    }

    part def FailureSupervisor {
        port trackside : TracksideLinkPort;
        port brakeCmd : BrakeCommandPort;
        port dmiOut : DisplayPort;
    }

    part def DriverInterface {
        port driverIn : DriverInputPort;
        port confirmOut : DriverInputPort;
        port failureIn : DisplayPort;
    }

    // ---------------- External part definitions ----------------
    part def ExternalTrainIntegritySystem {
        port integrityOut : TrainIntegrityPort;
    }

    part def Driver {
        port driverCmd : DriverInputPort;
    }

    part def Rbc {
        port tracksideLink : TracksideLinkPort;
    }

    part def BrakeSystem {
        port brakeIn : BrakeCommandPort;
    }

    // ---------------- System ----------------
    part def EtcsOnboard {
        part trainIntegrityManager : TrainIntegrityManager;
        part trainDataReporter : TrainDataReporter;
        part movementAuthorityManager : MovementAuthorityManager;
        part rbcTransitionManager : RbcTransitionManager;
        part radioManager : RadioManager;
        part failureSupervisor : FailureSupervisor;
        part driverInterface : DriverInterface;

        connect externalTrainIntegritySystem.integrityOut to trainIntegrityManager.integrityIn;
        connect driverInterface.confirmOut to trainIntegrityManager.driverConfirm;
        connect trainIntegrityManager.integrityStatusOut to trainDataReporter.confirmIn;
        connect rbcTransitionManager.areaOut to trainDataReporter.rbcAreaIn;
        connect trainIntegrityManager.trackside to radioManager.onboardBus;
        connect trainDataReporter.trackside to radioManager.onboardBus;
        connect movementAuthorityManager.trackside to radioManager.onboardBus;
        connect failureSupervisor.trackside to radioManager.onboardBus;
        connect rbcTransitionManager.radioLink to radioManager.rbcTransitionCtl;
        connect radioManager.rbcLink to rbc.tracksideLink;
        connect failureSupervisor.brakeCmd to brakeSystem.brakeIn;
        connect failureSupervisor.dmiOut to driverInterface.failureIn;
    }

    // ---------------- Top-level usages ----------------
    part etcsOnboard : EtcsOnboard;
    part driver : Driver;
    part rbc : Rbc;
    part brakeSystem : BrakeSystem;
    part externalTrainIntegritySystem : ExternalTrainIntegritySystem;

    // ---------------- Requirements ----------------
    requirement <'4.9.5.1'> integrityReporting {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
    }

    requirement <'4.9.5.4'> driverIntegrityConfirmation {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
        subject trainIntegrityManager : TrainIntegrityManager;
        attribute maxConfirmSpeed : SpeedValue = 0 [km/h];
        require constraint { trainIntegrityManager.trainSpeed <= maxConfirmSpeed }
    }

    requirement <'4.9.9.1'> trainDataReporting {
        doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
    }

    requirement <'4.9.10.1'> maRevocationCooperative {
        doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
    }

    requirement <'4.9.10.2'> maRevocationNewTarget {
        doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
    }

    requirement <'4.9.10.3'> newTargetAcceptanceCheck {
        doc /* The new target location shall be checked for acceptance by the on board. */
    }

    requirement <'4.9.10.4'> maRevocationRejection {
        doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
    }

    requirement <'4.9.12.1'> automaticRbcTransition {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
    }

    requirement <'4.9.12.2'> dualRadioNoPenalty {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
    }

    requirement <'4.9.12.3'> singleRadioTransition {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
    }

    requirement <'5.2.1.1'> failureImmediateBrake {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
    }

    requirement <'5.2.1.2a'> failureDisplay {
        doc /* The occurrence of a failure shall be displayed on the DMI. */
    }

    requirement <'5.2.1.2c'> restrictionReporting {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
    }

    // ---------------- Satisfaction ----------------
    satisfy integrityReporting by etcsOnboard.trainIntegrityManager;
    satisfy driverIntegrityConfirmation by etcsOnboard.trainIntegrityManager;
    satisfy trainDataReporting by etcsOnboard.trainDataReporter;
    satisfy maRevocationCooperative by etcsOnboard.movementAuthorityManager;
    satisfy maRevocationNewTarget by etcsOnboard.movementAuthorityManager;
    satisfy newTargetAcceptanceCheck by etcsOnboard.movementAuthorityManager;
    satisfy maRevocationRejection by etcsOnboard.movementAuthorityManager;
    satisfy automaticRbcTransition by etcsOnboard.rbcTransitionManager;
    satisfy dualRadioNoPenalty by etcsOnboard.radioManager;
    satisfy singleRadioTransition by etcsOnboard.rbcTransitionManager;
    satisfy failureImmediateBrake by etcsOnboard.failureSupervisor;
    satisfy failureDisplay by etcsOnboard.driverInterface;
    satisfy restrictionReporting by etcsOnboard.failureSupervisor;

    // ---------------- Verification ----------------
    verification integrityReportingTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify integrityReporting;
        }
    }

    verification driverConfirmationStationaryTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify driverIntegrityConfirmation;
        }
    }

    verification trainDataTriggerTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify trainDataReporting;
        }
    }

    verification maRevocationCooperativeTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify maRevocationCooperative;
            verify maRevocationNewTarget;
        }
    }

    verification maRevocationAcceptanceTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify newTargetAcceptanceCheck;
            verify maRevocationRejection;
        }
    }

    verification rbcTransitionTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify automaticRbcTransition;
            verify singleRadioTransition;
        }
    }

    verification dualRadioTransitionAnalysis {
        subject testSubject : EtcsOnboard;
        objective {
            verify dualRadioNoPenalty;
        }
    }

    verification failureBrakeTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify failureImmediateBrake;
        }
    }

    verification failureDisplayInspection {
        subject testSubject : EtcsOnboard;
        objective {
            verify failureDisplay;
        }
    }

    verification restrictionReportingTest {
        subject testSubject : EtcsOnboard;
        objective {
            verify restrictionReporting;
        }
    }
}
```