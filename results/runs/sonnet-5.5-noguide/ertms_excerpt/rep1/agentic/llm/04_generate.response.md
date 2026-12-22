```sysml
package EtcsRbcSupervisionSystem {

    // ===== Items =====
    item def TrainIntegrityStatus;
    item def DriverInput;
    item def DisplayInfo;
    item def FailureIndication;
    item def OnboardToTracksideMessage;
    item def TracksideToOnboardMessage;
    item def EmergencyBrakeCommand;
    item def HandoverMessage;

    // ===== Port definitions =====
    port def IntegrityPort {
        out item integrityStatus : TrainIntegrityStatus;
    }
    port def DmiPort {
        inout item driverInput : DriverInput;
        inout item displayInfo : DisplayInfo;
        inout item failureIndication : FailureIndication;
    }
    port def DriverInterfacePort {
        inout item driverInput : DriverInput;
        inout item displayInfo : DisplayInfo;
    }
    port def RadioMessagePort {
        inout item onboardToTrackside : OnboardToTracksideMessage;
        inout item tracksideToOnboard : TracksideToOnboardMessage;
    }
    port def RadioLinkPort {
        inout item onboardToTrackside : OnboardToTracksideMessage;
        inout item tracksideToOnboard : TracksideToOnboardMessage;
    }
    port def BrakeCommandPort {
        out item brakeCommand : EmergencyBrakeCommand;
    }
    port def RbcHandoverPort {
        inout item handoverMessage : HandoverMessage;
    }

    // ===== Interface definitions =====
    interface def IntegrityInterface {
        end supplier : IntegrityPort;
        end consumer : ~IntegrityPort;
    }
    interface def DmiInterface {
        end supervisorEnd : DmiPort;
        end dmiEnd : ~DmiPort;
    }
    interface def DriverInterface {
        end driverEnd : DriverInterfacePort;
        end dmiEnd : ~DriverInterfacePort;
    }
    interface def RadioMessageInterface {
        end supervisorEnd : RadioMessagePort;
        end radioEnd : ~RadioMessagePort;
    }
    interface def RadioLinkInterface {
        end onboardEnd : RadioLinkPort;
        end tracksideEnd : ~RadioLinkPort;
    }
    interface def BrakeCommandInterface {
        end commandSource : BrakeCommandPort;
        end commandSink : ~BrakeCommandPort;
    }
    interface def RbcHandoverInterface {
        end rbcEnd : RbcHandoverPort;
        end neighbourEnd : ~RbcHandoverPort;
    }

    // ===== Part definitions =====
    part def OnboardSupervisor {
        port integrityIn : ~IntegrityPort;
        port dmiPort : DmiPort;
        port radioPort : RadioMessagePort;
        port brakePort : BrakeCommandPort;
        attribute trainStationary : ScalarValues::Boolean;
        attribute canStopAtProposedTarget : ScalarValues::Boolean;
        attribute operationalRadioCount : ScalarValues::Integer;
    }
    part def TrainIntegrityInterface {
        port externalIntegrityIn : ~IntegrityPort;
        port integrityOut : IntegrityPort;
    }
    part def OnboardRadioUnit {
        port supervisorPort : ~RadioMessagePort;
        port trackPort : RadioLinkPort;
        attribute numberOfRadios : ScalarValues::Integer;
    }
    part def DmiUnit {
        port supervisorPort : ~DmiPort;
        port driverPort : DriverInterfacePort;
    }
    part def BrakeInterfaceUnit {
        port commandIn : ~BrakeCommandPort;
        port trainBrakeOut : BrakeCommandPort;
    }
    part def RbcServer {
        port radioLink : ~RadioLinkPort;
        port neighbourRbcPort : RbcHandoverPort;
    }
    part def Driver {
        port dmiPort : ~DriverInterfacePort;
    }
    part def ExternalIntegritySystem {
        port integrityOut : IntegrityPort;
    }
    part def TrainBrakeSystem {
        port brakeIn : ~BrakeCommandPort;
    }
    part def NeighbourRbc {
        port handoverPort : ~RbcHandoverPort;
    }

    // ===== Requirements =====
    requirement <'4.9.5.1'> externalIntegritySending {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
    }
    requirement <'4.9.5.4'> manualIntegrityConfirmation {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
        attribute trainStationary : ScalarValues::Boolean;
        require constraint { trainStationary == true }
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
        attribute canStopAtProposedTarget : ScalarValues::Boolean;
    }
    requirement <'4.9.12.1'> automaticRbcTransition {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
    }
    requirement <'4.9.12.2'> noPenaltyTwoRadios {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
        attribute operationalRadioCount : ScalarValues::Integer;
    }
    requirement <'4.9.12.3'> possiblePenaltyOneRadio {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
        attribute operationalRadioCount : ScalarValues::Integer;
    }
    requirement <'5.2.1.1'> failureBrakeReaction {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
    }
    requirement <'5.2.1.2a'> failureDisplay {
        doc /* The occurrence of a failure shall be displayed on the DMI. */
    }
    requirement <'5.2.1.2c'> performanceRestrictionReport {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
    }

    // ===== System =====
    part etcsRbcSupervisionSystem {
        part onboardSupervisor : OnboardSupervisor;
        part trainIntegrityInterface : TrainIntegrityInterface;
        part onboardRadioUnit : OnboardRadioUnit;
        part dmiUnit : DmiUnit;
        part brakeInterface : BrakeInterfaceUnit;
        part rbcServer : RbcServer;

        // External actors
        part driver : Driver;
        part externalIntegritySystem : ExternalIntegritySystem;
        part trainBrakeSystem : TrainBrakeSystem;
        part neighbourRbc : NeighbourRbc;

        // Connections
        interface externalIntegrityToInterface : IntegrityInterface
            connect supplier ::> externalIntegritySystem.integrityOut
            to consumer ::> trainIntegrityInterface.externalIntegrityIn;
        interface integrityToSupervisor : IntegrityInterface
            connect supplier ::> trainIntegrityInterface.integrityOut
            to consumer ::> onboardSupervisor.integrityIn;
        interface supervisorToDmi : DmiInterface
            connect supervisorEnd ::> onboardSupervisor.dmiPort
            to dmiEnd ::> dmiUnit.supervisorPort;
        interface driverToDmi : DriverInterface
            connect driverEnd ::> driver.dmiPort
            to dmiEnd ::> dmiUnit.driverPort;
        interface supervisorToRadio : RadioMessageInterface
            connect supervisorEnd ::> onboardSupervisor.radioPort
            to radioEnd ::> onboardRadioUnit.supervisorPort;
        interface radioToRbc : RadioLinkInterface
            connect onboardEnd ::> onboardRadioUnit.trackPort
            to tracksideEnd ::> rbcServer.radioLink;
        interface supervisorToBrakeInterface : BrakeCommandInterface
            connect commandSource ::> onboardSupervisor.brakePort
            to commandSink ::> brakeInterface.commandIn;
        interface brakeInterfaceToTrainBrake : BrakeCommandInterface
            connect commandSource ::> brakeInterface.trainBrakeOut
            to commandSink ::> trainBrakeSystem.brakeIn;
        interface rbcToNeighbourRbc : RbcHandoverInterface
            connect rbcEnd ::> rbcServer.neighbourRbcPort
            to neighbourEnd ::> neighbourRbc.handoverPort;
    }

    // ===== Allocations =====
    satisfy <'4.9.5.1'> by etcsRbcSupervisionSystem.trainIntegrityInterface;
    satisfy <'4.9.5.4'> by etcsRbcSupervisionSystem.onboardSupervisor;
    satisfy <'4.9.9.1'> by etcsRbcSupervisionSystem.onboardSupervisor;
    satisfy <'4.9.10.1'> by etcsRbcSupervisionSystem.rbcServer;
    satisfy <'4.9.10.2'> by etcsRbcSupervisionSystem.rbcServer;
    satisfy <'4.9.10.3'> by etcsRbcSupervisionSystem.onboardSupervisor;
    satisfy <'4.9.10.4'> by etcsRbcSupervisionSystem.onboardSupervisor;
    satisfy <'4.9.12.1'> by etcsRbcSupervisionSystem.rbcServer;
    satisfy <'4.9.12.2'> by etcsRbcSupervisionSystem.onboardRadioUnit;
    satisfy <'4.9.12.3'> by etcsRbcSupervisionSystem.onboardRadioUnit;
    satisfy <'5.2.1.1'> by etcsRbcSupervisionSystem.onboardSupervisor;
    satisfy <'5.2.1.2a'> by etcsRbcSupervisionSystem.dmiUnit;
    satisfy <'5.2.1.2c'> by etcsRbcSupervisionSystem.onboardSupervisor;

    // ===== Verification =====
    verification def externalIntegrityForwardingTest {
        doc /* Inject external integrity status and verify it reaches the RBC. Method: test */
        subject sut : OnboardSupervisor;
        objective { verify <'4.9.5.1'>; }
    }
    verification def manualIntegrityConfirmationTest {
        doc /* Confirm integrity at standstill (accepted) and while moving (rejected). Method: test */
        subject sut : OnboardSupervisor;
        objective { verify <'4.9.5.4'>; }
    }
    verification def trainDataSendingTest {
        doc /* Verify train data sent after driver confirmation and upon RBC area entry. Method: test */
        subject sut : OnboardSupervisor;
        objective { verify <'4.9.9.1'>; }
    }
    verification def maRevocationTest {
        doc /* RBC proposes new target; verify acceptance when stoppable and rejection with old target retained otherwise. Method: test */
        subject sut : OnboardSupervisor;
        objective {
            verify <'4.9.10.1'>;
            verify <'4.9.10.2'>;
            verify <'4.9.10.3'>;
            verify <'4.9.10.4'>;
        }
    }
    verification def rbcHandoverTest {
        doc /* Cross an RBC boundary and verify no driver intervention. Method: demonstration */
        subject sut : RbcServer;
        objective { verify <'4.9.12.1'>; }
    }
    verification def handoverPerformanceAnalysis {
        doc /* Analyse spacing/speed impact of handover with two radios versus one radio. Method: analysis */
        subject sut : OnboardRadioUnit;
        objective {
            verify <'4.9.12.2'>;
            verify <'4.9.12.3'>;
        }
    }
    verification def failureBrakeTest {
        doc /* Inject safety-relevant failure and verify immediate brake command and stop. Method: test */
        subject sut : OnboardSupervisor;
        objective { verify <'5.2.1.1'>; }
    }
    verification def failureDisplayTest {
        doc /* Inject failure and verify DMI indication. Method: test */
        subject sut : DmiUnit;
        objective { verify <'5.2.1.2a'>; }
    }
    verification def performanceRestrictionReportTest {
        doc /* Inject degraded-performance failure and verify report to the RBC. Method: test */
        subject sut : OnboardSupervisor;
        objective { verify <'5.2.1.2c'>; }
    }
}
```