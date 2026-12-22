```sysml
package InsulinPumpSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def InsulinDose;
    item def BolusRequest;
    item def Command;
    item def ControlCommand;
    item def GlucoseReading;
    item def DeliveryReport;
    item def StatusData;
    item def Alarm;

    // ---------------- Ports ----------------
    port def InsulinDeliveryPort {
        out item dose : InsulinDose;
    }
    port def ControlPort {
        out item control : ControlCommand;
    }
    port def PatientCommandPort {
        out item command : Command;
        out item bolusRequest : BolusRequest;
    }
    port def CgmDataPort {
        out item reading : GlucoseReading;
    }
    port def DeliveryFeedbackPort {
        out item report : DeliveryReport;
    }
    port def StatusDataPort {
        out item status : StatusData;
    }
    port def AlarmPort {
        out item alarm : Alarm;
    }

    // ---------------- Part definitions ----------------
    part def PumpController {
        attribute developmentStandard : String = "IEC 62304 class C";
    }

    part def BasalScheduler {
        port profileOut : InsulinDeliveryPort;
        port suspendIn : ~ControlPort;
        attribute profileDuration : DurationValue = 24 [h];
    }

    part def BolusManager {
        port requestIn : ~PatientCommandPort;
        port doseOut : InsulinDeliveryPort;
        attribute minBolusDose : Real = 0.05;
        attribute maxBolusDose : Real = 25;
    }

    part def DeliveryMechanism {
        port doseIn : ~InsulinDeliveryPort;
        port feedbackOut : DeliveryFeedbackPort;
        attribute deliveryAccuracyTolerance : Real = 5;
        attribute minAccuracyBolusVolume : Real = 1;
    }

    part def DeliverySafetyMonitor {
        port feedbackIn : ~DeliveryFeedbackPort;
        port alarmOut : AlarmPort;
        attribute maxOverDeliveryPerFault : Real = 0.5;
    }

    part def CgmInterface {
        port sensorIn : ~CgmDataPort;
        port glucoseOut : CgmDataPort;
        attribute readingInterval : Real = 5;
    }

    part def GlucoseSafetyGuard {
        port glucoseIn : ~CgmDataPort;
        port suspendOut : ControlPort;
        attribute suspendThreshold : Real = 70;
    }

    part def OcclusionDetector {
        port feedbackIn : ~DeliveryFeedbackPort;
        port alarmOut : AlarmPort;
        attribute maxMissedVolumeBeforeAlarm : Real = 1;
    }

    part def StatusMonitor {
        port feedbackIn : ~DeliveryFeedbackPort;
        port statusOut : StatusDataPort;
        port alarmOut : AlarmPort;
        attribute warningLeadTime : Real = 4;
    }

    part def UserInterface {
        port patientIn : ~PatientCommandPort;
        port commandOut : PatientCommandPort;
        port statusIn : ~StatusDataPort;
        port alarmIn : ~AlarmPort;
    }

    part def PairingManager {
        port localIn : ~PatientCommandPort;
        port remoteIn : ~PatientCommandPort;
        port verifiedOut : PatientCommandPort;
        attribute pairedDevicesOnly : Boolean = true;
    }

    part def Patient {
        port interactionOut : PatientCommandPort;
    }

    part def CgmSensor {
        port readingOut : CgmDataPort;
    }

    part def PairedDevice {
        port commandOut : PatientCommandPort;
    }

    // ---------------- System ----------------
    part def InsulinPumpSystem {
        part insulinPumpController : PumpController;
        part basalScheduler : BasalScheduler;
        part bolusManager : BolusManager;
        part deliveryMechanism : DeliveryMechanism;
        part deliverySafetyMonitor : DeliverySafetyMonitor;
        part cgmInterface : CgmInterface;
        part glucoseSafetyGuard : GlucoseSafetyGuard;
        part occlusionDetector : OcclusionDetector;
        part statusMonitor : StatusMonitor;
        part userInterface : UserInterface;
        part pairingManager : PairingManager;

        connect pairingManager.verifiedOut to bolusManager.requestIn;
        connect cgmInterface.glucoseOut to glucoseSafetyGuard.glucoseIn;
        connect glucoseSafetyGuard.suspendOut to basalScheduler.suspendIn;
        connect basalScheduler.profileOut to deliveryMechanism.doseIn;
        connect bolusManager.doseOut to deliveryMechanism.doseIn;
        connect deliveryMechanism.feedbackOut to deliverySafetyMonitor.feedbackIn;
        connect deliveryMechanism.feedbackOut to occlusionDetector.feedbackIn;
        connect deliveryMechanism.feedbackOut to statusMonitor.feedbackIn;
        connect statusMonitor.statusOut to userInterface.statusIn;
        connect deliverySafetyMonitor.alarmOut to userInterface.alarmIn;
        connect occlusionDetector.alarmOut to userInterface.alarmIn;
        connect statusMonitor.alarmOut to userInterface.alarmIn;
        connect userInterface.commandOut to pairingManager.localIn;
    }

    part insulinPump : InsulinPumpSystem;

    // ---------------- External actors ----------------
    part patientUser : Patient;
    part cgmSensor : CgmSensor;
    part pairedDevice : PairedDevice;

    connect patientUser.interactionOut to insulinPump.userInterface.patientIn;
    connect cgmSensor.readingOut to insulinPump.cgmInterface.sensorIn;
    connect pairedDevice.commandOut to insulinPump.pairingManager.remoteIn;

    // ---------------- Requirements ----------------
    requirement <'IP-01'> basalProfile {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
        subject basalScheduler : BasalScheduler;
        attribute requiredProfileDuration : DurationValue = 24 [h];
        require constraint { basalScheduler.profileDuration == requiredProfileDuration }
    }

    requirement <'IP-02'> bolusDoseRange {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        subject bolusManager : BolusManager;
        attribute minDose : Real = 0.05;
        attribute maxDose : Real = 25;
        require constraint { bolusManager.minBolusDose >= minDose and bolusManager.maxBolusDose <= maxDose }
    }

    requirement <'IP-03'> cgmReadingInterval {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        subject cgmInterface : CgmInterface;
        attribute requiredInterval : Real = 5;
        require constraint { cgmInterface.readingInterval == requiredInterval }
    }

    requirement <'IP-04'> lowGlucoseSuspend {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        subject glucoseSafetyGuard : GlucoseSafetyGuard;
        attribute suspendLimit : Real = 70;
        require constraint { glucoseSafetyGuard.suspendThreshold == suspendLimit }
    }

    requirement <'IP-05'> statusDisplay {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
        subject userInterface : UserInterface;
    }

    requirement <'IP-06'> occlusionAlarm {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        subject occlusionDetector : OcclusionDetector;
        attribute maxMissed : Real = 1;
        require constraint { occlusionDetector.maxMissedVolumeBeforeAlarm <= maxMissed }
    }

    requirement <'IP-07'> singleFaultOverDelivery {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        subject deliverySafetyMonitor : DeliverySafetyMonitor;
        attribute maxOverDelivery : Real = 0.5;
        require constraint { deliverySafetyMonitor.maxOverDeliveryPerFault <= maxOverDelivery }
    }

    requirement <'IP-08'> bolusDeliveryAccuracy {
        doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
        subject deliveryMechanism : DeliveryMechanism;
        attribute accuracyTolerance : Real = 5;
        attribute accuracyMinVolume : Real = 1;
        require constraint { deliveryMechanism.deliveryAccuracyTolerance <= accuracyTolerance and deliveryMechanism.minAccuracyBolusVolume >= accuracyMinVolume }
    }

    requirement <'IP-09'> depletionWarningLeadTime {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        subject statusMonitor : StatusMonitor;
        attribute minLeadTime : Real = 4;
        require constraint { statusMonitor.warningLeadTime >= minLeadTime }
    }

    requirement <'IP-10'> pairedDevicesOnlyCommands {
        doc /* Only paired devices shall be able to send commands to the pump. */
        subject pairingManager : PairingManager;
    }

    requirement <'IP-11'> iec62304ClassC {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
        subject insulinPumpController : PumpController;
    }

    // ---------------- Satisfaction ----------------
    satisfy basalProfile by insulinPump.basalScheduler;
    satisfy bolusDoseRange by insulinPump.bolusManager;
    satisfy bolusDeliveryAccuracy by insulinPump.deliveryMechanism;
    satisfy cgmReadingInterval by insulinPump.cgmInterface;
    satisfy lowGlucoseSuspend by insulinPump.glucoseSafetyGuard;
    satisfy statusDisplay by insulinPump.userInterface;
    satisfy occlusionAlarm by insulinPump.occlusionDetector;
    satisfy singleFaultOverDelivery by insulinPump.deliverySafetyMonitor;
    satisfy depletionWarningLeadTime by insulinPump.statusMonitor;
    satisfy pairedDevicesOnlyCommands by insulinPump.pairingManager;
    satisfy iec62304ClassC by insulinPump.insulinPumpController;

    // ---------------- Verification ----------------
    verification verifyBasalProfile {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify basalProfile;
        }
    }

    verification verifyBolusRequestRange {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify bolusDoseRange;
        }
    }

    verification verifyCgmReadingInterval {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify cgmReadingInterval;
        }
    }

    verification verifyLowGlucoseSuspend {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify lowGlucoseSuspend;
        }
    }

    verification verifyStatusDisplay {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify statusDisplay;
        }
    }

    verification verifyOcclusionAlarm {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify occlusionAlarm;
        }
    }

    verification verifyOverDeliveryLimit {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify singleFaultOverDelivery;
        }
    }

    verification verifyBolusAccuracy {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify bolusDeliveryAccuracy;
        }
    }

    verification verifyDepletionWarning {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify depletionWarningLeadTime;
        }
    }

    verification verifyPairedCommandsOnly {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify pairedDevicesOnlyCommands;
        }
    }

    verification verifyIec62304Process {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify iec62304ClassC;
        }
    }
}
```