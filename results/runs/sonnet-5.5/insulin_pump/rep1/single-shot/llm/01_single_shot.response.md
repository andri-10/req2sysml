```sysml
package InsulinPumpModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def GlucoseReading;
    item def PumpCommand;
    item def InsulinFlow;
    item def DisplayData;
    item def Alarm;

    // ---------------- Ports ----------------
    port def GlucosePort {
        out item reading : GlucoseReading;
    }
    port def CommandPort {
        out item command : PumpCommand;
    }
    port def DeliveryPort {
        out item flow : InsulinFlow;
    }
    port def DisplayPort {
        out item data : DisplayData;
    }
    port def AlarmPort {
        out item alarm : Alarm;
    }

    // ---------------- External devices ----------------
    part def CGM {
        port glucoseOut : GlucosePort;
    }
    part def Smartphone {
        port commandOut : CommandPort;
    }

    // ---------------- Pump components ----------------
    part def DeliveryUnit {
        port deliveryOut : DeliveryPort;
        port commandIn : ~CommandPort;
        port alarmOut : AlarmPort;
        attribute minBolus : Real = 0.05;
        attribute maxBolus : Real = 25;
        attribute missedInsulinAtOcclusionAlarm : Real;
        attribute excessInsulinSingleFault : Real;
        attribute accuracyBolus : Real;
        attribute basalProfileHours : Integer = 24;
    }
    part def GlucoseReceiver {
        port glucoseIn : ~GlucosePort;
        attribute readingInterval : DurationValue;
        attribute suspendThreshold : Real;
    }
    part def Controller {
        port glucoseIn : ~GlucosePort;
        port deliveryCmdOut : CommandPort;
        port displayOut : DisplayPort;
        port alarmIn : ~AlarmPort;
        port externalCmdIn : ~CommandPort;
        attribute suspendThreshold : Real;
        attribute softwareClass : String;
        attribute warningLeadTime : DurationValue;
    }
    part def UserInterface {
        port displayIn : ~DisplayPort;
        attribute showsRemainingInsulin : Boolean;
        attribute showsBatteryStatus : Boolean;
        attribute showsLastBolus : Boolean;
    }
    part def OcclusionDetector {
        port alarmOut : AlarmPort;
        attribute missedInsulin : Real;
    }
    part def PairingManager {
        port commandIn : ~CommandPort;
        port commandOut : CommandPort;
        attribute onlyPairedAccepted : Boolean;
    }
    part def Battery {
        attribute warningLeadTime : DurationValue;
    }
    part def Reservoir {
        attribute warningLeadTime : DurationValue;
    }

    part def InsulinPump {
        part deliveryUnit : DeliveryUnit;
        part controller : Controller;
        part glucoseReceiver : GlucoseReceiver;
        part userInterface : UserInterface;
        part occlusionDetector : OcclusionDetector;
        part pairingManager : PairingManager;
        part battery : Battery;
        part reservoir : Reservoir;

        port cgmIn : ~GlucosePort;
        port phoneIn : ~CommandPort;

        connect controller.deliveryCmdOut to deliveryUnit.commandIn;
        connect controller.displayOut to userInterface.displayIn;
        connect occlusionDetector.alarmOut to controller.alarmIn;
        connect pairingManager.commandOut to controller.externalCmdIn;
    }

    part insulinPump : InsulinPump;

    // ---------------- Requirements ----------------
    requirement <'IP-01'> basalDelivery {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
        subject pump : DeliveryUnit;
        attribute profileHours : Integer = 24;
        require constraint { pump.basalProfileHours == profileHours }
    }

    requirement <'IP-02'> bolusRequest {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        subject pump : DeliveryUnit;
        attribute lowerLimit : Real = 0.05;
        attribute upperLimit : Real = 25;
        require constraint { pump.minBolus <= lowerLimit and pump.maxBolus >= upperLimit }
    }

    requirement <'IP-03'> cgmReception {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        subject receiver : GlucoseReceiver;
        attribute interval : DurationValue = 5 [min];
        require constraint { receiver.readingInterval <= interval }
    }

    requirement <'IP-04'> suspendOnLowGlucose {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        subject controller : Controller;
        attribute threshold : Real = 70;
        require constraint { controller.suspendThreshold >= threshold }
    }

    requirement <'IP-05'> displayStatus {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
        subject ui : UserInterface;
        require constraint { ui.showsRemainingInsulin and ui.showsBatteryStatus and ui.showsLastBolus }
    }

    requirement <'IP-06'> occlusionDetection {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        subject detector : OcclusionDetector;
        attribute maxMissed : Real = 1;
        require constraint { detector.missedInsulin <= maxMissed }
    }

    requirement <'IP-07'> singleFaultSafety {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        subject delivery : DeliveryUnit;
        attribute maxExcess : Real = 0.5;
        require constraint { delivery.excessInsulinSingleFault <= maxExcess }
    }

    requirement <'IP-08'> deliveryAccuracy {
        doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
        subject delivery : DeliveryUnit;
        attribute maxDeviationPercent : Real = 5;
        require constraint { delivery.accuracyBolus <= maxDeviationPercent }
    }

    requirement <'IP-09'> depletionWarning {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        subject pump : InsulinPump;
        attribute minLeadTime : DurationValue = 4 [h];
        require constraint { pump.battery.warningLeadTime >= minLeadTime and pump.reservoir.warningLeadTime >= minLeadTime }
    }

    requirement <'IP-10'> pairedOnly {
        doc /* Only paired devices shall be able to send commands to the pump. */
        subject pairing : PairingManager;
        require constraint { pairing.onlyPairedAccepted }
    }

    requirement <'IP-11'> softwareStandard {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
        subject controller : Controller;
        attribute requiredClass : String = "C";
        require constraint { controller.softwareClass == requiredClass }
    }

    // ---------------- Satisfaction ----------------
    satisfy basalDelivery by insulinPump.deliveryUnit;
    satisfy basalDelivery by insulinPump.controller;
    satisfy bolusRequest by insulinPump.deliveryUnit;
    satisfy bolusRequest by insulinPump.userInterface;
    satisfy cgmReception by insulinPump.glucoseReceiver;
    satisfy suspendOnLowGlucose by insulinPump.controller;
    satisfy displayStatus by insulinPump.userInterface;
    satisfy occlusionDetection by insulinPump.occlusionDetector;
    satisfy singleFaultSafety by insulinPump.deliveryUnit;
    satisfy singleFaultSafety by insulinPump.controller;
    satisfy deliveryAccuracy by insulinPump.deliveryUnit;
    satisfy depletionWarning by insulinPump.battery;
    satisfy depletionWarning by insulinPump.reservoir;
    satisfy depletionWarning by insulinPump.controller;
    satisfy pairedOnly by insulinPump.pairingManager;
    satisfy softwareStandard by insulinPump.controller;

    // ---------------- Verification ----------------
    verification basalDeliveryTest {
        subject testSubject : InsulinPump;
        objective { verify basalDelivery; }
    }
    verification bolusRequestTest {
        subject testSubject : InsulinPump;
        objective { verify bolusRequest; }
    }
    verification cgmReceptionTest {
        subject testSubject : InsulinPump;
        objective { verify cgmReception; }
    }
    verification suspendOnLowGlucoseTest {
        subject testSubject : InsulinPump;
        objective { verify suspendOnLowGlucose; }
    }
    verification displayStatusTest {
        subject testSubject : InsulinPump;
        objective { verify displayStatus; }
    }
    verification occlusionDetectionTest {
        subject testSubject : InsulinPump;
        objective { verify occlusionDetection; }
    }
    verification singleFaultSafetyTest {
        subject testSubject : InsulinPump;
        objective { verify singleFaultSafety; }
    }
    verification deliveryAccuracyTest {
        subject testSubject : InsulinPump;
        objective { verify deliveryAccuracy; }
    }
    verification depletionWarningTest {
        subject testSubject : InsulinPump;
        objective { verify depletionWarning; }
    }
    verification pairedOnlyTest {
        subject testSubject : InsulinPump;
        objective { verify pairedOnly; }
    }
    verification softwareStandardReview {
        subject testSubject : InsulinPump;
        objective { verify softwareStandard; }
    }
}
```