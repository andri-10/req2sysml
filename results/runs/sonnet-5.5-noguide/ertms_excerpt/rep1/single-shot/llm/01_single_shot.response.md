```sysml
package ETCS_FRS_Model {
    import ScalarValues::*;

    // ---------- Basic types ----------
    attribute def Location :> Real;

    enum def RadioState {
        enum operational;
        enum failed;
    }

    enum def FailureSeverity {
        enum nonSafety;
        enum safetyCritical;
    }

    // ---------- Items exchanged ----------
    item def TrainIntegrityInfo {
        attribute confirmed : Boolean;
        attribute detectedByExternalSystem : Boolean;
    }
    item def TrainData;
    item def RevocationRequest {
        attribute proposedTarget : Location;
    }
    item def RevocationResponse {
        attribute accepted : Boolean;
    }
    item def HandoverMessage;
    item def FailureReport {
        attribute severity : FailureSeverity;
    }
    item def PerformanceRestriction;
    item def BrakeCommand;
    item def FailureDisplay;
    item def IntegrityConfirmation;

    // ---------- Port definitions ----------
    port def RadioLinkPort {
        out item integrity : TrainIntegrityInfo;
        out item trainData : TrainData;
        out item revocationResponse : RevocationResponse;
        out item restriction : PerformanceRestriction;
        out item handoverAck : HandoverMessage;
        in item revocationRequest : RevocationRequest;
        in item handoverCommand : HandoverMessage;
    }
    port def DmiPort {
        out item failureDisplay : FailureDisplay;
        in item driverConfirmation : IntegrityConfirmation;
    }
    port def BrakePort {
        out item brakeCommand : BrakeCommand;
    }
    port def ExternalIntegrityPort {
        in item externalIntegrity : TrainIntegrityInfo;
    }

    // ---------- Constraint definitions ----------
    constraint def ManualConfirmationRequiresStandstill {
        in attribute trainSpeed : Real;
        in attribute confirmationRequested : Boolean;
        confirmationRequested implies trainSpeed == 0.0
    }
    constraint def RejectKeepsOldTarget {
        in attribute canStopAtNewTarget : Boolean;
        in attribute oldTarget : Location;
        in attribute activeTarget : Location;
        not canStopAtNewTarget implies activeTarget == oldTarget
    }
    constraint def SafetyFailureCommandsBrake {
        in attribute safetyCompromised : Boolean;
        in attribute brakeCommanded : Boolean;
        safetyCompromised implies brakeCommanded
    }
    constraint def NoPenaltyWithTwoRadios {
        in attribute operationalRadios : Integer;
        in attribute performancePenalty : Boolean;
        operationalRadios >= 2 implies not performancePenalty
    }

    // ---------- Part definitions ----------
    part def Driver;

    part def Radio {
        attribute state : RadioState;
    }

    part def OnBoardETCS {
        attribute trainSpeed : Real;
        attribute confirmationRequested : Boolean;
        attribute operationalRadios : Integer;
        attribute performancePenalty : Boolean;
        attribute safetyCompromised : Boolean;
        attribute brakeCommanded : Boolean;
        attribute canStopAtNewTarget : Boolean;
        attribute oldTarget : Location;
        attribute activeTarget : Location;

        port trackLink : RadioLinkPort;
        port dmiPort : DmiPort;
        port brakePort : BrakePort;
        port extIntegrityPort : ExternalIntegrityPort;

        part radios : Radio [1..2];

        constraint standstillRule : ManualConfirmationRequiresStandstill {
            in attribute :>> trainSpeed = OnBoardETCS::trainSpeed;
            in attribute :>> confirmationRequested = OnBoardETCS::confirmationRequested;
        }
        constraint keepOldTargetRule : RejectKeepsOldTarget {
            in attribute :>> canStopAtNewTarget = OnBoardETCS::canStopAtNewTarget;
            in attribute :>> oldTarget = OnBoardETCS::oldTarget;
            in attribute :>> activeTarget = OnBoardETCS::activeTarget;
        }
        constraint brakeRule : SafetyFailureCommandsBrake {
            in attribute :>> safetyCompromised = OnBoardETCS::safetyCompromised;
            in attribute :>> brakeCommanded = OnBoardETCS::brakeCommanded;
        }
        constraint radioRule : NoPenaltyWithTwoRadios {
            in attribute :>> operationalRadios = OnBoardETCS::operationalRadios;
            in attribute :>> performancePenalty = OnBoardETCS::performancePenalty;
        }
    }

    part def RadioBlockCentre {
        attribute areaId : Integer;
        port trainLink : ~RadioLinkPort;
    }

    part def TracksideEquipment {
        port trainLink : ~RadioLinkPort;
        part rbc : RadioBlockCentre;
    }

    part def DriverMachineInterface {
        port evcPort : ~DmiPort;
    }

    part def BrakeInterface {
        port evcPort : ~BrakePort;
    }

    part def ExternalIntegritySystem {
        port evcPort : ~ExternalIntegrityPort;
    }

    part def ETCSSystem {
        part onBoard : OnBoardETCS;
        part trackside : TracksideEquipment;
        part dmi : DriverMachineInterface;
        part brake : BrakeInterface;
        part externalIntegrity : ExternalIntegritySystem;
        part driver : Driver;

        connect onBoard.trackLink to trackside.trainLink;
        connect onBoard.dmiPort to dmi.evcPort;
        connect onBoard.brakePort to brake.evcPort;
        connect onBoard.extIntegrityPort to externalIntegrity.evcPort;
    }

    part etcs : ETCSSystem;

    // ---------- Requirements ----------
    package Requirements {

        // Train integrity
        requirement <'4.9.5.1'> integrityInfoToTrackside {
            doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS [M] */
        }
        requirement <'4.9.5.4'> manualIntegrityConfirmation {
            doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. [M] */
        }

        // Train data
        requirement <'4.9.9.1'> sendTrainData {
            doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area [M] */
        }

        // Co-operative revocation of MA
        requirement <'4.9.10.1'> cooperativeRevocation {
            doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. [M] */
        }
        requirement <'4.9.10.2'> revocationToNewTarget {
            doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. [M] */
        }
        requirement <'4.9.10.3'> newTargetAcceptanceCheck {
            doc /* The new target location shall be checked for acceptance by the on board. [M] */
        }
        requirement <'4.9.10.4'> rejectKeepOldTarget {
            doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. [M] */
        }

        // RBC/RBC handover
        requirement <'4.9.12.1'> automaticRbcHandover {
            doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. [M] */
        }
        requirement <'4.9.12.2'> twoRadiosNoPenalty {
            doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). [M] */
        }
        requirement <'4.9.12.3'> oneRadioHandoverPossible {
            doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. [M] */
        }

        // Failures of trainborne equipment
        requirement <'5.2.1.1'> safetyFailureBrake {
            doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. [M] */
        }
        requirement <'5.2.1.2a'> failureDisplayedOnDmi {
            doc /* The occurrence of a failure shall be displayed on the DMI. [M] */
        }
        requirement <'5.2.1.2c'> restrictionToRbc {
            doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. [M] */
        }
    }

    // ---------- Satisfaction ----------
    satisfy Requirements::integrityInfoToTrackside by etcs.onBoard;
    satisfy Requirements::manualIntegrityConfirmation by etcs.onBoard;
    satisfy Requirements::sendTrainData by etcs.onBoard;
    satisfy Requirements::cooperativeRevocation by etcs.onBoard;
    satisfy Requirements::revocationToNewTarget by etcs.trackside;
    satisfy Requirements::newTargetAcceptanceCheck by etcs.onBoard;
    satisfy Requirements::rejectKeepOldTarget by etcs.onBoard;
    satisfy Requirements::automaticRbcHandover by etcs.onBoard;
    satisfy Requirements::twoRadiosNoPenalty by etcs.onBoard;
    satisfy Requirements::oneRadioHandoverPossible by etcs.onBoard;
    satisfy Requirements::safetyFailureBrake by etcs.onBoard;
    satisfy Requirements::failureDisplayedOnDmi by etcs.onBoard;
    satisfy Requirements::restrictionToRbc by etcs.onBoard;

    // ---------- Verification cases ----------
    package Verification {
        verification def VerifyIntegrityInfoToTrackside {
            subject sut : ETCSSystem;
            objective { verify Requirements::integrityInfoToTrackside; }
        }
        verification def VerifyManualIntegrityConfirmation {
            subject sut : ETCSSystem;
            objective { verify Requirements::manualIntegrityConfirmation; }
        }
        verification def VerifySendTrainData {
            subject sut : ETCSSystem;
            objective { verify Requirements::sendTrainData; }
        }
        verification def VerifyCooperativeRevocation {
            subject sut : ETCSSystem;
            objective { verify Requirements::cooperativeRevocation; }
        }
        verification def VerifyRevocationToNewTarget {
            subject sut : ETCSSystem;
            objective { verify Requirements::revocationToNewTarget; }
        }
        verification def VerifyNewTargetAcceptanceCheck {
            subject sut : ETCSSystem;
            objective { verify Requirements::newTargetAcceptanceCheck; }
        }
        verification def VerifyRejectKeepOldTarget {
            subject sut : ETCSSystem;
            objective { verify Requirements::rejectKeepOldTarget; }
        }
        verification def VerifyAutomaticRbcHandover {
            subject sut : ETCSSystem;
            objective { verify Requirements::automaticRbcHandover; }
        }
        verification def VerifyTwoRadiosNoPenalty {
            subject sut : ETCSSystem;
            objective { verify Requirements::twoRadiosNoPenalty; }
        }
        verification def VerifyOneRadioHandoverPossible {
            subject sut : ETCSSystem;
            objective { verify Requirements::oneRadioHandoverPossible; }
        }
        verification def VerifySafetyFailureBrake {
            subject sut : ETCSSystem;
            objective { verify Requirements::safetyFailureBrake; }
        }
        verification def VerifyFailureDisplayedOnDmi {
            subject sut : ETCSSystem;
            objective { verify Requirements::failureDisplayedOnDmi; }
        }
        verification def VerifyRestrictionToRbc {
            subject sut : ETCSSystem;
            objective { verify Requirements::restrictionToRbc; }
        }
    }
}
```