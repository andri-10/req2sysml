```sysml
package EtcsOnboardEquipmentModel {

    // ---------------------------------------------------------------
    // Items
    // ---------------------------------------------------------------
    item def TrainIntegrityStatus;
    item def DriverConfirmation;
    item def TrainSpeed;
    item def TrainData;
    item def HandoverEvent;
    item def MovementAuthority;
    item def TargetLocation;
    item def BrakingEstimate;
    item def BrakeCommand;
    item def PerformanceRestriction;
    item def HandoverCommand;
    item def RadioChannelState;
    item def DisplayMessage;

    // ---------------------------------------------------------------
    // Port definitions (direction is given on port usages)
    // ---------------------------------------------------------------
    port def TrainIntegrityPort {
        ref item integrityStatus : TrainIntegrityStatus;
    }

    port def DmiPort {
        ref item driverConfirmation : DriverConfirmation;
        ref item displayMessage : DisplayMessage;
    }

    port def HandoverEventPort {
        ref item handoverEvent : HandoverEvent;
    }

    port def RadioLinkPort {
        ref item integrityStatus : TrainIntegrityStatus;
        ref item trainData : TrainData;
        ref item performanceRestriction : PerformanceRestriction;
        ref item movementAuthority : MovementAuthority;
        ref item targetLocation : TargetLocation;
        ref item handoverCommand : HandoverCommand;
    }

    port def RadioControlPort {
        ref item radioChannelState : RadioChannelState;
    }

    port def SpeedPort {
        ref item trainSpeed : TrainSpeed;
    }

    port def BrakeCommandPort {
        ref item brakeCommand : BrakeCommand;
        ref item brakingEstimate : BrakingEstimate;
    }

    // ---------------------------------------------------------------
    // Interface definition (trackside air interface)
    // ---------------------------------------------------------------
    interface def RbcRadioInterface {
        end port onboardEnd : RadioLinkPort;
        end port tracksideEnd : RadioLinkPort;
    }

    // ---------------------------------------------------------------
    // Internal ETCS on-board components
    // ---------------------------------------------------------------
    part def TrainIntegrityManager {
        attribute integrityConfirmed : ScalarValues::Boolean;
        attribute stationarySpeedThreshold : ScalarValues::Real = 0; // km/h
        attribute trainSpeed : ScalarValues::Real; // km/h

        in port integrityIn : TrainIntegrityPort;
        in port driverConfirmIn : DmiPort;
        in port speedIn : SpeedPort;
        out port integrityOut : RadioLinkPort;
    }

    part def TrainDataReporter {
        in port driverConfirmIn : DmiPort;
        in port handoverEventIn : HandoverEventPort;
        out port trainDataOut : RadioLinkPort;
    }

    part def MovementAuthorityManager {
        attribute targetLocationAccepted : ScalarValues::Boolean;
        item activeTargetLocation : TargetLocation;

        in port maIn : RadioLinkPort;
        out port maOut : RadioLinkPort;
        in port brakingEstimateIn : BrakeCommandPort;
        in port speedIn : SpeedPort;
    }

    part def RbcHandoverController {
        in port handoverCommandIn : RadioLinkPort;
        out port handoverEventOut : HandoverEventPort;
        out port radioSelectOut : RadioControlPort;
    }

    part def RadioChannelManager {
        attribute operationalRadioCount : ScalarValues::Integer;

        in port uplinkIn : RadioLinkPort;
        out port downlinkOut : RadioLinkPort;
        in port radioControl : RadioControlPort;
        inout port rbcLink : RadioLinkPort;
    }

    part def TrainSupervisionFailureMonitor {
        attribute emergencyBrakeCommanded : ScalarValues::Boolean;

        out port brakeCmdOut : BrakeCommandPort;
        out port failureDisplayOut : DmiPort;
        out port restrictionOut : RadioLinkPort;
    }

    part def DriverMachineInterface {
        inout port driverIo : DmiPort;
        in port displayIn : DmiPort;
        out port confirmOut : DmiPort;
    }

    // ---------------------------------------------------------------
    // System: ETCS on-board equipment (internal architecture)
    // ---------------------------------------------------------------
    part def EtcsOnboardEquipment {
        part trainIntegrityManager : TrainIntegrityManager;
        part trainDataReporter : TrainDataReporter;
        part movementAuthorityManager : MovementAuthorityManager;
        part rbcHandoverController : RbcHandoverController;
        part radioChannelManager : RadioChannelManager;
        part trainSupervisionFailureMonitor : TrainSupervisionFailureMonitor;
        part driverMachineInterface : DriverMachineInterface;

        connect driverMachineInterface.confirmOut to trainIntegrityManager.driverConfirmIn;
        connect driverMachineInterface.confirmOut to trainDataReporter.driverConfirmIn;
        connect trainIntegrityManager.integrityOut to radioChannelManager.uplinkIn;
        connect trainDataReporter.trainDataOut to radioChannelManager.uplinkIn;
        connect trainSupervisionFailureMonitor.restrictionOut to radioChannelManager.uplinkIn;
        connect movementAuthorityManager.maOut to radioChannelManager.uplinkIn;
        connect radioChannelManager.downlinkOut to movementAuthorityManager.maIn;
        connect radioChannelManager.downlinkOut to rbcHandoverController.handoverCommandIn;
        connect rbcHandoverController.radioSelectOut to radioChannelManager.radioControl;
        connect rbcHandoverController.handoverEventOut to trainDataReporter.handoverEventIn;
        connect trainSupervisionFailureMonitor.failureDisplayOut to driverMachineInterface.displayIn;
    }

    // ---------------------------------------------------------------
    // External actors and systems (outside the ETCS on-board boundary)
    // ---------------------------------------------------------------
    part def TrainIntegrityDetectionSystem {
        out port integrityOut : TrainIntegrityPort;
    }

    part def SpeedSensor {
        out port speedOut : SpeedPort;
    }

    part def BrakeSystem {
        inout port brakeLink : BrakeCommandPort;
    }

    part def Driver {
        inout port cabIo : DmiPort;
    }

    part def RbcTrackside {
        inout port rbcLink : RadioLinkPort;
    }

    // ---------------------------------------------------------------
    // Context: on-board equipment with its environment
    // ---------------------------------------------------------------
    part def EtcsOnboardContext {
        part etcsOnboardEquipment : EtcsOnboardEquipment;
        part trainIntegrityDetectionSystem : TrainIntegrityDetectionSystem;
        part speedSensor : SpeedSensor;
        part brakeSystem : BrakeSystem;
        part driver : Driver;
        part rbcTrackside : RbcTrackside;

        connect trainIntegrityDetectionSystem.integrityOut to etcsOnboardEquipment.trainIntegrityManager.integrityIn;
        connect driver.cabIo to etcsOnboardEquipment.driverMachineInterface.driverIo;
        connect speedSensor.speedOut to etcsOnboardEquipment.trainIntegrityManager.speedIn;
        connect speedSensor.speedOut to etcsOnboardEquipment.movementAuthorityManager.speedIn;
        connect etcsOnboardEquipment.trainSupervisionFailureMonitor.brakeCmdOut to brakeSystem.brakeLink;
        connect brakeSystem.brakeLink to etcsOnboardEquipment.movementAuthorityManager.brakingEstimateIn;
        interface rbcRadioLink : RbcRadioInterface
            connect etcsOnboardEquipment.radioChannelManager.rbcLink to rbcTrackside.rbcLink;
    }

    part etcsSystem : EtcsOnboardContext;

    // ---------------------------------------------------------------
    // Requirements (identifiers preserved as short names)
    // ---------------------------------------------------------------
    requirement <'4.9.5.1'> integrityReporting {
        doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
    }

    requirement <'4.9.5.4'> driverIntegrityConfirmation {
        doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
        subject trainIntegrityManager : TrainIntegrityManager;
        require constraint stationaryConfirmation {
            trainIntegrityManager.trainSpeed <= trainIntegrityManager.stationarySpeedThreshold
        }
    }

    requirement <'4.9.9.1'> trainDataReporting {
        doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
    }

    requirement <'4.9.10.1'> maCooperativeRevocation {
        doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
    }

    requirement <'4.9.10.2'> maRevocationNewTarget {
        doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
    }

    requirement <'4.9.10.3'> targetLocationAcceptanceCheck {
        doc /* The new target location shall be checked for acceptance by the on board. */
    }

    requirement <'4.9.10.4'> targetLocationRejection {
        doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
    }

    requirement <'4.9.12.1'> automaticRbcHandover {
        doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
    }

    requirement <'4.9.12.2'> twoRadioHandoverNoPenalty {
        doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
    }

    requirement <'4.9.12.3'> singleRadioHandover {
        doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
    }

    requirement <'5.2.1.1'> trainborneFailureEmergencyBrake {
        doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
        subject trainSupervisionFailureMonitor : TrainSupervisionFailureMonitor;
        require constraint emergencyBrakeOnFailure {
            trainSupervisionFailureMonitor.emergencyBrakeCommanded == true
        }
    }

    requirement <'5.2.1.2a'> failureDmiDisplay {
        doc /* The occurrence of a failure shall be displayed on the DMI. */
    }

    requirement <'5.2.1.2c'> failureRestrictionToRbc {
        doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
    }

    // ---------------------------------------------------------------
    // Requirement allocations (satisfy)
    // ---------------------------------------------------------------
    satisfy integrityReporting by etcsSystem.etcsOnboardEquipment.trainIntegrityManager;
    satisfy driverIntegrityConfirmation by etcsSystem.etcsOnboardEquipment.trainIntegrityManager;
    satisfy trainDataReporting by etcsSystem.etcsOnboardEquipment.trainDataReporter;
    satisfy maCooperativeRevocation by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
    satisfy maRevocationNewTarget by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
    satisfy targetLocationAcceptanceCheck by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
    satisfy targetLocationRejection by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
    satisfy automaticRbcHandover by etcsSystem.etcsOnboardEquipment.rbcHandoverController;
    satisfy twoRadioHandoverNoPenalty by etcsSystem.etcsOnboardEquipment.radioChannelManager;
    satisfy singleRadioHandover by etcsSystem.etcsOnboardEquipment.radioChannelManager;
    satisfy trainborneFailureEmergencyBrake by etcsSystem.etcsOnboardEquipment.trainSupervisionFailureMonitor;
    satisfy failureDmiDisplay by etcsSystem.etcsOnboardEquipment.driverMachineInterface;
    satisfy failureRestrictionToRbc by etcsSystem.etcsOnboardEquipment.trainSupervisionFailureMonitor;

    // ---------------------------------------------------------------
    // Verification cases
    // ---------------------------------------------------------------
    verification integrityReportingTest {
        doc /* Method: test. Inject an integrity status from the external detection system and verify it is transmitted to the RBC. */
        subject sut : EtcsOnboardEquipment;
        objective { verify integrityReporting; }
    }

    verification stationaryConfirmationTest {
        doc /* Method: test. Attempt driver integrity confirmation at speeds above and at zero; verify it is accepted only when stationary. */
        subject sut : EtcsOnboardEquipment;
        objective { verify driverIntegrityConfirmation; }
    }

    verification trainDataTriggerDemonstration {
        doc /* Method: demonstration. Demonstrate train data transmission after driver confirmation and on RBC area entry. */
        subject sut : EtcsOnboardEquipment;
        objective { verify trainDataReporting; }
    }

    verification revocationCooperativeTest {
        doc /* Method: test. Verify a previously issued Movement Authority is revoked through RBC-train exchange. */
        subject sut : EtcsOnboardEquipment;
        objective { verify maCooperativeRevocation; }
    }

    verification revocationNewTargetTest {
        doc /* Method: test. Verify the revocation proceeds to a new target location proposed by the RBC. */
        subject sut : EtcsOnboardEquipment;
        objective { verify maRevocationNewTarget; }
    }

    verification targetAcceptanceAnalysis {
        doc /* Method: analysis. Analyse the stop-feasibility check logic against braking model and speed inputs. */
        subject sut : EtcsOnboardEquipment;
        objective { verify targetLocationAcceptanceCheck; }
    }

    verification targetRejectionTest {
        doc /* Method: test. Propose an infeasible target and verify rejection with the old target retained. */
        subject sut : EtcsOnboardEquipment;
        objective { verify targetLocationRejection; }
    }

    verification automaticHandoverDemonstration {
        doc /* Method: demonstration. Demonstrate RBC-to-RBC transition across area boundaries with no driver action. */
        subject sut : EtcsOnboardEquipment;
        objective { verify automaticRbcHandover; }
    }

    verification twoRadioPerformanceAnalysis {
        doc /* Method: analysis. Verify with two operational radios that handover causes no change in spacing or speed. */
        subject sut : EtcsOnboardEquipment;
        objective { verify twoRadioHandoverNoPenalty; }
    }

    verification singleRadioHandoverTest {
        doc /* Method: test. Verify with one operational radio that handover completes successfully, accepting any penalty. */
        subject sut : EtcsOnboardEquipment;
        objective { verify singleRadioHandover; }
    }

    verification failureBrakeAnalysis {
        doc /* Method: analysis. FMEA-based analysis that supervision-compromising failures lead to immediate brake command. */
        subject sut : EtcsOnboardEquipment;
        objective { verify trainborneFailureEmergencyBrake; }
    }

    verification failureDisplayInspection {
        doc /* Method: inspection. Inspect the DMI to confirm failure occurrences are displayed. */
        subject sut : EtcsOnboardEquipment;
        objective { verify failureDmiDisplay; }
    }

    verification restrictionTransmissionTest {
        doc /* Method: test. Inject a failure and verify the performance restriction is transmitted to the RBC where communication is available. */
        subject sut : EtcsOnboardEquipment;
        objective { verify failureRestrictionToRbc; }
    }
}
```