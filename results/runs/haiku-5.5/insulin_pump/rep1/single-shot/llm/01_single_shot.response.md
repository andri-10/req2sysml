```sysml
package AmbulatoryInsulinPumpModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def GlucoseReading;
    item def BolusRequest;
    item def PumpCommand;

    port def CgmPort {
        out item reading : GlucoseReading;
    }
    port def PatientInputPort {
        out item request : BolusRequest;
    }
    port def DevicePort {
        out item command : PumpCommand;
    }

    // ---------------- Component definitions ----------------
    part def CgmInterface {
        port cgmIn : ~CgmPort;
        attribute receptionInterval : DurationValue;
    }
    part def BasalDelivery {
        attribute suspendThreshold : Real;   // mg/dL
        attribute basalSuspended : Boolean;
    }
    part def BolusDelivery {
        port requestIn : ~PatientInputPort;
        attribute minBolus : Real;           // units
        attribute maxBolus : Real;           // units
        attribute deviation : Real;          // percent
    }
    part def OcclusionMonitor {
        attribute missedInsulin : Real;      // units
    }
    part def FaultSafety {
        attribute overDelivery : Real;       // units
    }
    part def ReservoirMonitor {
        attribute warningLeadTime : DurationValue;
    }
    part def CommandSecurity {
        port deviceIn : ~DevicePort;
        attribute pairedOnly : Boolean;
    }
    part def DisplayUnit;

    part def InsulinPump {
        part cgmInterface : CgmInterface;
        part basalDelivery : BasalDelivery;
        part bolusDelivery : BolusDelivery;
        part occlusionMonitor : OcclusionMonitor;
        part faultSafety : FaultSafety;
        part reservoirMonitor : ReservoirMonitor;
        part commandSecurity : CommandSecurity;
        part displayUnit : DisplayUnit;
    }

    // ---------------- External devices ----------------
    part def Cgm {
        port readingOut : CgmPort;
    }
    part def Smartphone {
        port commandOut : DevicePort;
    }
    part def Patient {
        port inputOut : PatientInputPort;
    }

    // ---------------- System structure ----------------
    part def InsulinPumpSystem {
        part pump : InsulinPump;
        part cgm : Cgm;
        part smartphone : Smartphone;
        part patient : Patient;

        connect cgm.readingOut to pump.cgmInterface.cgmIn;
        connect smartphone.commandOut to pump.commandSecurity.deviceIn;
        connect patient.inputOut to pump.bolusDelivery.requestIn;
    }

    part system : InsulinPumpSystem;

    // ---------------- Requirements ----------------
    requirement <'IP-01'> basalProfile {
        doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
    }

    requirement <'IP-02'> bolusRequest {
        doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
        subject requestSubject : BolusDelivery;
        attribute minRequestable : Real = 0.05;
        attribute maxRequestable : Real = 25.0;
        require constraint {
            requestSubject.minBolus >= minRequestable and requestSubject.maxBolus <= maxRequestable
        }
    }

    requirement <'IP-03'> glucoseReadingInterval {
        doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
        subject intervalSubject : CgmInterface;
        attribute maxReceptionInterval : DurationValue = 5 [min];
        require constraint {
            intervalSubject.receptionInterval <= maxReceptionInterval
        }
    }

    requirement <'IP-04'> basalSuspension {
        doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
        subject suspensionSubject : BasalDelivery;
        attribute glucoseThreshold : Real = 70.0;
        require constraint {
            suspensionSubject.suspendThreshold == glucoseThreshold
        }
    }

    requirement <'IP-05'> statusDisplay {
        doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
    }

    requirement <'IP-06'> occlusionDetection {
        doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
        subject occlusionSubject : OcclusionMonitor;
        attribute maxMissedInsulin : Real = 1.0;
        require constraint {
            occlusionSubject.missedInsulin <= maxMissedInsulin
        }
    }

    requirement <'IP-07'> singleFaultLimit {
        doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
        subject faultSubject : FaultSafety;
        attribute maxOverDelivery : Real = 0.5;
        require constraint {
            faultSubject.overDelivery <= maxOverDelivery
        }
    }

    requirement <'IP-08'> deliveryAccuracy {
        doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
        subject accuracySubject : BolusDelivery;
        attribute maxDeviation : Real = 5.0;
        require constraint {
            accuracySubject.deviation <= maxDeviation
        }
    }

    requirement <'IP-09'> depletionWarning {
        doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
        subject warningSubject : ReservoirMonitor;
        attribute minWarningLeadTime : DurationValue = 4 [h];
        require constraint {
            warningSubject.warningLeadTime >= minWarningLeadTime
        }
    }

    requirement <'IP-10'> pairedCommandsOnly {
        doc /* Only paired devices shall be able to send commands to the pump. */
    }

    requirement <'IP-11'> softwareLifecycleClassC {
        doc /* The pump software shall be developed according to IEC 62304 class C. */
    }

    // ---------------- Satisfaction ----------------
    satisfy basalProfile by system.pump.basalDelivery;
    satisfy bolusRequest by system.pump.bolusDelivery;
    satisfy glucoseReadingInterval by system.pump.cgmInterface;
    satisfy basalSuspension by system.pump.basalDelivery;
    satisfy statusDisplay by system.pump.displayUnit;
    satisfy occlusionDetection by system.pump.occlusionMonitor;
    satisfy singleFaultLimit by system.pump.faultSafety;
    satisfy deliveryAccuracy by system.pump.bolusDelivery;
    satisfy depletionWarning by system.pump.reservoirMonitor;
    satisfy pairedCommandsOnly by system.pump.commandSecurity;
    satisfy softwareLifecycleClassC by system.pump;

    // ---------------- Verification ----------------
    verification verifyBasalProfile {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify basalProfile;
        }
    }

    verification verifyBolusRequest {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify bolusRequest;
        }
    }

    verification verifyGlucoseReadingInterval {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify glucoseReadingInterval;
        }
    }

    verification verifyBasalSuspension {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify basalSuspension;
        }
    }

    verification verifyStatusDisplay {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify statusDisplay;
        }
    }

    verification verifyOcclusionDetection {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify occlusionDetection;
        }
    }

    verification verifySingleFaultLimit {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify singleFaultLimit;
        }
    }

    verification verifyDeliveryAccuracy {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify deliveryAccuracy;
        }
    }

    verification verifyDepletionWarning {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify depletionWarning;
        }
    }

    verification verifyPairedCommandsOnly {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify pairedCommandsOnly;
        }
    }

    verification verifySoftwareLifecycleClassC {
        subject testSubject : InsulinPumpSystem;
        objective {
            verify softwareLifecycleClassC;
        }
    }
}
```