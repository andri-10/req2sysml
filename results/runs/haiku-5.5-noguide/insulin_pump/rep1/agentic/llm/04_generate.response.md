```sysml
package InsulinPumpModel {

	private import ScalarValues::*;

	// ============================================================
	// Items
	// ============================================================
	item def GlucoseReading;
	item def DoseCommand;
	item def DeliveryStatus;
	item def ResourceLevel;
	item def Alert;
	item def SafetyInterlock;
	item def PumpCommand;
	item def PatientInput;
	item def DisplayData;

	// ============================================================
	// Port definitions
	// Convention: a plain port usage is the provider (items flow out of its owner);
	// a conjugated (~) port usage is the consumer.
	// ============================================================
	port def GlucosePort { out item glucoseReading : GlucoseReading; }
	port def DosePort { out item doseCommand : DoseCommand; }
	port def DeliveryStatusPort { out item deliveryStatus : DeliveryStatus; }
	port def AlertPort { out item alert : Alert; }
	port def ResourceLevelPort { out item resourceLevel : ResourceLevel; }
	port def CommandPort { out item pumpCommand : PumpCommand; }
	port def InterlockPort { out item safetyInterlock : SafetyInterlock; }
	port def PatientInterfacePort {
		in item patientInput : PatientInput;
		out item displayData : DisplayData;
	}

	// ============================================================
	// Internal component definitions
	// ============================================================
	part def BasalDeliveryController {
		doc /* Computes the basal dose rate from the programmed 24-hour profile and suspends basal delivery when CGM glucose is below threshold. */
		attribute basalProfileDuration : Real = 24;     // hour
		attribute suspendGlucoseThreshold : Real = 70;  // mg/dL
		port glucoseIn : ~GlucosePort;
		port doseOut : DosePort;
	}

	part def BolusController {
		doc /* Validates patient and paired-device bolus requests against the permitted range, issues bolus dose commands and keeps the last bolus record. */
		attribute minBolusDose : Real = 0.05;  // unit
		attribute maxBolusDose : Real = 25;    // unit
		port userIn : PatientInterfacePort;
		port commandIn : ~CommandPort;
		port doseOut : DosePort;
		port displayOut : PatientInterfacePort;
	}

	part def InsulinDeliveryDriver {
		doc /* Drives the delivery mechanism for basal and bolus doses; reports delivered/programmed amounts and resource levels; stops when interlocked. */
		attribute deliveryAccuracyTolerance : Real = 5;  // %
		attribute minAccurateBolusVolume : Real = 1;     // unit
		port basalIn : ~DosePort;
		port bolusIn : ~DosePort;
		port interlockIn : ~InterlockPort;
		port statusOut : DeliveryStatusPort;
		port resourceOut : ResourceLevelPort;
	}

	part def OcclusionMonitor {
		doc /* Detects occlusion from delivery pressure and raises an alarm before more than 1 unit is missed. */
		attribute maxMissedInsulin : Real = 1;  // unit
		port statusIn : ~DeliveryStatusPort;
		port alarmOut : AlertPort;
	}

	part def SafetyMonitor {
		doc /* Independent monitor comparing delivered with programmed insulin; interlocks the driver on over-delivery. */
		attribute maxSingleFaultOverDelivery : Real = 0.5;  // unit
		port statusIn : ~DeliveryStatusPort;
		port interlockOut : InterlockPort;
	}

	part def CgmInterface {
		doc /* Receives CGM glucose readings at the 5-minute sampling interval and forwards them. */
		attribute glucoseSamplePeriod : Real = 5;  // minutes
		port cgmIn : ~GlucosePort;
		port glucoseOut : GlucosePort;
	}

	part def ResourceMonitor {
		doc /* Watches battery and reservoir levels and warns at least 4 hours before either is depleted. */
		attribute depletionWarningLeadTime : Real = 4;  // hour
		port levelIn : ~ResourceLevelPort;
		port alertOut : AlertPort;
	}

	part def PumpUserInterface {
		doc /* Presents remaining insulin, battery status, last bolus and alarms; relays patient bolus requests. */
		port patientIn : PatientInterfacePort;
		port bolusOut : ~PatientInterfacePort;
		port bolusDataIn : ~PatientInterfacePort;
		port resourceIn : ~ResourceLevelPort;
		port occlusionAlertIn : ~AlertPort;
		port resourceAlertIn : ~AlertPort;
	}

	part def CommandGateway {
		doc /* Accepts commands only from paired devices and routes accepted commands to the controllers. */
		port externalIn : ~CommandPort;
		port commandOut : CommandPort;
	}

	// ============================================================
	// Root system of interest
	// ============================================================
	part def InsulinPump {
		doc /* Root logical system of interest; owns the pump software and the IEC 62304 class C development obligation. */
		attribute softwareSafetyClass : String = "IEC 62304 class C";

		part basalDeliveryController : BasalDeliveryController;
		part bolusController : BolusController;
		part insulinDeliveryDriver : InsulinDeliveryDriver;
		part occlusionMonitor : OcclusionMonitor;
		part safetyMonitor : SafetyMonitor;
		part cgmInterface : CgmInterface;
		part resourceMonitor : ResourceMonitor;
		part pumpUserInterface : PumpUserInterface;
		part commandGateway : CommandGateway;

		// Internal connections
		connect cgmInterface.glucoseOut to basalDeliveryController.glucoseIn;
		connect pumpUserInterface.bolusOut to bolusController.userIn;
		connect bolusController.displayOut to pumpUserInterface.bolusDataIn;
		connect commandGateway.commandOut to bolusController.commandIn;
		connect basalDeliveryController.doseOut to insulinDeliveryDriver.basalIn;
		connect bolusController.doseOut to insulinDeliveryDriver.bolusIn;
		connect safetyMonitor.interlockOut to insulinDeliveryDriver.interlockIn;
		connect insulinDeliveryDriver.statusOut to occlusionMonitor.statusIn;
		connect insulinDeliveryDriver.statusOut to safetyMonitor.statusIn;
		connect occlusionMonitor.alarmOut to pumpUserInterface.occlusionAlertIn;
		connect insulinDeliveryDriver.resourceOut to resourceMonitor.levelIn;
		connect insulinDeliveryDriver.resourceOut to pumpUserInterface.resourceIn;
		connect resourceMonitor.alertOut to pumpUserInterface.resourceAlertIn;
	}

	// ============================================================
	// External actor and element definitions
	// ============================================================
	part def Patient {
		doc /* External actor who requests boluses, programs the profile and reads the display. */
		port patientPort : ~PatientInterfacePort;
	}

	part def CgmSensor {
		doc /* External continuous glucose monitor producing glucose readings. */
		port glucoseOut : GlucosePort;
	}

	part def PairedDevice {
		doc /* External paired device (controller or phone) that sends commands to the pump. */
		port commandOut : CommandPort;
	}

	// ============================================================
	// System context
	// ============================================================
	part def InsulinPumpSystem {
		doc /* Pump together with its external actors and their connections. */
		part insulinPump : InsulinPump;
		part patient : Patient;
		part cgmSensor : CgmSensor;
		part pairedDevice : PairedDevice;

		connect cgmSensor.glucoseOut to insulinPump.cgmInterface.cgmIn;
		connect patient.patientPort to insulinPump.pumpUserInterface.patientIn;
		connect pairedDevice.commandOut to insulinPump.commandGateway.externalIn;
	}

	part insulinPumpSystem : InsulinPumpSystem;

	// ============================================================
	// Requirements
	// ============================================================
	requirement <'IP-01'> basalProfile {
		doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.basalDeliveryController.basalProfileDuration == 24
		}
	}

	requirement <'IP-02'> bolusDoseRange {
		doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.bolusController.minBolusDose == 0.05 and
			sut.insulinPump.bolusController.maxBolusDose == 25
		}
	}

	requirement <'IP-03'> cgmReadingInterval {
		doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.cgmInterface.glucoseSamplePeriod == 5
		}
	}

	requirement <'IP-04'> lowGlucoseSuspend {
		doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.basalDeliveryController.suspendGlucoseThreshold == 70
		}
	}

	requirement <'IP-05'> pumpDisplay {
		doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
	}

	requirement <'IP-06'> occlusionAlarm {
		doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.occlusionMonitor.maxMissedInsulin <= 1
		}
	}

	requirement <'IP-07'> singleFaultOverDelivery {
		doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.safetyMonitor.maxSingleFaultOverDelivery <= 0.5
		}
	}

	requirement <'IP-08'> deliveryAccuracy {
		doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.insulinDeliveryDriver.deliveryAccuracyTolerance == 5 and
			sut.insulinPump.insulinDeliveryDriver.minAccurateBolusVolume >= 1
		}
	}

	requirement <'IP-09'> depletionWarning {
		doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
		subject sut : InsulinPumpSystem;
		require constraint {
			sut.insulinPump.resourceMonitor.depletionWarningLeadTime >= 4
		}
	}

	requirement <'IP-10'> pairedCommandsOnly {
		doc /* Only paired devices shall be able to send commands to the pump. */
	}

	requirement <'IP-11'> iec62304ClassC {
		doc /* The pump software shall be developed according to IEC 62304 class C. */
	}

	// ============================================================
	// Allocations (satisfy)
	// ============================================================
	satisfy basalProfile by insulinPumpSystem.insulinPump.basalDeliveryController;
	satisfy bolusDoseRange by insulinPumpSystem.insulinPump.bolusController;
	satisfy cgmReadingInterval by insulinPumpSystem.insulinPump.cgmInterface;
	satisfy lowGlucoseSuspend by insulinPumpSystem.insulinPump.basalDeliveryController;
	satisfy pumpDisplay by insulinPumpSystem.insulinPump.pumpUserInterface;
	satisfy occlusionAlarm by insulinPumpSystem.insulinPump.occlusionMonitor;
	satisfy singleFaultOverDelivery by insulinPumpSystem.insulinPump.safetyMonitor;
	satisfy deliveryAccuracy by insulinPumpSystem.insulinPump.insulinDeliveryDriver;
	satisfy depletionWarning by insulinPumpSystem.insulinPump.resourceMonitor;
	satisfy pairedCommandsOnly by insulinPumpSystem.insulinPump.commandGateway;
	satisfy iec62304ClassC by insulinPumpSystem.insulinPump;

	// ============================================================
	// Verification cases
	// ============================================================
	verification verifyBasalProfile {
		doc /* Method: test. Load a 24-hour profile and confirm the delivered basal rate per hour matches the programmed profile. */
		subject sut : InsulinPumpSystem;
		objective { verify basalProfile; }
	}

	verification verifyBolusRange {
		doc /* Method: test. Request boluses at 0.049, 0.05, 25 and 25.01 units and confirm acceptance only within range. */
		subject sut : InsulinPumpSystem;
		objective { verify bolusDoseRange; }
	}

	verification verifyCgmInterval {
		doc /* Method: test. Feed CGM readings and confirm the pump samples every 5 minutes. */
		subject sut : InsulinPumpSystem;
		objective { verify cgmReadingInterval; }
	}

	verification verifyLowGlucoseSuspend {
		doc /* Method: test. Inject glucose values at 69, 70 and 71 mg/dL and confirm basal delivery is suspended below 70 mg/dL. */
		subject sut : InsulinPumpSystem;
		objective { verify lowGlucoseSuspend; }
	}

	verification verifyDisplay {
		doc /* Method: inspection. Inspect the UI screens to confirm remaining insulin, battery status and last bolus are shown. */
		subject sut : InsulinPumpSystem;
		objective { verify pumpDisplay; }
	}

	verification verifyOcclusionDetection {
		doc /* Method: analysis. Analyse worst-case delivery rate and detection latency to show the alarm occurs before more than 1 unit is missed, then confirm with occlusion fault-injection tests. */
		subject sut : InsulinPumpSystem;
		objective { verify occlusionAlarm; }
	}

	verification verifySingleFaultOverDelivery {
		doc /* Method: analysis. FMEA of single faults showing over-delivery is at most 0.5 units, supported by fault-injection tests of the interlock path. */
		subject sut : InsulinPumpSystem;
		objective { verify singleFaultOverDelivery; }
	}

	verification verifyDeliveryAccuracy {
		doc /* Method: test. Deliver boluses of 1 unit or more on a calibrated rig and confirm each is within ±5 % of the commanded volume. */
		subject sut : InsulinPumpSystem;
		objective { verify deliveryAccuracy; }
	}

	verification verifyDepletionWarning {
		doc /* Method: test. Simulate battery and reservoir depletion and confirm the warning is raised at least 4 hours before depletion. */
		subject sut : InsulinPumpSystem;
		objective { verify depletionWarning; }
	}

	verification verifyPairingAccess {
		doc /* Method: test. Send commands from paired and unpaired devices and confirm only paired commands are accepted. */
		subject sut : InsulinPumpSystem;
		objective { verify pairedCommandsOnly; }
	}

	verification verifyIec62304Process {
		doc /* Method: inspection. Audit the software development records for IEC 62304 class C compliance. */
		subject sut : InsulinPumpSystem;
		objective { verify iec62304ClassC; }
	}
}
```