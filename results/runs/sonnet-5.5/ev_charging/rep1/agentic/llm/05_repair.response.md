```sysml
package DcChargingStationModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def RfidCardId;
    item def AuthorisationRequest;
    item def RemoteStartCommand;
    item def SessionEvent;
    item def MeterValues;
    item def ChargingParameters;
    item def VehicleStatus;
    item def PowerSetpoint;
    item def ContactorCommand;
    item def InsulationFaultSignal;
    item def SessionDisplayData;
    item def StopRequest;
    item def Iso15118Message;
    item def AcPower;
    item def DcPower;
    item def OcppMessage;
    item def UserInformation;
    item def ButtonPress;

    // ---------------- Port definitions ----------------
    port def AuthPort { inout item request : AuthorisationRequest; }
    port def BackendCtrlPort {
        inout item remoteStart : RemoteStartCommand;
        inout item sessionEvent : SessionEvent;
        inout item meterValues : MeterValues;
    }
    port def VehicleCtrlPort {
        inout item parameters : ChargingParameters;
        inout item status : VehicleStatus;
    }
    port def PowerCtrlPort { inout item setpoint : PowerSetpoint; }
    port def SwitchCtrlPort { inout item command : ContactorCommand; }
    port def MeterDataPort { inout item values : MeterValues; }
    port def FaultPort { inout item fault : InsulationFaultSignal; }
    port def DisplayPort { inout item displayData : SessionDisplayData; }
    port def StopPort { inout item stopRequest : StopRequest; }
    port def CardPort { inout item cardId : RfidCardId; }
    port def VehicleLinkPort { inout item linkMessage : Iso15118Message; }
    port def AcPowerPort { inout item power : AcPower; }
    port def DcPowerPort { inout item power : DcPower; }
    port def BackendLinkPort { inout item linkMessage : OcppMessage; }
    port def UserIoPort {
        inout item information : UserInformation;
        inout item button : ButtonPress;
    }

    // ---------------- Interface definitions ----------------
    interface def AuthInterface { end sourceEnd : AuthPort; end targetEnd : AuthPort; }
    interface def BackendCtrlInterface { end sourceEnd : BackendCtrlPort; end targetEnd : BackendCtrlPort; }
    interface def VehicleCtrlInterface { end sourceEnd : VehicleCtrlPort; end targetEnd : VehicleCtrlPort; }
    interface def PowerCtrlInterface { end sourceEnd : PowerCtrlPort; end targetEnd : PowerCtrlPort; }
    interface def SwitchCtrlInterface { end sourceEnd : SwitchCtrlPort; end targetEnd : SwitchCtrlPort; }
    interface def MeterDataInterface { end sourceEnd : MeterDataPort; end targetEnd : MeterDataPort; }
    interface def FaultInterface { end sourceEnd : FaultPort; end targetEnd : FaultPort; }
    interface def DisplayInterface { end sourceEnd : DisplayPort; end targetEnd : DisplayPort; }
    interface def StopInterface { end sourceEnd : StopPort; end targetEnd : StopPort; }
    interface def CardInterface { end sourceEnd : CardPort; end targetEnd : CardPort; }
    interface def VehicleLinkInterface { end sourceEnd : VehicleLinkPort; end targetEnd : VehicleLinkPort; }
    interface def AcPowerInterface { end sourceEnd : AcPowerPort; end targetEnd : AcPowerPort; }
    interface def DcPowerInterface { end sourceEnd : DcPowerPort; end targetEnd : DcPowerPort; }
    interface def BackendLinkInterface { end sourceEnd : BackendLinkPort; end targetEnd : BackendLinkPort; }
    interface def UserIoInterface { end sourceEnd : UserIoPort; end targetEnd : UserIoPort; }

    // ---------------- Component definitions ----------------
    part def StationController {
        port authIn : AuthPort;
        port remoteCmdIn : BackendCtrlPort;
        port sessionEventOut : BackendCtrlPort;
        port vehicleCtrl : VehicleCtrlPort;
        port powerCtrl : PowerCtrlPort;
        port contactorCtrl : SwitchCtrlPort;
        port meterIn : MeterDataPort;
        port faultIn : FaultPort;
        port uiOut : DisplayPort;
        port stopIn : StopPort;
    }

    part def RfidReader {
        port cardIn : CardPort;
        port authOut : AuthPort;
    }

    part def VehicleCommunicationController {
        port ctrlPort : VehicleCtrlPort;
        port evLink : VehicleLinkPort;
        attribute protocolStandard : String = "ISO 15118-2";
    }

    part def PowerConverter {
        port gridIn : AcPowerPort;
        port ctrlIn : PowerCtrlPort;
        port dcOut : DcPowerPort;
        attribute maxDcPower : PowerValue = 150 [kW];
    }

    part def EnergyMeter {
        port dcIn : DcPowerPort;
        port dcOut : DcPowerPort;
        port dataOut : MeterDataPort;
        attribute accuracyClass : String = "MID class B";
    }

    part def InsulationMonitor {
        port dcSense : DcPowerPort;
        port faultToContactor : FaultPort;
        port faultToController : FaultPort;
        attribute maxInterruptionTime : DurationValue = 0.1 [s];
    }

    part def ContactorUnit {
        port dcIn : DcPowerPort;
        port dcOut : DcPowerPort;
        port cmdIn : SwitchCtrlPort;
        port faultIn : FaultPort;
    }

    part def BackendCommunicationUnit {
        port ctrlPort : BackendCtrlPort;
        port cpoLink : BackendLinkPort;
        attribute protocolStandard : String = "OCPP 2.0.1";
        attribute transportSecurity : String = "TLS with client certificates";
    }

    part def UserInterface {
        port displayIn : DisplayPort;
        port stopOut : StopPort;
        port userIo : UserIoPort;
        attribute supportedLanguages : String = "English, German";
    }

    // External parts
    part def Driver {
        port cardOut : CardPort;
        port userIo : UserIoPort;
    }
    part def ElectricVehicle {
        port commLink : VehicleLinkPort;
        port dcIn : DcPowerPort;
    }
    part def CpoBackend {
        port stationLink : BackendLinkPort;
    }
    part def GridSupply {
        port acOut : AcPowerPort;
    }

    // ---------------- System ----------------
    part def DcChargingStation {
        // Ambient range in degrees Celsius (plain Real, no predefined unit)
        attribute minAmbientTemperature : Real = -25;
        attribute maxAmbientTemperature : Real = 45;
        // Availability in percent (plain Real)
        attribute minAnnualAvailability : Real = 97;
        attribute annualAvailability : Real;

        part stationController : StationController;
        part rfidReader : RfidReader;
        part vehicleComm : VehicleCommunicationController;
        part powerConverter : PowerConverter;
        part energyMeter : EnergyMeter;
        part insulationMonitor : InsulationMonitor;
        part contactorUnit : ContactorUnit;
        part backendComm : BackendCommunicationUnit;
        part userInterface : UserInterface;

        interface readerToController : AuthInterface connect
            sourceEnd ::> rfidReader.authOut to targetEnd ::> stationController.authIn;
        connect backendComm.ctrlPort to stationController.remoteCmdIn;
        connect stationController.sessionEventOut to backendComm.ctrlPort;
        connect stationController.vehicleCtrl to vehicleComm.ctrlPort;
        connect stationController.powerCtrl to powerConverter.ctrlIn;
        connect powerConverter.dcOut to energyMeter.dcIn;
        connect energyMeter.dcOut to contactorUnit.dcIn;
        connect energyMeter.dataOut to stationController.meterIn;
        connect stationController.contactorCtrl to contactorUnit.cmdIn;
        connect insulationMonitor.faultToContactor to contactorUnit.faultIn;
        connect insulationMonitor.faultToController to stationController.faultIn;
        connect stationController.uiOut to userInterface.displayIn;
        connect userInterface.stopOut to stationController.stopIn;
    }

    part dcChargingStation : DcChargingStation;

    part driver : Driver;
    part electricVehicle : ElectricVehicle;
    part cpoBackend : CpoBackend;
    part gridSupply : GridSupply;

    // External connections
    connect driver.cardOut to dcChargingStation.rfidReader.cardIn;
    connect dcChargingStation.backendComm.cpoLink to cpoBackend.stationLink;
    connect dcChargingStation.vehicleComm.evLink to electricVehicle.commLink;
    connect gridSupply.acOut to dcChargingStation.powerConverter.gridIn;
    connect dcChargingStation.contactorUnit.dcOut to electricVehicle.dcIn;
    connect driver.userIo to dcChargingStation.userInterface.userIo;

    // ---------------- Requirements ----------------
    requirement <'EVC-001'> authorisationMethods {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }

    requirement <'EVC-002'> vehicleParameterNegotiation {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }

    requirement <'EVC-003'> dcChargingPower {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        subject converter : PowerConverter;
        attribute maxPowerLimit : PowerValue = 150 [kW];
        require constraint { converter.maxDcPower <= maxPowerLimit }
    }

    requirement <'EVC-004'> energyMeasurement {
        doc /* The station shall measure the energy delivered in each session. */
    }

    requirement <'EVC-005'> sessionDisplay {
        doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
    }

    requirement <'EVC-006'> backendReporting {
        doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
    }

    requirement <'EVC-007'> sessionStop {
        doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
    }

    requirement <'EVC-008'> insulationFaultInterruption {
        doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
        subject monitor : InsulationMonitor;
        attribute interruptionLimit : DurationValue = 0.1 [s];
        require constraint { monitor.maxInterruptionTime <= interruptionLimit }
    }

    requirement <'EVC-009'> meterCompliance {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
    }

    requirement <'EVC-010'> stationAvailability {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        subject station : DcChargingStation;
        attribute requiredAvailability : Real = 97;
        require constraint { station.annualAvailability >= requiredAvailability }
    }

    requirement <'EVC-011'> ambientTemperatureRange {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        subject station : DcChargingStation;
        attribute requiredMinTemperature : Real = -25;
        attribute requiredMaxTemperature : Real = 45;
        require constraint { station.minAmbientTemperature <= requiredMinTemperature }
        require constraint { station.maxAmbientTemperature >= requiredMaxTemperature }
    }

    requirement <'EVC-012'> backendSecurity {
        doc /* Communication with the CPO back-end shall use TLS with client certificates. */
    }

    requirement <'EVC-013'> displayLanguages {
        doc /* User instructions on the display shall be available in at least English and German. */
    }

    // ---------------- Satisfaction ----------------
    satisfy authorisationMethods by dcChargingStation.stationController;
    satisfy authorisationMethods by dcChargingStation.rfidReader;
    satisfy vehicleParameterNegotiation by dcChargingStation.vehicleComm;
    satisfy dcChargingPower by dcChargingStation.powerConverter;
    satisfy energyMeasurement by dcChargingStation.energyMeter;
    satisfy sessionDisplay by dcChargingStation.userInterface;
    satisfy backendReporting by dcChargingStation.backendComm;
    satisfy sessionStop by dcChargingStation.stationController;
    satisfy insulationFaultInterruption by dcChargingStation.insulationMonitor;
    satisfy insulationFaultInterruption by dcChargingStation.contactorUnit;
    satisfy meterCompliance by dcChargingStation.energyMeter;
    satisfy stationAvailability by dcChargingStation;
    satisfy ambientTemperatureRange by dcChargingStation;
    satisfy backendSecurity by dcChargingStation.backendComm;
    satisfy displayLanguages by dcChargingStation.userInterface;

    // ---------------- Verification ----------------
    verification verifyAuthorisation {
        doc /* Test: start sessions with a valid RFID card and with a remote start command from a CPO simulator; verify invalid cards are rejected. */
        subject testSubject : DcChargingStation;
        objective { verify authorisationMethods; }
    }

    verification verifyIso15118Negotiation {
        doc /* Test: conformance test against an ISO 15118-2 vehicle simulator; verify no energy transfer before negotiation completes. */
        subject testSubject : DcChargingStation;
        objective { verify vehicleParameterNegotiation; }
    }

    verification verifyMaxPower {
        doc /* Test: load-bank test delivering 150 kW DC and checking output does not exceed the limit. */
        subject testSubject : DcChargingStation;
        objective { verify dcChargingPower; }
    }

    verification verifyEnergyMeasurement {
        doc /* Test and inspection: compare metered energy with a reference meter; check MID class B conformity certificate. */
        subject testSubject : DcChargingStation;
        objective {
            verify energyMeasurement;
            verify meterCompliance;
        }
    }

    verification verifyDisplayContent {
        doc /* Demonstration: run a session and check displayed SoC, energy, elapsed time and instructions in English and German. */
        subject testSubject : DcChargingStation;
        objective {
            verify sessionDisplay;
            verify displayLanguages;
        }
    }

    verification verifyOcppReporting {
        doc /* Test: check session start, stop and meter value messages against an OCPP 2.0.1 test server. */
        subject testSubject : DcChargingStation;
        objective { verify backendReporting; }
    }

    verification verifyStopTriggers {
        doc /* Test: stop the session by re-presenting the card and by the stop button; verify energy transfer ceases. */
        subject testSubject : DcChargingStation;
        objective { verify sessionStop; }
    }

    verification verifyInsulationFaultResponse {
        doc /* Test: inject an insulation fault and measure time from detection to current interruption (<= 100 ms). */
        subject testSubject : DcChargingStation;
        objective { verify insulationFaultInterruption; }
    }

    verification verifyAvailability {
        doc /* Analysis: reliability and availability analysis (FMEA, MTBF/MTTR) showing >= 97 % per year; confirmed with field data. */
        subject testSubject : DcChargingStation;
        objective { verify stationAvailability; }
    }

    verification verifyTemperatureRange {
        doc /* Test: climatic chamber test at -25 °C and 45 °C with functional charging checks. */
        subject testSubject : DcChargingStation;
        objective { verify ambientTemperatureRange; }
    }

    verification verifyTlsSecurity {
        doc /* Test: verify the connection is refused without a valid client certificate and that TLS is established with one. */
        subject testSubject : DcChargingStation;
        objective { verify backendSecurity; }
    }
}
```