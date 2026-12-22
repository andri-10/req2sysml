```sysml
package PublicDCFastChargingStation {

	import ScalarValues::*;
	import ISQ::*;
	import SI::*;

	// ---------- Requirements ----------

	requirement def MandatoryRequirement {
		doc /* Base definition for mandatory requirements (Priority M). */
		attribute priority : String = "M";
	}

	requirement def ShouldRequirement {
		doc /* Base definition for should-have requirements (Priority S). */
		attribute priority : String = "S";
	}

	requirement <'EVC-001'> authoriseSession : MandatoryRequirement {
		doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
		attribute priority : String = "M";
	}

	requirement <'EVC-002'> negotiateChargingParameters : MandatoryRequirement {
		doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
		attribute priority : String = "M";
	}

	requirement <'EVC-003'> dcChargingPower : MandatoryRequirement {
		doc /* The station shall deliver DC charging power of up to 150 kW. */
		attribute priority : String = "M";
		attribute maxPower : PowerValue = 150 [kW];
	}

	requirement <'EVC-004'> measureEnergy : MandatoryRequirement {
		doc /* The station shall measure the energy delivered in each session. */
		attribute priority : String = "M";
	}

	requirement <'EVC-005'> displaySessionState : MandatoryRequirement {
		doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
		attribute priority : String = "M";
	}

	requirement <'EVC-006'> reportToCPO : MandatoryRequirement {
		doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
		attribute priority : String = "M";
	}

	requirement <'EVC-007'> stopEnergyTransfer : MandatoryRequirement {
		doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
		attribute priority : String = "M";
	}

	requirement <'EVC-008'> insulationFaultInterrupt : MandatoryRequirement {
		doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
		attribute priority : String = "M";
		attribute maxResponseTime : TimeValue = 100 [ms];
	}

	requirement <'EVC-009'> meterCalibrationCompliance : MandatoryRequirement {
		doc /* The energy meter shall be calibration-law compliant (MID class B). */
		attribute priority : String = "M";
	}

	requirement <'EVC-010'> availability : MandatoryRequirement {
		doc /* The station shall achieve an availability of at least 97 % per calendar year. */
		attribute priority : String = "M";
		attribute minAvailability : Real = 0.97;
	}

	requirement <'EVC-011'> operatingTemperature : MandatoryRequirement {
		doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
		attribute priority : String = "M";
		attribute minAmbientTemp : TemperatureValue = -25 [celsius];
		attribute maxAmbientTemp : TemperatureValue = 45 [celsius];
	}

	requirement <'EVC-012'> secureCPOCommunication : MandatoryRequirement {
		doc /* Communication with the CPO back-end shall use TLS with client certificates. */
		attribute priority : String = "M";
	}

	requirement <'EVC-013'> multilingualInstructions : MandatoryRequirement {
		doc /* User instructions on the display shall be available in at least English and German. */
		attribute priority : String = "M";
	}

	// ---------- Port and interface definitions ----------

	port def GridConnectionPort;
	port def VehiclePort;
	port def CPOPort;
	port def UserInterfacePort;
	port def PaymentAuthPort;

	interface def ISO15118Interface {
		end port vehicleSide : VehiclePort;
		end port stationSide : VehiclePort;
	}

	interface def OCPPInterface {
		end port stationSide : CPOPort;
		end port backendSide : CPOPort;
	}

	// ---------- Structural definitions ----------

	item def ElectricalEnergy {
		attribute value : EnergyValue;
	}

	item def ChargingSession {
		attribute sessionId : String;
		attribute deliveredEnergy : EnergyValue;
		attribute elapsedTime : TimeValue;
		attribute stateOfCharge : Real;
	}

	item def AuthorisationToken {
		attribute tokenId : String;
		attribute kind : String; // "RFID" or "RemoteStart"
	}

	part def ExternalGrid {
		port gridPort : GridConnectionPort;
	}

	part def ExternalVehicle {
		port vehiclePort : VehiclePort;
	}

	part def CPOBackend {
		port cpoPort : CPOPort;
	}

	part def User {
		port uiPort : UserInterfacePort;
	}

	part def AuthorisationModule {
		port cpoPort : CPOPort;
		port userPort : UserInterfacePort;
	}

	part def ISO15118Controller {
		port vehiclePort : VehiclePort;
	}

	part def PowerConverter {
		port gridPort : GridConnectionPort;
		port vehiclePort : VehiclePort;
		attribute maxOutputPower : PowerValue = 150 [kW];
	}

	part def EnergyMeter {
		attribute calibrationClass : String = "MID class B";
	}

	part def SessionController {
		port cpoPort : CPOPort;
		port userPort : UserInterfacePort;
	}

	part def InsulationMonitor {
		attribute responseTimeLimit : TimeValue = 100 [ms];
	}

	part def StopControl {
		port userPort : UserInterfacePort;
	}

	part def Display {
		port uiPort : UserInterfacePort;
		attribute supportedLanguages : String[*] = ("English", "German");
	}

	part def OCPPGateway {
		port cpoPort : CPOPort;
		attribute protocolVersion : String = "OCPP 2.0.1";
	}

	part def TLSChannel {
		attribute requiresClientCertificate : Boolean = true;
	}

	part def ChargingStation {
		attribute availabilityTarget : Real = 0.97;
		attribute ambientMinTemp : TemperatureValue = -25 [celsius];
		attribute ambientMaxTemp : TemperatureValue = 45 [celsius];

		port gridPort : GridConnectionPort;
		port vehiclePort : VehiclePort;
		port cpoPort : CPOPort;
		port userPort : UserInterfacePort;

		part authorisationModule : AuthorisationModule;
		part iso15118Controller : ISO15118Controller;
		part powerConverter : PowerConverter;
		part energyMeter : EnergyMeter;
		part sessionController : SessionController;
		part insulationMonitor : InsulationMonitor;
		part stopControl : StopControl;
		part display : Display;
		part ocppGateway : OCPPGateway;
		part tlsChannel : TLSChannel;

		// Internal connections
		connect authorisationModule.cpoPort to ocppGateway.cpoPort;
		connect sessionController.cpoPort to ocppGateway.cpoPort;
		connect authorisationModule.userPort to userPort;
		connect stopControl.userPort to userPort;
		connect display.uiPort to userPort;
		connect sessionController.userPort to userPort;
		connect iso15118Controller.vehiclePort to vehiclePort;
		connect powerConverter.vehiclePort to vehiclePort;
		connect powerConverter.gridPort to gridPort;
		connect ocppGateway.cpoPort to cpoPort;
	}

	part def ChargingSystemContext {
		part station : ChargingStation;
		part grid : ExternalGrid;
		part vehicle : ExternalVehicle;
		part backend : CPOBackend;
		part user : User;

		connect station.gridPort to grid.gridPort;
		connect station.vehiclePort to vehicle.vehiclePort;
		connect station.cpoPort to backend.cpoPort;
		connect station.userPort to user.uiPort;
	}

	// ---------- Requirement satisfaction ----------

	part dcFastChargingStation : ChargingStation;

	satisfy requirement authoriseSession by dcFastChargingStation.authorisationModule;
	satisfy requirement negotiateChargingParameters by dcFastChargingStation.iso15118Controller;
	satisfy requirement dcChargingPower by dcFastChargingStation.powerConverter;
	satisfy requirement measureEnergy by dcFastChargingStation.energyMeter;
	satisfy requirement displaySessionState by dcFastChargingStation.display;
	satisfy requirement reportToCPO by dcFastChargingStation.ocppGateway;
	satisfy requirement stopEnergyTransfer by dcFastChargingStation.stopControl;
	satisfy requirement insulationFaultInterrupt by dcFastChargingStation.insulationMonitor;
	satisfy requirement meterCalibrationCompliance by dcFastChargingStation.energyMeter;
	satisfy requirement availability by dcFastChargingStation;
	satisfy requirement operatingTemperature by dcFastChargingStation;
	satisfy requirement secureCPOCommunication by dcFastChargingStation.tlsChannel;
	satisfy requirement multilingualInstructions by dcFastChargingStation.display;

	// ---------- Verification cases ----------

	verification def VerifyAuthorisation {
		subject station : ChargingStation;
		objective { doc /* Verify RFID and remote-start authorisation. */ }
	}

	verification def VerifyParameterNegotiation {
		subject station : ChargingStation;
		objective { doc /* Verify ISO 15118-2 negotiation precedes energy transfer. */ }
	}

	verification def VerifyPowerDelivery {
		subject station : ChargingStation;
		objective { doc /* Verify DC output power up to 150 kW. */ }
	}

	verification def VerifyEnergyMeasurement {
		subject station : ChargingStation;
		objective { doc /* Verify per-session energy measurement. */ }
	}

	verification def VerifyDisplay {
		subject station : ChargingStation;
		objective { doc /* Verify display shows SoC, energy and elapsed time. */ }
	}

	verification def VerifyOCPPReporting {
		subject station : ChargingStation;
		objective { doc /* Verify OCPP 2.0.1 session and meter reporting. */ }
	}

	verification def VerifyStopControl {
		subject station : ChargingStation;
		objective { doc /* Verify stop by RFID re-presentation or stop button. */ }
	}

	verification def VerifyInsulationResponse {
		subject station : ChargingStation;
		objective { doc /* Verify interruption within 100 ms of insulation fault. */ }
	}

	verification def VerifyMeterCompliance {
		subject station : ChargingStation;
		objective { doc /* Verify MID class B compliance of energy meter. */ }
	}

	verification def VerifyAvailability {
		subject station : ChargingStation;
		objective { doc /* Verify availability of at least 97 % per calendar year. */ }
	}

	verification def VerifyTemperatureRange {
		subject station : ChargingStation;
		objective { doc /* Verify operation from -25 °C to 45 °C ambient. */ }
	}

	verification def VerifyTLSCommunication {
		subject station : ChargingStation;
		objective { doc /* Verify TLS with client certificates on CPO link. */ }
	}

	verification def VerifyMultilingualDisplay {
		subject station : ChargingStation;
		objective { doc /* Verify English and German display instructions. */ }
	}

	verification authoriseSessionVerification : VerifyAuthorisation verifies requirement authoriseSession;
	verification negotiateVerification : VerifyParameterNegotiation verifies requirement negotiateChargingParameters;
	verification powerVerification : VerifyPowerDelivery verifies requirement dcChargingPower;
	verification energyVerification : VerifyEnergyMeasurement verifies requirement measureEnergy;
	verification displayVerification : VerifyDisplay verifies requirement displaySessionState;
	verification ocppVerification : VerifyOCPPReporting verifies requirement reportToCPO;
	verification stopVerification : VerifyStopControl verifies requirement stopEnergyTransfer;
	verification insulationVerification : VerifyInsulationResponse verifies requirement insulationFaultInterrupt;
	verification meterVerification : VerifyMeterCompliance verifies requirement meterCalibrationCompliance;
	verification availabilityVerification : VerifyAvailability verifies requirement availability;
	verification temperatureVerification : VerifyTemperatureRange verifies requirement operatingTemperature;
	verification tlsVerification : VerifyTLSCommunication verifies requirement secureCPOCommunication;
	verification multilingualVerification : VerifyMultilingualDisplay verifies requirement multilingualInstructions;
}
```