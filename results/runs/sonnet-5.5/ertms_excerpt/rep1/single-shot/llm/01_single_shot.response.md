```sysml
package EtcsModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TrainIntegrityInfo;
    item def TrainDataMessage;
    item def DriverConfirmation;
    item def TrainToTrackMessage;
    item def TrackToTrainMessage;
    item def BrakeCommand;
    item def FailureIndication;

    // ---------------- Ports ----------------
    port def IntegrityPort {
        out item integrity : TrainIntegrityInfo;
    }
    port def ConfirmationPort {
        out item confirmation : DriverConfirmation;
    }
    port def RadioLinkPort {
        out item upMessage : TrainToTrackMessage;
        in item downMessage : TrackToTrainMessage;
    }
    port def BrakePort {
        out item brakeCommand : BrakeCommand;
    }
    port def DisplayPort {
        out item indication : FailureIndication;
    }

    // ---------------- Structure ----------------
    part def ExternalIntegritySystem {
        port integrityOut : IntegrityPort;
    }
    part def Driver {
        port confirmOut : ConfirmationPort;
    }
    part def Dmi {
        port displayIn : ~DisplayPort;
        attribute failureDisplayed : Boolean;
    }
    part def BrakeSystem {
        port brakeIn : ~BrakePort;
    }
    part def Rbc {
        port radioLink : ~RadioLinkPort;
        attribute revocationTargetProposed : Boolean;
    }
    part def OnboardEtcs {
        port integrityIn : ~IntegrityPort;
        port confirmIn : ~ConfirmationPort;
        port radioLink : RadioLinkPort;
        port brakeOut : BrakePort;
        port displayOut : DisplayPort;
        attribute trainSpeedAtConfirmation : SpeedValue;
        attribute operationalRadios : Integer;
        attribute performancePenalty : Boolean;
        attribute safetyFailureDetected : Boolean;
        attribute brakeCommanded : Boolean;
        attribute trainStopped : Boolean;
        attribute targetAccepted : Boolean;
        attribute canStopAtNewTarget : Boolean;
        attribute newTargetRejected : Boolean;
        attribute oldTargetKept : Boolean;
        attribute restrictionTransmitted : Boolean;
    }
    part def EtcsSystem {
        part externalIntegritySystem : ExternalIntegritySystem;
        part driver : Driver;
        part onboard : OnboardEtcs;
        part dmi : Dmi;
        part brake : BrakeSystem;
        part rbc : Rbc;

        connect externalIntegritySystem.integrityOut to onboard.integrityIn;
        connect driver.confirmOut to onboard.confirmIn;
        connect onboard.radioLink to rbc.radioLink;
        connect onboard.brakeOut to brake.brakeIn;
        connect onboard.displayOut to dmi.displayIn;
    }

    part etcs : EtcsSystem;

    // ---------------- Requirements ----------------
    requirement <'4.9.5.1'> sendTrainIntegrityToTrackside {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS [M] */
    }
    requirement <'4.9.5.4'> driverConfirmsIntegrity {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. [M] */
        subject etcsOnboard : OnboardEtcs;
        attribute stationarySpeed : SpeedValue = 0 [m/s];
        require constraint { etcsOnboard.trainSpeedAtConfirmation <= stationarySpeed }
    }
    requirement <'4.9.9.1'> sendTrainData {
        doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area [M] */
    }
    requirement <'4.9.10.1'> cooperativeRevocation {
        doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. [M] */
    }
    requirement <'4.9.10.2'> revocationToNewTarget {
        doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. [M] */
    }
    requirement <'4.9.10.3'> newTargetAcceptanceCheck {
        doc /* The new target location shall be checked for acceptance by the on board. [M] */
    }
    requirement <'4.9.10.4'> rejectUnreachableTarget {
        doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. [M] */
        subject etcsOnboard : OnboardEtcs;
        require constraint { (not etcsOnboard.canStopAtNewTarget) implies (etcsOnboard.newTargetRejected and etcsOnboard.oldTargetKept) }
    }
    requirement <'4.9.12.1'> automaticRbcHandover {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. [M] */
    }
    requirement <'4.9.12.2'> noPenaltyTwoRadios {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). [M] */
        subject etcsOnboard : OnboardEtcs;
        require constraint { (etcsOnboard.operationalRadios == 2) implies (not etcsOnboard.performancePenalty) }
    }
    requirement <'4.9.12.3'> handoverOneRadio {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. [M] */
    }
    requirement <'5.2.1.1'> brakeOnSafetyFailure {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. [M] */
        subject etcsOnboard : OnboardEtcs;
        require constraint { etcsOnboard.safetyFailureDetected implies (etcsOnboard.brakeCommanded and etcsOnboard.trainStopped) }
    }
    requirement <'5.2.1.2a'> displayFailureOnDmi {
        doc /* The occurrence of a failure shall be displayed on the DMI. [M] */
    }
    requirement <'5.2.1.2c'> transmitRestrictionToRbc {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. [M] */
    }

    // ---------------- Satisfaction ----------------
    satisfy sendTrainIntegrityToTrackside by etcs.onboard;
    satisfy sendTrainIntegrityToTrackside by etcs.externalIntegritySystem;
    satisfy driverConfirmsIntegrity by etcs.driver;
    satisfy driverConfirmsIntegrity by etcs.onboard;
    satisfy driverConfirmsIntegrity by etcs.rbc;
    satisfy sendTrainData by etcs.onboard;
    satisfy sendTrainData by etcs.rbc;
    satisfy cooperativeRevocation by etcs.rbc;
    satisfy cooperativeRevocation by etcs.onboard;
    satisfy revocationToNewTarget by etcs.rbc;
    satisfy revocationToNewTarget by etcs.onboard;
    satisfy newTargetAcceptanceCheck by etcs.onboard;
    satisfy rejectUnreachableTarget by etcs.onboard;
    satisfy automaticRbcHandover by etcs.onboard;
    satisfy automaticRbcHandover by etcs.rbc;
    satisfy noPenaltyTwoRadios by etcs.onboard;
    satisfy handoverOneRadio by etcs.onboard;
    satisfy brakeOnSafetyFailure by etcs.onboard;
    satisfy brakeOnSafetyFailure by etcs.brake;
    satisfy displayFailureOnDmi by etcs.onboard;
    satisfy displayFailureOnDmi by etcs.dmi;
    satisfy transmitRestrictionToRbc by etcs.onboard;
    satisfy transmitRestrictionToRbc by etcs.rbc;

    // ---------------- Verification ----------------
    verification trainIntegrityReportingTest {
        subject testSubject : EtcsSystem;
        objective {
            verify sendTrainIntegrityToTrackside;
        }
    }
    verification driverIntegrityConfirmationTest {
        subject testSubject : EtcsSystem;
        objective {
            verify driverConfirmsIntegrity;
        }
    }
    verification trainDataTransmissionTest {
        subject testSubject : EtcsSystem;
        objective {
            verify sendTrainData;
        }
    }
    verification maRevocationTest {
        subject testSubject : EtcsSystem;
        objective {
            verify cooperativeRevocation;
            verify revocationToNewTarget;
        }
    }
    verification newTargetAcceptanceTest {
        subject testSubject : EtcsSystem;
        objective {
            verify newTargetAcceptanceCheck;
        }
    }
    verification newTargetRejectionTest {
        subject testSubject : EtcsSystem;
        objective {
            verify rejectUnreachableTarget;
        }
    }
    verification rbcHandoverTest {
        subject testSubject : EtcsSystem;
        objective {
            verify automaticRbcHandover;
        }
    }
    verification twoRadioHandoverTest {
        subject testSubject : EtcsSystem;
        objective {
            verify noPenaltyTwoRadios;
        }
    }
    verification oneRadioHandoverTest {
        subject testSubject : EtcsSystem;
        objective {
            verify handoverOneRadio;
        }
    }
    verification safetyFailureBrakeTest {
        subject testSubject : EtcsSystem;
        objective {
            verify brakeOnSafetyFailure;
        }
    }
    verification failureDisplayTest {
        subject testSubject : EtcsSystem;
        objective {
            verify displayFailureOnDmi;
        }
    }
    verification restrictionTransmissionTest {
        subject testSubject : EtcsSystem;
        objective {
            verify transmitRestrictionToRbc;
        }
    }
}
```