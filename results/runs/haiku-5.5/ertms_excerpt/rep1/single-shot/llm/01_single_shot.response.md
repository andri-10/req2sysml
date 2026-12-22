```sysml
package ErtmsEtcsModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TrainIntegrityInfo;
    item def TrainData;
    item def TargetLocation;
    item def MovementAuthority;
    item def RevocationRequest;
    item def TargetDecision;
    item def FailureIndication;
    item def DriverConfirmation;
    item def BrakeCommand;

    port def RbcLinkPort {
        out item trainIntegrity : TrainIntegrityInfo;
        out item trainData : TrainData;
        out item targetDecision : TargetDecision;
        in item movementAuthority : MovementAuthority;
        in item revocation : RevocationRequest;
        in item proposedTarget : TargetLocation;
    }
    port def ExternalIntegrityPort {
        out item integritySignal : TrainIntegrityInfo;
    }
    port def DmiPort {
        out item failureIndication : FailureIndication;
        in item driverConfirmation : DriverConfirmation;
    }
    port def BrakePort {
        out item brakeCommand : BrakeCommand;
    }

    // ---------------- Structure ----------------
    part def Rbc {
        port link : ~RbcLinkPort;
    }
    part def ExternalTrainIntegritySystem {
        port integrityOutput : ExternalIntegrityPort;
    }
    part def DriverMachineInterface {
        port link : ~DmiPort;
    }
    part def BrakeSystem {
        port command : ~BrakePort;
    }
    part def OnboardEquipment {
        port rbcLink : RbcLinkPort;
        port dmiLink : DmiPort;
        port brakeLink : BrakePort;
        port integrityInput : ~ExternalIntegrityPort;
        attribute operationalRadios : Integer;
    }
    part def EtcsSystem {
        part rbc : Rbc;
        part onboard : OnboardEquipment;
        part dmi : DriverMachineInterface;
        part brakeSystem : BrakeSystem;
        part externalIntegrity : ExternalTrainIntegritySystem;

        connect rbc.link to onboard.rbcLink;
        connect onboard.dmiLink to dmi.link;
        connect onboard.brakeLink to brakeSystem.command;
        connect externalIntegrity.integrityOutput to onboard.integrityInput;
    }

    part etcsSystem : EtcsSystem;

    // ---------------- Requirements ----------------
    requirement <'4.9.5.1'> trainIntegrityReporting {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
    }
    requirement <'4.9.5.4'> trainIntegrityConfirmation {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
    }
    requirement <'4.9.9.1'> trainDataSending {
        doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
    }
    requirement <'4.9.10.1'> maRevocation {
        doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
    }
    requirement <'4.9.10.2'> revocationNewTarget {
        doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
    }
    requirement <'4.9.10.3'> newTargetAcceptanceCheck {
        doc /* The new target location shall be checked for acceptance by the on board. */
    }
    requirement <'4.9.10.4'> targetRejection {
        doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
    }
    requirement <'4.9.12.1'> automaticRbcHandover {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
    }
    requirement <'4.9.12.2'> handoverWithTwoRadios {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
    }
    requirement <'4.9.12.3'> handoverWithOneRadio {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
    }
    requirement <'5.2.1.1'> trainborneFailureBraking {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
    }
    requirement <'5.2.1.2a'> failureDisplayOnDmi {
        doc /* The occurrence of a failure shall be displayed on the DMI. */
    }
    requirement <'5.2.1.2c'> failureRestrictionToRbc {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
    }

    // ---------------- Satisfaction ----------------
    satisfy trainIntegrityReporting by etcsSystem.onboard;
    satisfy trainIntegrityReporting by etcsSystem.externalIntegrity;
    satisfy trainIntegrityConfirmation by etcsSystem.dmi;
    satisfy trainIntegrityConfirmation by etcsSystem.onboard;
    satisfy trainDataSending by etcsSystem.onboard;
    satisfy trainDataSending by etcsSystem.rbc;
    satisfy maRevocation by etcsSystem.rbc;
    satisfy maRevocation by etcsSystem.onboard;
    satisfy revocationNewTarget by etcsSystem.rbc;
    satisfy revocationNewTarget by etcsSystem.onboard;
    satisfy newTargetAcceptanceCheck by etcsSystem.onboard;
    satisfy targetRejection by etcsSystem.onboard;
    satisfy automaticRbcHandover by etcsSystem.rbc;
    satisfy automaticRbcHandover by etcsSystem.onboard;
    satisfy handoverWithTwoRadios by etcsSystem.onboard;
    satisfy handoverWithOneRadio by etcsSystem.onboard;
    satisfy trainborneFailureBraking by etcsSystem.onboard;
    satisfy trainborneFailureBraking by etcsSystem.brakeSystem;
    satisfy failureDisplayOnDmi by etcsSystem.dmi;
    satisfy failureRestrictionToRbc by etcsSystem.onboard;
    satisfy failureRestrictionToRbc by etcsSystem.rbc;

    // ---------------- Verification ----------------
    verification trainIntegrityTest {
        subject testSubject : EtcsSystem;
        objective {
            verify trainIntegrityReporting;
            verify trainIntegrityConfirmation;
        }
    }
    verification trainDataTest {
        subject testSubject : EtcsSystem;
        objective {
            verify trainDataSending;
        }
    }
    verification maRevocationTest {
        subject testSubject : EtcsSystem;
        objective {
            verify maRevocation;
            verify revocationNewTarget;
            verify newTargetAcceptanceCheck;
            verify targetRejection;
        }
    }
    verification rbcHandoverTest {
        subject testSubject : EtcsSystem;
        objective {
            verify automaticRbcHandover;
            verify handoverWithTwoRadios;
            verify handoverWithOneRadio;
        }
    }
    verification trainborneFailureTest {
        subject testSubject : EtcsSystem;
        objective {
            verify trainborneFailureBraking;
            verify failureDisplayOnDmi;
            verify failureRestrictionToRbc;
        }
    }
}
```