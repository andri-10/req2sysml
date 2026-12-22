```sysml
package DcChargingStationModel {
    private import ScalarValues::*;

    // ===== Items =====
    item def AuthRequest;
    item def StopCommand;
    item def RemoteStartCommand;
    item def SessionEvent;
    item def MeterValue;
    item def ChargeParameters;
    item def VehicleStatus;
    item def PowerSetpoint;
    item def ContactorCommand;
    item def DisplayContent;
    item def FaultSignal;
    item def OcppMessage;
    item def Iso15118Message;
    item def DcPower;

    // ===== Port definitions =====
    port def AuthPort { out item authRequest : AuthRequest; }
    port def StopCommandPort { out item stopCommand : StopCommand; }
    port def SessionDataPort {
        inout item remoteStartCommand : RemoteStartCommand;
        inout item sessionEvent : SessionEvent;
        inout item meterValue : MeterValue;
    }
    port def ChargeParamPort {
        inout item chargeParameters : ChargeParameters;
        inout item vehicleStatus : VehicleStatus;
    }
    port def PowerControlPort {
        out item powerSetpoint : PowerSetpoint;
        out item contactorCommand : ContactorCommand;
    }
    port def MeterDataPort { out item meterValue : MeterValue; }
    port def DisplayDataPort { out item displayContent : DisplayContent; }
    port def FaultSignalPort { out item faultSignal : FaultSignal; }
    port def CpoLinkPort { inout item ocppMessage : OcppMessage; }
    port def VehicleLinkPort { inout item iso15118Message : Iso15118Message; }
    port def DcPowerPort { out item dcPower : DcPower; }

    // ===== Interface definitions =====
    interface def AuthInterface { end source : AuthPort; end target : ~AuthPort; }
    interface def StopCommandInterface { end source : StopCommandPort; end target : ~StopCommandPort; }
    interface def SessionDataInterface { end a : SessionDataPort; end b : SessionDataPort; }
    interface def ChargeParamInterface { end a : ChargeParamPort; end b : ChargeParamPort; }
    interface def PowerControlInterface { end source : PowerControlPort; end target : ~PowerControlPort; }
    interface def MeterDataInterface { end source : MeterDataPort; end target : ~MeterDataPort; }
    interface def DisplayDataInterface { end source : DisplayDataPort; end target : ~DisplayDataPort; }
    interface def FaultSignalInterface { end source : FaultSignalPort; end target : ~FaultSignalPort; }
    interface def CpoLinkInterface { end a : CpoLinkPort; end b : CpoLinkPort; }
    interface def VehicleLinkInterface { end a : VehicleLinkPort; end b : VehicleLinkPort; }
    interface def DcPowerInterface { end source : DcPowerPort; end target : ~DcPowerPort; }

    // ===== Part definitions =====
    part def StationController {
        doc /* Coordinates session lifecycle: authorisation decision, start/stop sequencing, parameter handoff, session data aggregation and availability supervision. */
        port authIn : ~AuthPort;
        port stopIn : ~StopCommandPort;
        port backendPort : SessionDataPort;
        port vehiclePort : ChargeParamPort;
        port powerCtrl : PowerControlPort;
        port meterIn : ~MeterDataPort;
        port displayOut : DisplayDataPort;
        port faultIn : ~FaultSignalPort;
        attribute availabilityTarget : Real = 97; // percent per calendar year (EVC-010)
    }

    part def RfidReader {
        doc /* Reads RFID cards for authorisation and for stopping a session. */
        port authOut : AuthPort;
    }

    part def StopButton {
        doc /* Physical button the user presses to stop energy transfer. */
        port stopOut : StopCommandPort;
    }

    part def UserDisplay {
        doc /* Shows state of charge, delivered energy, elapsed time and user instructions in English and German. */
        port displayIn : ~DisplayDataPort;
        attribute supportedLanguageCount : Integer = 2;
    }

    part def BackendGateway {
        doc /* OCPP 2.0.1 client over TLS with client certificates. */
        port controllerPort : SessionDataPort;
        port cpoLink : CpoLinkPort;
    }

    part def VehicleCommController {
        doc /* ISO 15118-2 communication and charging parameter negotiation. */
        port controllerPort : ChargeParamPort;
        port vehicleLink : VehicleLinkPort;
    }

    part def PowerModule {
        doc /* AC/DC conversion and output contactors delivering up to 150 kW DC. */
        port ctrlIn : ~PowerControlPort;
        port faultCmdIn : ~FaultSignalPort;
        port dcOut : DcPowerPort;
        attribute maxDcPower : Real = 150;          // kW (EVC-003)
        attribute faultInterruptTime : Real = 100;  // ms (EVC-008)
    }

    part def InsulationMonitor {
        doc /* Monitors DC insulation resistance and raises a fault signal on insulation fault. */
        port faultToPower : FaultSignalPort;
        port faultToController : FaultSignalPort;
    }

    part def EnergyMeter {
        doc /* MID class B compliant meter measuring energy delivered per session. */
        port meterOut : MeterDataPort;
        attribute accuracyClass : String = "MID class B";
    }

    part def EnclosureThermal {
        doc /* Enclosure and thermal management for the ambient operating range. */
        attribute minAmbientTemp : Real = -25; // degC (EVC-011)
        attribute maxAmbientTemp : Real = 45;  // degC (EVC-011)
    }

    part def CpoBackend {
        doc /* External CPO back-end system. */
        port stationLink : CpoLinkPort;
    }

    part def ElectricVehicle {
        doc /* External vehicle being charged. */
        port stationLink : VehicleLinkPort;
        port dcIn : ~DcPowerPort;
    }

    part def DcChargingStation {
        doc /* DC fast-charging station delivering up to 150 kW. */
        part stationController : StationController;
        part rfidReader : RfidReader;
        part stopButton : StopButton;
        part userDisplay : UserDisplay;
        part backendGateway : BackendGateway;
        part vehicleCommController : VehicleCommController;
        part powerModule : PowerModule;
        part insulationMonitor : InsulationMonitor;
        part energyMeter : EnergyMeter;
        part enclosureThermal : EnclosureThermal;

        interface rfidToController : AuthInterface
            connect source ::> rfidReader.authOut to target ::> stationController.authIn;
        interface stopButtonToController : StopCommandInterface
            connect source ::> stopButton.stopOut to target ::> stationController.stopIn;
        interface controllerToGateway : SessionDataInterface
            connect a ::> stationController.backendPort to b ::> backendGateway.controllerPort;
        interface controllerToVehicleComm : ChargeParamInterface
            connect a ::> stationController.vehiclePort to b ::> vehicleCommController.controllerPort;
        interface controllerToPower : PowerControlInterface
            connect source ::> stationController.powerCtrl to target ::> powerModule.ctrlIn;
        interface meterToController : MeterDataInterface
            connect source ::> energyMeter.meterOut to target ::> stationController.meterIn;
        interface controllerToDisplay : DisplayDataInterface
            connect source ::> stationController.displayOut to target ::> userDisplay.displayIn;
        interface faultToPowerModule : FaultSignalInterface
            connect source ::> insulationMonitor.faultToPower to target ::> powerModule.faultCmdIn;
        interface faultToStationController : FaultSignalInterface
            connect source ::> insulationMonitor.faultToController to target ::> stationController.faultIn;
    }

    // ===== System and environment =====
    part dcChargingStation : DcChargingStation;
    part cpoBackend : CpoBackend;
    part electricVehicle : ElectricVehicle;

    part operationalContext {
        interface gatewayToCpo : CpoLinkInterface
            connect a ::> dcChargingStation.backendGateway.cpoLink to b ::> cpoBackend.stationLink;
        interface vehicleCommToVehicle : VehicleLinkInterface
            connect a ::> dcChargingStation.vehicleCommController.vehicleLink to b ::> electricVehicle.stationLink;
        interface powerToVehicle : DcPowerInterface
            connect source ::> dcChargingStation.powerModule.dcOut to target ::> electricVehicle.dcIn;
    }

    // ===== Requirements =====
    requirement <'EVC-001'> authorisation {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }
    requirement <'EVC-002'> parameterNegotiation {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }
    requirement <'EVC-003'> dcChargingPower {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        subject powerModule : PowerModule;
        require constraint { powerModule.maxDcPower <= 150 }
    }
    requirement <'EVC-004'> sessionEnergyMeasurement {
        doc /* The station shall measure the energy delivered in each session. */
    }
    requirement <'EVC-005'> displayChargingInfo {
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
        subject powerModule : PowerModule;
        require constraint { powerModule.faultInterruptTime <= 100 }
    }
    requirement <'EVC-009'> meterCompliance {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
    }
    requirement <'EVC-010'> availability {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        subject stationController : StationController;
        require constraint { stationController.availabilityTarget >= 97 }
    }
    requirement <'EVC-011'> ambientTemperatureRange {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        subject enclosureThermal : EnclosureThermal;
        require constraint { enclosureThermal.minAmbientTemp >= -25 }
        require constraint { enclosureThermal.maxAmbientTemp <= 45 }
    }
    requirement <'EVC-012'> backendTls {
        doc /* Communication with the CPO back-end shall use TLS with client certificates. */
    }
    requirement <'EVC-013'> displayLanguages {
        doc /* User instructions on the display shall be available in at least English and German. */
    }

    // ===== Allocations (satisfy) =====
    satisfy authorisation by dcChargingStation.stationController;
    satisfy authorisation by dcChargingStation.rfidReader;
    satisfy parameterNegotiation by dcChargingStation.vehicleCommController;
    satisfy dcChargingPower by dcChargingStation.powerModule;
    satisfy sessionEnergyMeasurement by dcChargingStation.energyMeter;
    satisfy displayChargingInfo by dcChargingStation.userDisplay;
    satisfy backendReporting by dcChargingStation.backendGateway;
    satisfy sessionStop by dcChargingStation.stationController;
    satisfy sessionStop by dcChargingStation.stopButton;
    satisfy insulationFaultInterruption by dcChargingStation.insulationMonitor;
    satisfy insulationFaultInterruption by dcChargingStation.powerModule;
    satisfy meterCompliance by dcChargingStation.energyMeter;
    satisfy availability by dcChargingStation.stationController;
    satisfy ambientTemperatureRange by dcChargingStation.enclosureThermal;
    satisfy backendTls by dcChargingStation.backendGateway;
    satisfy displayLanguages by dcChargingStation.userDisplay;

    // ===== Verification cases =====
    verification def AuthorisationTest {
        doc /* Method: test. Start sessions using an RFID card and using a remote start command from a simulated CPO back-end. */
        subject testSubject : DcChargingStation;
        objective { verify authorisation; }
    }
    verification def Iso15118Conformance {
        doc /* Method: test. ISO 15118-2 conformance tests with a vehicle simulator, confirming negotiation precedes energy transfer. */
        subject testSubject : DcChargingStation;
        objective { verify parameterNegotiation; }
    }
    verification def MaxPowerTest {
        doc /* Method: test. Measure DC output at full load with an electronic load; verify 150 kW is delivered and not exceeded. */
        subject testSubject : DcChargingStation;
        objective { verify dcChargingPower; }
    }
    verification def SessionEnergyMeasurementTest {
        doc /* Method: test. Compare per-session energy against a reference meter. */
        subject testSubject : DcChargingStation;
        objective { verify sessionEnergyMeasurement; }
    }
    verification def DisplayContentDemo {
        doc /* Method: demonstration. Show SoC, energy and elapsed time during a session, and instructions in English and German. */
        subject testSubject : DcChargingStation;
        objective {
            verify displayChargingInfo;
            verify displayLanguages;
        }
    }
    verification def OcppReportingTest {
        doc /* Method: test. Verify session start, stop and meter value messages against an OCPP 2.0.1 test server. */
        subject testSubject : DcChargingStation;
        objective { verify backendReporting; }
    }
    verification def StopTriggerTest {
        doc /* Method: test. Stop sessions by re-presenting the card and by pressing the stop button; verify energy transfer ends. */
        subject testSubject : DcChargingStation;
        objective { verify sessionStop; }
    }
    verification def InsulationFaultResponseTest {
        doc /* Method: test. Inject an insulation fault and measure time to interruption (<= 100 ms). */
        subject testSubject : DcChargingStation;
        objective { verify insulationFaultInterruption; }
    }
    verification def MeterCertificateInspection {
        doc /* Method: inspection. Inspect MID class B conformity certificate and meter markings. */
        subject testSubject : DcChargingStation;
        objective { verify meterCompliance; }
    }
    verification def AvailabilityAnalysis {
        doc /* Method: analysis. Reliability and MTBF/MTTR analysis showing at least 97 % annual availability, backed by field data. */
        subject testSubject : DcChargingStation;
        objective { verify availability; }
    }
    verification def ClimateChamberTest {
        doc /* Method: test. Operate the station in a climatic chamber from -25 to 45 degC. */
        subject testSubject : DcChargingStation;
        objective { verify ambientTemperatureRange; }
    }
    verification def TlsSecurityTest {
        doc /* Method: test. Verify the TLS handshake requires client certificates and rejects connections without valid ones. */
        subject testSubject : DcChargingStation;
        objective { verify backendTls; }
    }
}
```