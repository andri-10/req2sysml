```sysml
package ETCS_FRS_Excerpt {

    private import ScalarValues::*;

    // ------------------------------------------------------------------
    // Items
    // ------------------------------------------------------------------
    item def RadioMessage;
    item def TrainIntegrityInfo;
    item def DriverConfirmation;
    item def TrainData;
    item def FailureIndication;
    item def RestrictionOfPerformance;
    item def BrakeCommand;

    item def TargetLocation {
        attribute kilometrage : Real;
    }

    // ------------------------------------------------------------------
    // Port definitions
    // ------------------------------------------------------------------
    port def RadioPort {
        in item rxMessage : RadioMessage;
        out item txMessage : RadioMessage;
    }

    port def DMIPort {
        out item failureIndication : FailureIndication;
        in item driverConfirmation : DriverConfirmation;
    }

    port def BrakePort {
        out item brakeCommand : BrakeCommand;
    }

    port def IntegrityPort {
        in item integrityInfo : TrainIntegrityInfo;
    }

    // ------------------------------------------------------------------
    // Part definitions
    // ------------------------------------------------------------------
    part def Driver;

    part def DriverMachineInterface {
        port dmiPort : DMIPort;
    }

    part def Radio {
        attribute operational : Boolean;
        port radioPort : RadioPort;
    }

    part def BrakeSystem {
        port brakePort : BrakePort;
    }

    // System outside ETCS that detects train integrity
    part def TrainIntegritySystem {
        port integrityPort : IntegrityPort;
    }

    part def MovementAuthority {
        attribute endLocation : TargetLocation;
        attribute issued : Boolean;
    }

    part def RBC {
        port radioPort : RadioPort;
        attribute restrictionReceived : Boolean;
        attribute revocationRequested : Boolean;
    }

    part def TrackSideEquipment {
        port radioPort : RadioPort;
        part rbc : RBC;
        connect radioPort to rbc.radioPort;
    }

    part def OnBoardEquipment {
        attribute failureDetected : Boolean;
        attribute safetyCompromised : Boolean;
        attribute newTargetAccepted : Boolean;

        port dmiPort : DMIPort;
        port brakePort : BrakePort;
        port integrityPort : IntegrityPort;
        port radioPort : RadioPort;

        part dmi : DriverMachineInterface;
        part primaryRadio : Radio;
        part secondaryRadio : Radio [0..1];
        part currentMA : MovementAuthority;

        connect dmiPort to dmi.dmiPort;
        connect radioPort to primaryRadio.radioPort;
    }

    part def ETCSSystem {
        part onBoard : OnBoardEquipment;
        part trackside : TrackSideEquipment;

        connect onBoard.radioPort to trackside.radioPort;
    }

    part def Train {
        attribute speed : Real;
        attribute stationary : Boolean;
        attribute canStopAtProposedTarget : Boolean;

        part driver : Driver;
        part etcs : ETCSSystem;
        part integritySystem : TrainIntegritySystem;
        part brakeSystem : BrakeSystem;

        connect integritySystem.integrityPort to etcs.onBoard.integrityPort;
        connect etcs.onBoard.brakePort to brakeSystem.brakePort;
    }

    part train : Train;

    // ------------------------------------------------------------------
    // Requirements
    // ------------------------------------------------------------------

    requirement <'4.9.5.1'> TrainIntegrityReporting {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS [M] */
        attribute priority : String = "M";
        subject onBoard : OnBoardEquipment;
    }

    requirement <'4.9.5.4'> DriverTrainIntegrityConfirmation {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. [M] */
        attribute priority : String = "M";
        subject train : Train;
        assume constraint { train.stationary == true }
    }

    requirement <'4.9.9.1'> TrainDataSending {
        doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area [M] */
        attribute priority : String = "M";
        subject onBoard : OnBoardEquipment;
    }

    requirement <'4.9.10.1'> CoOperativeMARevocation {
        doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. [M] */
        attribute priority : String = "M";
        subject etcs : ETCSSystem;
        assume constraint { etcs.onBoard.currentMA.issued == true }
    }

    requirement <'4.9.10.2'> RevocationNewTargetFromRBC {
        doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. [M] */
        attribute priority : String = "M";
        subject rbc : RBC;
    }

    requirement <'4.9.10.3'> NewTargetAcceptanceCheck {
        doc /* The new target location shall be checked for acceptance by the on board. [M] */
        attribute priority : String = "M";
        subject onBoard : OnBoardEquipment;
    }

    requirement <'4.9.10.4'> RevocationRejectionIfCannotStop {
        doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. [M] */
        attribute priority : String = "M";
        subject train : Train;
        assume constraint { train.canStopAtProposedTarget == false }
    }

    requirement <'4.9.12.1'> AutomaticRBCHandover {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. [M] */
        attribute priority : String = "M";
        subject etcs : ETCSSystem;
    }

    requirement <'4.9.12.2'> HandoverNoPenaltyTwoRadios {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). [M] */
        attribute priority : String = "M";
        subject onBoard : OnBoardEquipment;
        assume constraint { onBoard.primaryRadio.operational and onBoard.secondaryRadio.operational }
    }

    requirement <'4.9.12.3'> HandoverWithOneRadio {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. [M] */
        attribute priority : String = "M";
        subject onBoard : OnBoardEquipment;
        assume constraint { onBoard.primaryRadio.operational }
    }

    requirement <'5.2.1.1'> TrainborneFailureSafeBraking {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. [M] */
        attribute priority : String = "M";
        subject onBoard : OnBoardEquipment;
        assume constraint { onBoard.failureDetected and onBoard.safetyCompromised }
        require constraint { onBoard.failureDetected }
    }

    requirement <'5.2.1.2a'> FailureIndicationOnDMI {
        doc /* The occurrence of a failure shall be displayed on the DMI. [M] */
        attribute priority : String = "M";
        subject dmi : DriverMachineInterface;
    }

    requirement <'5.2.1.2c'> FailureRestrictionReportedToRBC {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. [M] */
        attribute priority : String = "M";
        subject rbc : RBC;
        assume constraint { train.etcs.onBoard.failureDetected }
    }

    // ------------------------------------------------------------------
    // Satisfaction relationships
    // ------------------------------------------------------------------
    satisfy TrainIntegrityReporting by train.etcs.onBoard;
    satisfy DriverTrainIntegrityConfirmation by train.etcs.onBoard.dmi;
    satisfy TrainDataSending by train.etcs.onBoard;
    satisfy CoOperativeMARevocation by train.etcs;
    satisfy RevocationNewTargetFromRBC by train.etcs.trackside.rbc;
    satisfy NewTargetAcceptanceCheck by train.etcs.onBoard;
    satisfy RevocationRejectionIfCannotStop by train.etcs.onBoard;
    satisfy AutomaticRBCHandover by train.etcs;
    satisfy HandoverNoPenaltyTwoRadios by train.etcs.onBoard;
    satisfy HandoverWithOneRadio by train.etcs.onBoard;
    satisfy TrainborneFailureSafeBraking by train.etcs.onBoard;
    satisfy FailureIndicationOnDMI by train.etcs.onBoard.dmi;
    satisfy FailureRestrictionReportedToRBC by train.etcs.trackside.rbc;

    // ------------------------------------------------------------------
    // Verification cases (one per requirement)
    // ------------------------------------------------------------------
    verification VC_4_9_5_1 {
        subject sut : Train;
        objective { verify TrainIntegrityReporting; }
    }

    verification VC_4_9_5_4 {
        subject sut : Train;
        objective { verify DriverTrainIntegrityConfirmation; }
    }

    verification VC_4_9_9_1 {
        subject sut : Train;
        objective { verify TrainDataSending; }
    }

    verification VC_4_9_10_1 {
        subject sut : Train;
        objective { verify CoOperativeMARevocation; }
    }

    verification VC_4_9_10_2 {
        subject sut : Train;
        objective { verify RevocationNewTargetFromRBC; }
    }

    verification VC_4_9_10_3 {
        subject sut : Train;
        objective { verify NewTargetAcceptanceCheck; }
    }

    verification VC_4_9_10_4 {
        subject sut : Train;
        objective { verify RevocationRejectionIfCannotStop; }
    }

    verification VC_4_9_12_1 {
        subject sut : Train;
        objective { verify AutomaticRBCHandover; }
    }

    verification VC_4_9_12_2 {
        subject sut : Train;
        objective { verify HandoverNoPenaltyTwoRadios; }
    }

    verification VC_4_9_12_3 {
        subject sut : Train;
        objective { verify HandoverWithOneRadio; }
    }

    verification VC_5_2_1_1 {
        subject sut : Train;
        objective { verify TrainborneFailureSafeBraking; }
    }

    verification VC_5_2_1_2a {
        subject sut : Train;
        objective { verify FailureIndicationOnDMI; }
    }

    verification VC_5_2_1_2c {
        subject sut : Train;
        objective { verify FailureRestrictionReportedToRBC; }
    }
}
```