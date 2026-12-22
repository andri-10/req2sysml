```sysml
package InsulinPumpModel {
    private import ScalarValues::*;

    // ---------- Items ----------
    item def DeliveryCommand;
    item def DeliveryFeedback;
    item def DisplayData;
    item def BolusRequest;
    item def AlarmSignal;
    item def GlucoseReading;
    item def ReservoirStatus;
    item def BatteryStatus;
    item def OcclusionEvent;
    item def DeliveryPlan;
    item def DeliveryFaultEvent;
    item def HaltSignal;
    item def RemoteCommandFrame;
    item def AuthenticatedCommand;
    item def PatientInput;
    item def PatientOutput;

    // ---------- Port definitions ----------
    port def DeliveryCommandPort { out item deliveryCommand : DeliveryCommand; }
    port def DeliveryFeedbackPort { out item deliveryFeedback : DeliveryFeedback; }
    port def UiPort {
        out item displayData : DisplayData;
        in item bolusRequest : BolusRequest;
        out item alarmSignal : AlarmSignal;
    }
    port def GlucoseDataPort { out item glucoseReading : GlucoseReading; }
    port def StatusPort {
        out item reservoirStatus : ReservoirStatus;
        out item batteryStatus : BatteryStatus;
        out item occlusionEvent : OcclusionEvent;
    }
    port def MonitorPort {
        out item deliveryPlan : DeliveryPlan;
        in item deliveryFaultEvent : DeliveryFaultEvent;
    }
    port def HaltPort { out item haltSignal : HaltSignal; }
    port def RemoteCommandPort { out item authenticatedCommand : AuthenticatedCommand; }
    port def CgmLinkPort { out item glucoseReading : GlucoseReading; }
    port def RemoteLinkPort { inout item remoteCommandFrame : RemoteCommandFrame; }
    port def AuthPort {
        out item remoteCommandFrame : RemoteCommandFrame;
        in item authenticatedCommand : AuthenticatedCommand;
    }
    port def PatientInteractionPort {
        out item patientInput : PatientInput;
        in item patientOutput : PatientOutput;
    }

    // ---------- Interface definitions ----------
    interface def DeliveryCommandInterface { end supplier : DeliveryCommandPort; end consumer : ~DeliveryCommandPort; }
    interface def DeliveryFeedbackInterface { end supplier : DeliveryFeedbackPort; end consumer : ~DeliveryFeedbackPort; }
    interface def UiInterface { end supplier : UiPort; end consumer : ~UiPort; }
    interface def GlucoseDataInterface { end supplier : GlucoseDataPort; end consumer : ~GlucoseDataPort; }
    interface def StatusInterface { end supplier : StatusPort; end consumer : ~StatusPort; }
    interface def MonitorInterface { end supplier : MonitorPort; end consumer : ~MonitorPort; }
    interface def HaltInterface { end supplier : HaltPort; end consumer : ~HaltPort; }
    interface def RemoteCommandInterface { end supplier : RemoteCommandPort; end consumer : ~RemoteCommandPort; }
    interface def CgmLinkInterface { end supplier : CgmLinkPort; end consumer : ~CgmLinkPort; }
    interface def RemoteLinkInterface { end supplier : RemoteLinkPort; end consumer : ~RemoteLinkPort; }
    interface def AuthInterface { end supplier : AuthPort; end consumer : ~AuthPort; }
    interface def PatientInteractionInterface { end supplier : PatientInteractionPort; end consumer : ~PatientInteractionPort; }

    // ---------- Part definitions ----------
    part def PumpController {
        doc /* Main control software (IEC 62304 class C). */
        port deliveryCmdPort : DeliveryCommandPort;
        port uiPort : UiPort;
        port glucosePort : ~GlucoseDataPort;
        port statusPort : ~StatusPort;
        port monitorPort : MonitorPort;
        port commandPort : ~RemoteCommandPort;

        attribute basalProfileDuration : Real = 24;      // hour
        attribute minBolus : Real = 0.05;                // units
        attribute maxBolus : Real = 25;                  // units
        attribute suspendThreshold : Real = 70;          // mg/dL
        attribute depletionWarningLeadTime : Real = 4;   // hour
    }

    part def DeliveryMechanism {
        doc /* Motor, drive and plunger delivering insulin. */
        port deliveryCmdPort : ~DeliveryCommandPort;
        port motionPort : DeliveryFeedbackPort;
        // Dedicated halt port added so the halt connection is type-correct
        // (architecture assumption: may be introduced in detailed design).
        port haltPort : ~HaltPort;

        attribute bolusAccuracy : Real = 5;       // percent
        attribute accuracyMinBolus : Real = 1;    // unit
    }

    part def DeliveryMonitor {
        doc /* Independent safety monitor limiting single-fault over-delivery. */
        port feedbackPort : ~DeliveryFeedbackPort;
        port monitorPort : ~MonitorPort;
        port haltPort : HaltPort;

        attribute maxOverDelivery : Real = 0.5;   // units
    }

    part def OcclusionDetector {
        port occlusionOut : StatusPort;
        attribute maxMissedInsulin : Real = 1;    // unit
    }

    part def ReservoirMonitor {
        port reservoirOut : StatusPort;
    }

    part def BatteryMonitor {
        port batteryOut : StatusPort;
    }

    part def UserInterface {
        port uiPort : ~UiPort;
        port patientPort : ~PatientInteractionPort;
    }

    part def WirelessInterface {
        port cgmLink : ~CgmLinkPort;
        port remoteLink : ~RemoteLinkPort;
        port glucosePort : GlucoseDataPort;
        port authPort : AuthPort;

        attribute glucoseReadingInterval : Real = 5;   // minute
    }

    part def PairingManager {
        port authPort : ~AuthPort;
        port commandPort : RemoteCommandPort;
    }

    part def Patient {
        port patientPort : PatientInteractionPort;
    }

    part def Cgm {
        port cgmLink : CgmLinkPort;
    }

    part def PairedDevice {
        port remoteLink : RemoteLinkPort;
    }

    // ---------- System ----------
    part def InsulinPump {
        doc /* Wearable insulin infusion pump. Parts patient, cgm and pairedDevice are external actors. */

        part pumpController : PumpController;
        part deliveryMechanism : DeliveryMechanism;
        part deliveryMonitor : DeliveryMonitor;
        part occlusionDetector : OcclusionDetector;
        part reservoirMonitor : ReservoirMonitor;
        part batteryMonitor : BatteryMonitor;
        part userInterface : UserInterface;
        part wirelessInterface : WirelessInterface;
        part pairingManager : PairingManager;

        // external
        part patient : Patient;
        part cgm : Cgm;
        part pairedDevice : PairedDevice;

        interface controllerToMechanism : DeliveryCommandInterface
            connect supplier ::> pumpController.deliveryCmdPort to consumer ::> deliveryMechanism.deliveryCmdPort;
        interface mechanismToMonitor : DeliveryFeedbackInterface
            connect supplier ::> deliveryMechanism.motionPort to consumer ::> deliveryMonitor.feedbackPort;
        interface controllerMonitorLink : MonitorInterface
            connect supplier ::> pumpController.monitorPort to consumer ::> deliveryMonitor.monitorPort;
        interface monitorHalt : HaltInterface
            connect supplier ::> deliveryMonitor.haltPort to consumer ::> deliveryMechanism.haltPort;
        interface controllerUi : UiInterface
            connect supplier ::> pumpController.uiPort to consumer ::> userInterface.uiPort;
        interface wirelessToController : GlucoseDataInterface
            connect supplier ::> wirelessInterface.glucosePort to consumer ::> pumpController.glucosePort;
        interface occlusionToController : StatusInterface
            connect supplier ::> occlusionDetector.occlusionOut to consumer ::> pumpController.statusPort;
        interface reservoirToController : StatusInterface
            connect supplier ::> reservoirMonitor.reservoirOut to consumer ::> pumpController.statusPort;
        interface batteryToController : StatusInterface
            connect supplier ::> batteryMonitor.batteryOut to consumer ::> pumpController.statusPort;
        interface wirelessToPairing : AuthInterface
            connect supplier ::> wirelessInterface.authPort to consumer ::> pairingManager.authPort;
        interface pairingToController : RemoteCommandInterface
            connect supplier ::> pairingManager.commandPort to consumer ::> pumpController.commandPort;
        interface cgmToWireless : CgmLinkInterface
            connect supplier ::> cgm.cgmLink to consumer ::> wirelessInterface.cgmLink;
        interface pairedDeviceToWireless : RemoteLinkInterface
            connect supplier ::> pairedDevice.remoteLink to consumer ::> wirelessInterface.remoteLink;
        interface patientToUi : PatientInteractionInterface
            connect supplier ::> patient.patientPort to consumer ::> userInterface.patientPort;
    }

    part insulinPump : InsulinPump;

    // ---------- Requirements ----------
    requirement <'IP-01'> basalProfile {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
        attribute basalProfileDuration : Real;   // hour
        require constraint { basalProfileDuration == 24 }
    }

    requirement <'IP-02'> bolusRange {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        attribute bolusDose : Real;   // units
        require constraint { bolusDose >= 0.05 and bolusDose <= 25 }
    }

    requirement <'IP-03'> glucoseReadingReception {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        attribute glucoseReadingInterval : Real;   // minute
        require constraint { glucoseReadingInterval == 5 }
    }

    requirement <'IP-04'> lowGlucoseSuspend {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        attribute suspendThreshold : Real;   // mg/dL
        require constraint { suspendThreshold == 70 }
    }

    requirement <'IP-05'> statusDisplay {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
    }

    requirement <'IP-06'> occlusionAlarm {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        attribute missedInsulinAtAlarm : Real;   // unit
        require constraint { missedInsulinAtAlarm <= 1 }
    }

    requirement <'IP-07'> singleFaultOverdelivery {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        attribute overDelivery : Real;   // units
        require constraint { overDelivery <= 0.5 }
    }

    requirement <'IP-08'> bolusAccuracy {
        doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
        attribute bolusVolume : Real;          // unit
        attribute accuracyDeviation : Real;    // percent, absolute deviation
        require constraint { bolusVolume >= 1 implies accuracyDeviation <= 5 }
    }

    requirement <'IP-09'> depletionWarning {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        attribute warningLeadTime : Real;   // hour
        require constraint { warningLeadTime >= 4 }
    }

    requirement <'IP-10'> pairedDevicesOnly {
        doc /* Only paired devices shall be able to send commands to the pump. */
    }

    requirement <'IP-11'> softwareProcess {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
    }

    // ---------- Allocations ----------
    satisfy basalProfile by insulinPump.pumpController;
    satisfy bolusRange by insulinPump.pumpController;
    satisfy glucoseReadingReception by insulinPump.wirelessInterface;
    satisfy lowGlucoseSuspend by insulinPump.pumpController;
    satisfy statusDisplay by insulinPump.userInterface;
    satisfy occlusionAlarm by insulinPump.occlusionDetector;
    satisfy singleFaultOverdelivery by insulinPump.deliveryMonitor;
    satisfy bolusAccuracy by insulinPump.deliveryMechanism;
    satisfy depletionWarning by insulinPump.pumpController;
    satisfy pairedDevicesOnly by insulinPump.pairingManager;
    satisfy softwareProcess by insulinPump.pumpController;
    satisfy softwareProcess by insulinPump.deliveryMonitor;
    satisfy softwareProcess by insulinPump.pairingManager;

    // ---------- Verification cases ----------
    verification basalProfileTest {
        doc /* Method: test. Program a 24-hour profile and verify delivered rates across the full 24 hours. */
        subject pumpUnderTest : InsulinPump;
        objective { verify basalProfile; }
    }

    verification bolusRangeTest {
        doc /* Method: test. Request boluses at 0.05 and 25 units and just outside the range; verify acceptance and rejection. */
        subject pumpUnderTest : InsulinPump;
        objective { verify bolusRange; }
    }

    verification cgmReceptionTest {
        doc /* Method: test. Feed simulated CGM readings and verify reception every 5 minutes. */
        subject pumpUnderTest : InsulinPump;
        objective { verify glucoseReadingReception; }
    }

    verification lowGlucoseSuspendTest {
        doc /* Method: test. Inject glucose values around 70 mg/dL and verify basal suspension below the threshold. */
        subject pumpUnderTest : InsulinPump;
        objective { verify lowGlucoseSuspend; }
    }

    verification displayInspection {
        doc /* Method: demonstration. Demonstrate display of remaining insulin, battery status and last bolus. */
        subject pumpUnderTest : InsulinPump;
        objective { verify statusDisplay; }
    }

    verification occlusionTest {
        doc /* Method: test. Create an occlusion at various rates and measure undelivered insulin at alarm time (<= 1 unit). */
        subject pumpUnderTest : InsulinPump;
        objective { verify occlusionAlarm; }
    }

    verification singleFaultOverdeliveryAnalysis {
        doc /* Method: analysis. FMEA/FTA plus fault injection testing to show over-delivery <= 0.5 units for any single fault. */
        subject pumpUnderTest : InsulinPump;
        objective { verify singleFaultOverdelivery; }
    }

    verification bolusAccuracyTest {
        doc /* Method: test. Gravimetric measurement of bolus volumes of 1 unit or more; verify within ±5 %. */
        subject pumpUnderTest : InsulinPump;
        objective { verify bolusAccuracy; }
    }

    verification depletionWarningTest {
        doc /* Method: test. Simulate battery and reservoir drain and verify the warning is raised at least 4 hours before depletion. */
        subject pumpUnderTest : InsulinPump;
        objective { verify depletionWarning; }
    }

    verification pairingSecurityTest {
        doc /* Method: test. Send commands from paired and unpaired devices; verify only paired ones are executed. */
        subject pumpUnderTest : InsulinPump;
        objective { verify pairedDevicesOnly; }
    }

    verification softwareProcessAudit {
        doc /* Method: inspection. Audit lifecycle documentation, risk management and verification records against IEC 62304 class C. */
        subject pumpUnderTest : InsulinPump;
        objective { verify softwareProcess; }
    }
}
```