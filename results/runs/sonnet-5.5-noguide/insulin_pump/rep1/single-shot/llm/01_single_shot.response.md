```sysml
package InsulinPumpModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ===== Attribute and item definitions =====
    attribute def Units :> Real;
    attribute def MgPerDL :> Real;

    item def InsulinDose {
        attribute amount : Real;
    }
    item def GlucoseReading {
        attribute value : Real;
    }
    item def Command {
        attribute paired : Boolean;
    }
    item def Alarm;
    item def Warning;

    // ===== Ports =====
    port def CgmDataPort {
        in item reading : GlucoseReading;
    }
    port def CommandPort {
        in item command : Command;
    }
    port def DisplayPort {
        out attribute remainingInsulin : Real;
        out attribute batteryStatus : Real;
        out attribute lastBolus : Real;
    }
    port def AlertPort {
        out item alarm : Alarm;
        out item warning : Warning;
    }
    port def DeliveryPort {
        out item dose : InsulinDose;
    }

    // ===== Part definitions =====
    part def CGM {
        port cgmOut : ~CgmDataPort;
    }
    part def Smartphone {
        port cmdOut : ~CommandPort;
    }
    part def Patient;

    part def BasalController {
        attribute profile : Real[24];
        attribute basalRate : Real;
        attribute suspended : Boolean;
    }
    part def BolusController {
        attribute minBolus : Real = 0.05;
        attribute maxBolus : Real = 25.0;
        attribute requestedBolus : Real;
        attribute lastBolus : Real;
    }
    part def GlucoseReceiver {
        attribute period_min : Real = 5;
        port cgmIn : CgmDataPort;
    }
    part def DisplayUnit {
        port displayIn : DisplayPort;
    }
    part def OcclusionDetector {
        attribute maxMissedUnits : Real = 1.0;
        attribute missedUnits : Real;
    }
    part def SafetyMonitor {
        attribute maxExcessUnits : Real = 0.5;
        attribute excessUnits : Real;
    }
    part def DeliveryMechanism {
        attribute accuracyPct : Real = 5.0;
        port deliveryOut : DeliveryPort;
    }
    part def Battery {
        attribute chargeHours : Real;
    }
    part def Reservoir {
        attribute remainingUnits : Real;
        attribute remainingHours : Real;
    }
    part def AlertManager {
        attribute warningLeadHours : Real = 4.0;
        port alertOut : AlertPort;
    }
    part def PairingManager {
        port cmdIn : CommandPort;
        attribute pairedDevices : String[0..*];
    }
    part def PumpSoftware {
        attribute iec62304Class : String = "C";
    }

    part def InsulinPump {
        port cgmPort : CgmDataPort;
        port commandPort : CommandPort;
        port displayPort : DisplayPort;
        port alertPort : AlertPort;

        part basal : BasalController;
        part bolus : BolusController;
        part receiver : GlucoseReceiver;
        part display : DisplayUnit;
        part occlusion : OcclusionDetector;
        part safety : SafetyMonitor;
        part delivery : DeliveryMechanism;
        part battery : Battery;
        part reservoir : Reservoir;
        part alerts : AlertManager;
        part pairing : PairingManager;
        part software : PumpSoftware;

        attribute glucoseThreshold : Real = 70.0;
        attribute currentGlucose : Real;

        constraint suspendRule {
            currentGlucose >= glucoseThreshold or basal.suspended
        }

        bind receiver.cgmIn = cgmPort;
        bind pairing.cmdIn = commandPort;
        bind alerts.alertOut = alertPort;
    }

    part def PumpSystem {
        part pump : InsulinPump;
        part cgm : CGM;
        part phone : Smartphone;
        part patient : Patient;

        connection cgmLink connect cgm.cgmOut to pump.cgmPort;
        connection phoneLink connect phone.cmdOut to pump.commandPort;
    }

    part pumpSystem : PumpSystem;

    // ===== Requirements =====
    requirement def PumpRequirement {
        doc /* Base requirement definition for the insulin pump. */
    }

    requirement <'IP-01'> basalDelivery : PumpRequirement {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
    }
    requirement <'IP-02'> bolusRequest : PumpRequirement {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        attribute minBolus : Real = 0.05;
        attribute maxBolus : Real = 25.0;
        require constraint { minBolus <= maxBolus }
    }
    requirement <'IP-03'> cgmReceive : PumpRequirement {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        attribute period_min : Real = 5;
    }
    requirement <'IP-04'> suspendOnLow : PumpRequirement {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        attribute threshold : Real = 70.0;
    }
    requirement <'IP-05'> displayInfo : PumpRequirement {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
    }
    requirement <'IP-06'> occlusionDetection : PumpRequirement {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        attribute maxMissed : Real = 1.0;
    }
    requirement <'IP-07'> singleFaultSafety : PumpRequirement {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        attribute maxExcess : Real = 0.5;
    }
    requirement <'IP-08'> deliveryAccuracy : PumpRequirement {
        doc /* Delivery accuracy shall be within +/-5 % for bolus volumes of 1 unit or more. */
        attribute tolerancePct : Real = 5.0;
        attribute minVolume : Real = 1.0;
    }
    requirement <'IP-09'> depletionWarning : PumpRequirement {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        attribute leadHours : Real = 4.0;
    }
    requirement <'IP-10'> pairedOnly : PumpRequirement {
        doc /* Only paired devices shall be able to send commands to the pump. */
    }
    requirement <'IP-11'> softwareStandard : PumpRequirement {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
    }

    // ===== Satisfaction =====
    satisfy 'IP-01' by pumpSystem.pump.basal;
    satisfy 'IP-02' by pumpSystem.pump.bolus;
    satisfy 'IP-03' by pumpSystem.pump.receiver;
    satisfy 'IP-04' by pumpSystem.pump.basal;
    satisfy 'IP-05' by pumpSystem.pump.display;
    satisfy 'IP-06' by pumpSystem.pump.occlusion;
    satisfy 'IP-07' by pumpSystem.pump.safety;
    satisfy 'IP-08' by pumpSystem.pump.delivery;
    satisfy 'IP-09' by pumpSystem.pump.alerts;
    satisfy 'IP-10' by pumpSystem.pump.pairing;
    satisfy 'IP-11' by pumpSystem.pump.software;

    // ===== Verification =====
    part def TestSystem;

    verification def VerifyCase {
        subject pump : InsulinPump;
        objective { doc /* Verify the associated requirement. */ }
    }

    verification <'VC-IP-01'> verifyBasal : VerifyCase {
        objective { verify 'IP-01'; }
    }
    verification <'VC-IP-02'> verifyBolus : VerifyCase {
        objective { verify 'IP-02'; }
    }
    verification <'VC-IP-03'> verifyCgmReceive : VerifyCase {
        objective { verify 'IP-03'; }
    }
    verification <'VC-IP-04'> verifySuspend : VerifyCase {
        objective { verify 'IP-04'; }
    }
    verification <'VC-IP-05'> verifyDisplay : VerifyCase {
        objective { verify 'IP-05'; }
    }
    verification <'VC-IP-06'> verifyOcclusion : VerifyCase {
        objective { verify 'IP-06'; }
    }
    verification <'VC-IP-07'> verifySingleFault : VerifyCase {
        objective { verify 'IP-07'; }
    }
    verification <'VC-IP-08'> verifyAccuracy : VerifyCase {
        objective { verify 'IP-08'; }
    }
    verification <'VC-IP-09'> verifyWarning : VerifyCase {
        objective { verify 'IP-09'; }
    }
    verification <'VC-IP-10'> verifyPairing : VerifyCase {
        objective { verify 'IP-10'; }
    }
    verification <'VC-IP-11'> verifyProcess : VerifyCase {
        objective { verify 'IP-11'; }
    }
}
```