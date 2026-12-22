```sysml
package InsulinPumpModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def GlucoseReading;
    item def PumpCommand;
    item def BolusRequest;
    item def DeliveryCommand;
    item def DeliveryStatus;
    item def BatteryStatus;
    item def DisplayData;
    item def DepletionWarning;
    item def Alarm;
    item def PatientInput;
    item def PatientOutput;

    // ---------------- Port definitions ----------------
    port def GlucoseDataPort {
        out item reading : GlucoseReading;
    }
    port def PumpCommandPort {
        out item command : PumpCommand;
    }
    port def BolusRequestPort {
        out item request : BolusRequest;
    }
    port def DeliveryCommandPort {
        out item command : DeliveryCommand;
    }
    port def DeliveryStatusPort {
        out item status : DeliveryStatus;
    }
    port def PowerStatusPort {
        out item status : BatteryStatus;
    }
    port def DisplayDataPort {
        out item displayData : DisplayData;
        out item warning : DepletionWarning;
    }
    port def AlarmPort {
        out item alarm : Alarm;
    }
    port def PatientInteractionPort {
        out item patientInput : PatientInput;
        in item patientOutput : PatientOutput;
    }
    port def CgmLinkPort {
        out item reading : GlucoseReading;
    }
    port def PairedDeviceLinkPort {
        inout item command : PumpCommand;
    }

    // ---------------- Part definitions ----------------
    part def TherapyController {
        port glucoseIn : ~GlucoseDataPort;
        port commandIn : ~PumpCommandPort;
        port bolusRequestIn : ~BolusRequestPort;
        port deliveryCmdOut : DeliveryCommandPort;
        port deliveryStatusIn : ~DeliveryStatusPort;
        port powerStatusIn : ~PowerStatusPort;
        port displayOut : DisplayDataPort;

        attribute basalProfileDuration : DurationValue = 24 [h];
        attribute bolusMin : Real = 0.05;
        attribute bolusMax : Real = 25;
        attribute basalSuspendThreshold : Real = 70;
        attribute depletionWarningLeadTime : DurationValue = 4 [h];
    }

    part def SafetyMonitor {
        port deliveryCmdIn : ~DeliveryCommandPort;
        port deliveryCmdOut : DeliveryCommandPort;
        port sensorIn : ~DeliveryStatusPort;
        port alarmOut : AlarmPort;

        attribute maxExcessDeliveryUnderSingleFault : Real = 0.5;
        attribute maxMissedInsulinBeforeOcclusionAlarm : Real = 1;
    }

    part def DeliveryMechanism {
        port deliveryCmdIn : ~DeliveryCommandPort;
        port statusOut : DeliveryStatusPort;
        port statusToSafetyOut : DeliveryStatusPort;

        attribute bolusAccuracy : Real = 5;
        attribute bolusAccuracyMinVolume : Real = 1;
    }

    part def PowerSupply {
        port statusOut : PowerStatusPort;
    }

    part def UserInterface {
        port patientIo : ~PatientInteractionPort;
        port bolusRequestOut : BolusRequestPort;
        port displayIn : ~DisplayDataPort;
        port alarmIn : ~AlarmPort;
    }

    part def CommunicationModule {
        port cgmLink : ~CgmLinkPort;
        port deviceLink : PairedDeviceLinkPort;
        port glucoseOut : GlucoseDataPort;
        port commandOut : PumpCommandPort;

        attribute cgmReadingInterval : DurationValue = 5 [min];
    }

    // External actors (outside the system boundary, modelled for connections)
    part def Patient {
        port interactionPort : PatientInteractionPort;
    }
    part def Cgm {
        port dataOut : CgmLinkPort;
    }
    part def PairedDevice {
        port linkPort : PairedDeviceLinkPort;
    }

    part def InsulinPump {
        part therapyController : TherapyController;
        part safetyMonitor : SafetyMonitor;
        part deliveryMechanism : DeliveryMechanism;
        part powerSupply : PowerSupply;
        part userInterface : UserInterface;
        part communicationModule : CommunicationModule;

        // external parts
        part patient : Patient;
        part cgm : Cgm;
        part pairedDevice : PairedDevice;

        connect cgm.dataOut to communicationModule.cgmLink;
        connect pairedDevice.linkPort to communicationModule.deviceLink;
        connect communicationModule.glucoseOut to therapyController.glucoseIn;
        connect communicationModule.commandOut to therapyController.commandIn;
        connect patient.interactionPort to userInterface.patientIo;
        connect userInterface.bolusRequestOut to therapyController.bolusRequestIn;
        connect therapyController.deliveryCmdOut to safetyMonitor.deliveryCmdIn;
        connect safetyMonitor.deliveryCmdOut to deliveryMechanism.deliveryCmdIn;
        connect deliveryMechanism.statusOut to therapyController.deliveryStatusIn;
        connect deliveryMechanism.statusToSafetyOut to safetyMonitor.sensorIn;
        connect powerSupply.statusOut to therapyController.powerStatusIn;
        connect therapyController.displayOut to userInterface.displayIn;
        connect safetyMonitor.alarmOut to userInterface.alarmIn;
    }

    part insulinPump : InsulinPump;

    // ---------------- Requirements ----------------
    requirement <'IP-01'> basalProfile {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
        subject controller : TherapyController;
        attribute profileDuration : DurationValue = 24 [h];
        require constraint { controller.basalProfileDuration == profileDuration }
    }

    requirement <'IP-02'> bolusRequestRange {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        subject controller : TherapyController;
        attribute minimumDose : Real = 0.05;
        attribute maximumDose : Real = 25;
        require constraint { controller.bolusMin == minimumDose }
        require constraint { controller.bolusMax == maximumDose }
    }

    requirement <'IP-03'> cgmReadingReception {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        subject comm : CommunicationModule;
        attribute readingInterval : DurationValue = 5 [min];
        require constraint { comm.cgmReadingInterval == readingInterval }
    }

    requirement <'IP-04'> lowGlucoseSuspend {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        subject controller : TherapyController;
        attribute glucoseThreshold : Real = 70;
        require constraint { controller.basalSuspendThreshold == glucoseThreshold }
    }

    requirement <'IP-05'> statusDisplay {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
    }

    requirement <'IP-06'> occlusionAlarm {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        subject monitor : SafetyMonitor;
        attribute missedInsulinLimit : Real = 1;
        require constraint { monitor.maxMissedInsulinBeforeOcclusionAlarm <= missedInsulinLimit }
    }

    requirement <'IP-07'> singleFaultLimit {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        subject monitor : SafetyMonitor;
        attribute excessInsulinLimit : Real = 0.5;
        require constraint { monitor.maxExcessDeliveryUnderSingleFault <= excessInsulinLimit }
    }

    requirement <'IP-08'> bolusDeliveryAccuracy {
        doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
        subject mechanism : DeliveryMechanism;
        attribute accuracyLimit : Real = 5;
        attribute applicableVolume : Real = 1;
        require constraint { mechanism.bolusAccuracy <= accuracyLimit }
        require constraint { mechanism.bolusAccuracyMinVolume <= applicableVolume }
    }

    requirement <'IP-09'> warnBeforeDepletion {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        subject controller : TherapyController;
        attribute minLeadTime : DurationValue = 4 [h];
        require constraint { controller.depletionWarningLeadTime >= minLeadTime }
    }

    requirement <'IP-10'> pairedDeviceOnly {
        doc /* Only paired devices shall be able to send commands to the pump. */
    }

    requirement <'IP-11'> softwareProcessCompliance {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
    }

    // ---------------- Satisfaction ----------------
    satisfy basalProfile by insulinPump.therapyController;

    satisfy bolusRequestRange by insulinPump.userInterface;
    satisfy bolusRequestRange by insulinPump.therapyController;

    satisfy cgmReadingReception by insulinPump.communicationModule;
    satisfy cgmReadingReception by insulinPump.therapyController;

    satisfy lowGlucoseSuspend by insulinPump.therapyController;

    satisfy statusDisplay by insulinPump.userInterface;
    satisfy statusDisplay by insulinPump.therapyController;

    satisfy occlusionAlarm by insulinPump.safetyMonitor;
    satisfy occlusionAlarm by insulinPump.deliveryMechanism;

    satisfy singleFaultLimit by insulinPump.safetyMonitor;

    satisfy bolusDeliveryAccuracy by insulinPump.deliveryMechanism;

    satisfy warnBeforeDepletion by insulinPump.therapyController;

    satisfy pairedDeviceOnly by insulinPump.communicationModule;

    satisfy softwareProcessCompliance by insulinPump.therapyController;
    satisfy softwareProcessCompliance by insulinPump.safetyMonitor;
    satisfy softwareProcessCompliance by insulinPump.deliveryMechanism;
    satisfy softwareProcessCompliance by insulinPump.powerSupply;
    satisfy softwareProcessCompliance by insulinPump.userInterface;
    satisfy softwareProcessCompliance by insulinPump.communicationModule;

    // ---------------- Verification ----------------
    verification verifyBasalProfile {
        doc /* Test: program a 24-hour profile and check the commanded basal rate in every hour segment. */
        subject testSubject : InsulinPump;
        objective {
            verify basalProfile;
        }
    }

    verification verifyBolusRange {
        doc /* Test: request boluses at 0.05 and 25 units (accepted) and just outside the range (rejected). */
        subject testSubject : InsulinPump;
        objective {
            verify bolusRequestRange;
        }
    }

    verification verifyCgmReception {
        doc /* Test: feed a simulated CGM and check that the pump receives a reading every 5 minutes. */
        subject testSubject : InsulinPump;
        objective {
            verify cgmReadingReception;
        }
    }

    verification verifyLowGlucoseSuspend {
        doc /* Test: inject glucose values around 70 mg/dL and check that basal delivery is suspended below 70. */
        subject testSubject : InsulinPump;
        objective {
            verify lowGlucoseSuspend;
        }
    }

    verification verifyDisplayContent {
        doc /* Demonstration: show that the display presents remaining insulin, battery status and last bolus. */
        subject testSubject : InsulinPump;
        objective {
            verify statusDisplay;
        }
    }

    verification verifyOcclusionDetection {
        doc /* Test: create an occlusion on a test bench and measure the missed insulin when the alarm is raised. */
        subject testSubject : InsulinPump;
        objective {
            verify occlusionAlarm;
        }
    }

    verification verifySingleFaultSafety {
        doc /* Analysis: FMEA/FTA and fault injection to show no single fault leads to more than 0.5 units of excess delivery. */
        subject testSubject : InsulinPump;
        objective {
            verify singleFaultLimit;
        }
    }

    verification verifyBolusAccuracy {
        doc /* Test: gravimetric measurement of delivered volume for boluses of 1 unit or more. */
        subject testSubject : InsulinPump;
        objective {
            verify bolusDeliveryAccuracy;
        }
    }

    verification verifyDepletionWarning {
        doc /* Test: drain battery and reservoir at maximum consumption rate and check the warning at least 4 hours before depletion. */
        subject testSubject : InsulinPump;
        objective {
            verify warnBeforeDepletion;
        }
    }

    verification verifyPairingSecurity {
        doc /* Test: send commands from paired and unpaired devices and check that only paired devices are accepted. */
        subject testSubject : InsulinPump;
        objective {
            verify pairedDeviceOnly;
        }
    }

    verification verifyIec62304Compliance {
        doc /* Inspection: audit lifecycle documents and records against the IEC 62304 class C process. */
        subject testSubject : InsulinPump;
        objective {
            verify softwareProcessCompliance;
        }
    }
}
```