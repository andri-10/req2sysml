```sysml
package AmbulatoryInsulinPumpModel {

    import ScalarValues::*;

    doc /* Ambulatory insulin pump for patients with type 1 diabetes.
           Scope: pump only (infusion set excluded). CGM and smartphone are external. */

    // ------------------------------------------------------------
    // Items and ports
    // ------------------------------------------------------------

    item def GlucoseReading {
        attribute valueMgdL : Real;
        attribute timestampMin : Real;
    }

    item def BolusCommand {
        attribute doseUnits : Real;
    }

    item def InsulinFlow {
        attribute units : Real;
    }

    item def AlarmSignal {
        attribute code : String;
    }

    port def GlucosePort {
        out item reading : GlucoseReading;
    }

    port def CommandPort {
        out item command : BolusCommand;
    }

    port def InsulinDeliveryPort {
        out item flow : InsulinFlow;
    }

    port def AlarmPort {
        out item alarm : AlarmSignal;
    }

    // ------------------------------------------------------------
    // Part definitions
    // ------------------------------------------------------------

    part def CGM {
        port glucoseOut : GlucosePort;
    }

    part def Smartphone {
        port commandOut : CommandPort;
    }

    part def BasalController {
        attribute basalProfileHours : Integer = 24;
        attribute basalSuspended : Boolean = false;
        attribute basalRate : Real;
        port glucoseIn : ~GlucosePort;
        port deliveryOut : InsulinDeliveryPort;
    }

    part def BolusController {
        attribute requestedBolusUnits : Real;
        attribute programmedBolusUnits : Real;
        attribute deliveredBolusUnits : Real;
        port commandIn : ~CommandPort;
        port deliveryOut : InsulinDeliveryPort;
    }

    part def SafetyMonitor {
        attribute hypoThresholdMgdL : Real = 70;
        attribute maxFaultOverdeliveryUnits : Real = 0.5;
        attribute faultOverdeliveryUnits : Real;
        port glucoseIn : ~GlucosePort;
    }

    part def OcclusionDetector {
        attribute maxUnitsMissedBeforeAlarm : Real = 1;
        attribute unitsMissedAtAlarm : Real;
        port alarmOut : AlarmPort;
    }

    part def AlarmUnit {
        port alarmIn : ~AlarmPort;
    }

    part def DisplayUnit {
        attribute showsRemainingInsulin : Boolean = true;
        attribute showsBatteryStatus : Boolean = true;
        attribute showsLastBolus : Boolean = true;
    }

    part def Battery {
        attribute chargeRemainingH : Real;
        attribute depletionWarningLeadTimeH : Real;
    }

    part def Reservoir {
        attribute remainingUnits : Real;
        attribute depletionWarningLeadTimeH : Real;
    }

    part def PairingManager {
        attribute pairedDeviceIds : String;
        attribute sourcePaired : Boolean;
        attribute commandAccepted : Boolean;
    }

    part def DeliveryMechanism {
        attribute deliveryAccuracyPct : Real = 5;
        port deliveryIn : ~InsulinDeliveryPort;
        port deliveryOut : InsulinDeliveryPort;
    }

    part def InsulinPump {
        attribute remainingInsulinUnits : Real;
        attribute softwareSafetyClass : String = "C";
        attribute cgmReadingPeriodMin : Real;
        attribute warningLeadTimeH : Real;

        port glucoseIn : ~GlucosePort;
        port commandIn : ~CommandPort;
        port deliveryOut : InsulinDeliveryPort;

        part basalController : BasalController;
        part bolusController : BolusController;
        part safetyMonitor : SafetyMonitor;
        part occlusionDetector : OcclusionDetector;
        part alarmUnit : AlarmUnit;
        part display : DisplayUnit;
        part battery : Battery;
        part reservoir : Reservoir;
        part pairingManager : PairingManager;
        part deliveryMechanism : DeliveryMechanism;

        connect glucoseIn to basalController.glucoseIn;
        connect glucoseIn to safetyMonitor.glucoseIn;
        connect commandIn to bolusController.commandIn;
        connect basalController.deliveryOut to deliveryMechanism.deliveryIn;
        connect bolusController.deliveryOut to deliveryMechanism.deliveryIn;
        connect deliveryMechanism.deliveryOut to deliveryOut;
        connect occlusionDetector.alarmOut to alarmUnit.alarmIn;
    }

    part def InsulinPumpSystem {
        part pump : InsulinPump;
        part cgm : CGM;
        part smartphone : Smartphone;

        connect cgm.glucoseOut to pump.glucoseIn;
        connect smartphone.commandOut to pump.commandIn;

        // Satisfaction relationships
        satisfy basalProfileReq by pump.basalController;
        satisfy bolusRequestReq by pump.bolusController;
        satisfy cgmPeriodReq by pump;
        satisfy hypoSuspendReq by pump.safetyMonitor;
        satisfy displayReq by pump.display;
        satisfy occlusionReq by pump.occlusionDetector;
        satisfy faultOverdeliveryReq by pump.safetyMonitor;
        satisfy deliveryAccuracyReq by pump.deliveryMechanism;
        satisfy depletionWarningReq by pump.battery;
        satisfy pairedCommandsReq by pump.pairingManager;
        satisfy softwareProcessReq by pump;
    }

    part system : InsulinPumpSystem;

    // ------------------------------------------------------------
    // Requirements (short names = original requirement IDs)
    // ------------------------------------------------------------

    requirement <'IP-01'> basalProfileReq {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
        subject pump : InsulinPump;
        attribute profileHours : Integer;
        attribute profileProgrammable : Boolean;
        require constraint { profileHours == 24 and profileProgrammable }
    }

    requirement <'IP-02'> bolusRequestReq {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        subject pump : InsulinPump;
        attribute requestedBolusUnits : Real;
        require constraint { requestedBolusUnits >= 0.05 and requestedBolusUnits <= 25 }
    }

    requirement <'IP-03'> cgmPeriodReq {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        subject pump : InsulinPump;
        attribute cgmReadingPeriodMin : Real;
        require constraint { cgmReadingPeriodMin == 5 }
    }

    requirement <'IP-04'> hypoSuspendReq {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        subject pump : InsulinPump;
        attribute glucoseMgdL : Real;
        attribute basalSuspended : Boolean;
        require constraint { (not (glucoseMgdL < 70)) or basalSuspended }
    }

    requirement <'IP-05'> displayReq {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
        subject pump : InsulinPump;
        attribute showsRemainingInsulin : Boolean;
        attribute showsBatteryStatus : Boolean;
        attribute showsLastBolus : Boolean;
        require constraint { showsRemainingInsulin and showsBatteryStatus and showsLastBolus }
    }

    requirement <'IP-06'> occlusionReq {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        subject pump : InsulinPump;
        attribute unitsMissedAtAlarm : Real;
        require constraint { unitsMissedAtAlarm <= 1 }
    }

    requirement <'IP-07'> faultOverdeliveryReq {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        subject pump : InsulinPump;
        attribute faultOverdeliveryUnits : Real;
        require constraint { faultOverdeliveryUnits <= 0.5 }
    }

    requirement <'IP-08'> deliveryAccuracyReq {
        doc /* Delivery accuracy shall be within +/-5 % for bolus volumes of 1 unit or more. */
        subject pump : InsulinPump;
        attribute programmedBolusUnits : Real;
        attribute deliveredBolusUnits : Real;
        require constraint {
            (not (programmedBolusUnits >= 1)) or
            ((deliveredBolusUnits - programmedBolusUnits <= 0.05 * programmedBolusUnits) and
             (programmedBolusUnits - deliveredBolusUnits <= 0.05 * programmedBolusUnits))
        }
    }

    requirement <'IP-09'> depletionWarningReq {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        subject pump : InsulinPump;
        attribute warningLeadTimeH : Real;
        require constraint { warningLeadTimeH >= 4 }
    }

    requirement <'IP-10'> pairedCommandsReq {
        doc /* Only paired devices shall be able to send commands to the pump. */
        subject pump : InsulinPump;
        attribute commandAccepted : Boolean;
        attribute sourcePaired : Boolean;
        require constraint { (not commandAccepted) or sourcePaired }
    }

    requirement <'IP-11'> softwareProcessReq {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
        subject pump : InsulinPump;
        attribute softwareSafetyClass : String;
        require constraint { softwareSafetyClass == "C" }
    }

    // ------------------------------------------------------------
    // Verification cases (one per requirement)
    // ------------------------------------------------------------

    verification verifyIP01 {
        doc /* Verify basal profile programming and 24-hour delivery. */
        subject pump : InsulinPump;
        objective { verify basalProfileReq; }
    }

    verification verifyIP02 {
        doc /* Verify bolus request accepted for 0.05 to 25 units and rejected outside. */
        subject pump : InsulinPump;
        objective { verify bolusRequestReq; }
    }

    verification verifyIP03 {
        doc /* Verify CGM readings received every 5 minutes over a test session. */
        subject pump : InsulinPump;
        objective { verify cgmPeriodReq; }
    }

    verification verifyIP04 {
        doc /* Inject glucose below and above 70 mg/dL and verify basal suspension. */
        subject pump : InsulinPump;
        objective { verify hypoSuspendReq; }
    }

    verification verifyIP05 {
        doc /* Inspect display for remaining insulin, battery status and last bolus. */
        subject pump : InsulinPump;
        objective { verify displayReq; }
    }

    verification verifyIP06 {
        doc /* Simulate occlusion and verify alarm before more than 1 unit is missed. */
        subject pump : InsulinPump;
        objective { verify occlusionReq; }
    }

    verification verifyIP07 {
        doc /* Inject single fault (FMEA/fault injection) and measure overdelivery. */
        subject pump : InsulinPump;
        objective { verify faultOverdeliveryReq; }
    }

    verification verifyIP08 {
        doc /* Measure delivered versus programmed bolus volumes for 1 unit and above. */
        subject pump : InsulinPump;
        objective { verify deliveryAccuracyReq; }
    }

    verification verifyIP09 {
        doc /* Simulate battery and reservoir depletion and verify warning lead time. */
        subject pump : InsulinPump;
        objective { verify depletionWarningReq; }
    }

    verification verifyIP10 {
        doc /* Send commands from paired and unpaired devices and verify acceptance. */
        subject pump : InsulinPump;
        objective { verify pairedCommandsReq; }
    }

    verification verifyIP11 {
        doc /* Audit software development records against IEC 62304 class C. */
        subject pump : InsulinPump;
        objective { verify softwareProcessReq; }
    }
}
```