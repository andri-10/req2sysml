```sysml
package EvDcChargingStationModel {

    // ------------------------------------------------------------------
    // Items
    // ------------------------------------------------------------------
    item def AuthorisationToken;
    item def RemoteStartCommand;
    item def AuthorisationGrant;
    item def StopRequest;
    item def ChargingParameters;
    item def SessionCommand;
    item def SessionStatus;
    item def SessionEvent;
    item def MeterValue;
    item def IsoMessage;
    item def DcPowerFlow;
    item def InterruptRequest;
    item def InsulationFault;
    item def UserMessage;
    item def OcppMessage;

    // ------------------------------------------------------------------
    // Port definitions (item directions are from the owning part's view)
    // ------------------------------------------------------------------
    port def CardReaderPort {
        in item authorisationToken : AuthorisationToken;
    }

    port def RemoteCommandPort {
        in item remoteStartCommand : RemoteStartCommand;
    }

    port def AuthorisationPort {
        out item authorisationGrant : AuthorisationGrant;
    }

    port def StopRequestPort {
        in item stopRequest : StopRequest;
    }

    port def SessionControlPort {
        out item sessionCommand : SessionCommand;
    }

    port def IsoSessionPort {
        inout item chargingParameters : ChargingParameters;
    }

    port def VehicleConnectorPort {
        inout item isoMessage : IsoMessage;
        inout item dcPowerFlow : DcPowerFlow;
    }

    port def DcPowerPort {
        out item dcPowerFlow : DcPowerFlow;
    }

    port def MeterPort {
        out item meterValue : MeterValue;
    }

    port def InsulationFaultPort {
        out item insulationFault : InsulationFault;
    }

    port def InterruptPort {
        in item interruptRequest : InterruptRequest;
    }

    port def DisplayPort {
        out item sessionStatus : SessionStatus;
        out item userMessage : UserMessage;
    }

    port def SessionEventPort {
        inout item sessionEvent : SessionEvent;
        inout item meterValue : MeterValue;
    }

    port def CpoLinkPort {
        inout item ocppMessage : OcppMessage;
    }

    // ------------------------------------------------------------------
    // Interface definition
    // ------------------------------------------------------------------
    interface def SessionControlInterface {
        end supplierPort : SessionControlPort;
        end consumerPort : ~SessionControlPort;
    }

    // ------------------------------------------------------------------
    // Component part definitions
    // ------------------------------------------------------------------
    part def AuthorisationManager {
        // Grants or refuses sessions from RFID card and CPO remote start (EVC-001)
        port cardIn : CardReaderPort;
        port remoteIn : RemoteCommandPort;
        port grantOut : AuthorisationPort;
    }

    part def SessionController {
        // Orchestrates session lifecycle, stop handling, display and OCPP events
        port authIn : ~AuthorisationPort;
        port stopIn : StopRequestPort;          // stop button, hardwired input
        port isoLink : IsoSessionPort;
        port commandOut : SessionControlPort;
        port statusOut : DisplayPort;
        port ocppLink : SessionEventPort;
        port meterIn : ~MeterPort;
        port faultIn : ~InsulationFaultPort;
    }

    part def Iso15118Negotiator {
        attribute protocolStandard : ScalarValues::String = "ISO 15118-2";
        port sessionLink : IsoSessionPort;
        port vehicleComm : VehicleConnectorPort;
    }

    part def PowerConverter {
        attribute ratedPowerMax : ScalarValues::Real = 150;   // kW
        port commandIn : ~SessionControlPort;
        port interruptIn : InterruptPort;
        port vehicleConnector : VehicleConnectorPort;
        port dcOut : DcPowerPort;
    }

    part def InsulationMonitor {
        attribute interruptTimeMax : ScalarValues::Real = 100;  // ms
        port railIn : ~DcPowerPort;
        port reportOut : InsulationFaultPort;
        port interruptOut : ~InterruptPort;
    }

    part def EnergyMeter {
        attribute accuracyClass : ScalarValues::String = "MID class B";
        port dcSense : ~DcPowerPort;
        port meterOut : MeterPort;
    }

    part def UserDisplay {
        attribute supportedLanguages : ScalarValues::String = "English, German";
        port statusIn : ~DisplayPort;
    }

    part def OcppGateway {
        attribute ocppVersion : ScalarValues::String = "2.0.1";
        attribute tlsClientCertificates : ScalarValues::Boolean = true;
        port sessionIn : SessionEventPort;
        port remoteOut : ~RemoteCommandPort;
        port cpoLink : CpoLinkPort;
    }

    // ------------------------------------------------------------------
    // Root system definition
    // ------------------------------------------------------------------
    part def EvDcChargingStation {
        attribute ambientTempMin : ScalarValues::Real = -25;   // °C
        attribute ambientTempMax : ScalarValues::Real = 45;    // °C
        attribute availabilityTarget : ScalarValues::Real = 97; // %

        part authorisationManager : AuthorisationManager;
        part sessionController : SessionController;
        part iso15118Negotiator : Iso15118Negotiator;
        part powerConverter : PowerConverter;
        part insulationMonitor : InsulationMonitor;
        part energyMeter : EnergyMeter;
        part userDisplay : UserDisplay;
        part ocppGateway : OcppGateway;

        connection authGrant connect authorisationManager.grantOut to sessionController.authIn;
        connection remoteStart connect ocppGateway.remoteOut to authorisationManager.remoteIn;
        connection isoSession connect iso15118Negotiator.sessionLink to sessionController.isoLink;
        connection isoVehicle connect iso15118Negotiator.vehicleComm to powerConverter.vehicleConnector;
        interface sessionCommandIf : SessionControlInterface
            connect sessionController.commandOut to powerConverter.commandIn;
        connection dcSenseToMeter connect powerConverter.dcOut to energyMeter.dcSense;
        connection dcSenseToInsulation connect powerConverter.dcOut to insulationMonitor.railIn;
        connection insulationInterrupt connect insulationMonitor.interruptOut to powerConverter.interruptIn;
        connection insulationReport connect insulationMonitor.reportOut to sessionController.faultIn;
        connection meterValues connect energyMeter.meterOut to sessionController.meterIn;
        connection sessionEvents connect sessionController.ocppLink to ocppGateway.sessionIn;
        connection displayStatus connect sessionController.statusOut to userDisplay.statusIn;
        // stopIn is driven by the external stop button (outside the boundary)
    }

    part evDcChargingStation : EvDcChargingStation;

    // ------------------------------------------------------------------
    // Requirements
    // ------------------------------------------------------------------
    requirement <'EVC-001'> reqAuthorisation {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }

    requirement <'EVC-002'> reqIsoNegotiation {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }

    requirement <'EVC-003'> reqDcPowerRating {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        subject converter : PowerConverter;
        require constraint { converter.ratedPowerMax <= 150 }
    }

    requirement <'EVC-004'> reqEnergyMeasurement {
        doc /* The station shall measure the energy delivered in each session. */
    }

    requirement <'EVC-005'> reqDisplayStatus {
        doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
    }

    requirement <'EVC-006'> reqOcppReporting {
        doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
    }

    requirement <'EVC-007'> reqSessionStop {
        doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
    }

    requirement <'EVC-008'> reqInsulationInterrupt {
        doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
        subject insulation : InsulationMonitor;
        require constraint { insulation.interruptTimeMax <= 100 }
    }

    requirement <'EVC-009'> reqMidCompliance {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
    }

    requirement <'EVC-010'> reqAvailability {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        subject station : EvDcChargingStation;
        require constraint { station.availabilityTarget >= 97 }
    }

    requirement <'EVC-011'> reqAmbientRange {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        subject station : EvDcChargingStation;
        require constraint { station.ambientTempMin == -25 and station.ambientTempMax == 45 }
    }

    requirement <'EVC-012'> reqTlsClientCertificates {
        doc /* Communication between the station and the CPO back-end shall use TLS with client certificates. */
    }

    requirement <'EVC-013'> reqDisplayLanguages {
        doc /* User instructions on the display shall be available in at least English and German. */
    }

    // ------------------------------------------------------------------
    // Satisfy relationships (allocations)
    // ------------------------------------------------------------------
    satisfy reqAuthorisation by evDcChargingStation.authorisationManager;
    satisfy reqIsoNegotiation by evDcChargingStation.iso15118Negotiator;
    satisfy reqDcPowerRating by evDcChargingStation.powerConverter;
    satisfy reqEnergyMeasurement by evDcChargingStation.energyMeter;
    satisfy reqDisplayStatus by evDcChargingStation.userDisplay;
    satisfy reqOcppReporting by evDcChargingStation.ocppGateway;
    satisfy reqSessionStop by evDcChargingStation.sessionController;
    satisfy reqInsulationInterrupt by evDcChargingStation.insulationMonitor;
    satisfy reqMidCompliance by evDcChargingStation.energyMeter;
    satisfy reqAvailability by evDcChargingStation;
    satisfy reqAmbientRange by evDcChargingStation;
    satisfy reqTlsClientCertificates by evDcChargingStation.ocppGateway;
    satisfy reqDisplayLanguages by evDcChargingStation.userDisplay;

    // ------------------------------------------------------------------
    // Verification cases
    // ------------------------------------------------------------------
    verification authorisationAcceptanceTest {
        doc /* Method: test. Present valid and invalid RFID cards and issue remote start commands from a CPO test server; confirm sessions are granted only for valid authorisation. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqAuthorisation;
        }
    }

    verification isoNegotiationConformanceTest {
        doc /* Method: test. Run an ISO 15118-2 conformance test suite against a vehicle simulator; confirm parameter negotiation completes before any energy transfer. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqIsoNegotiation;
        }
    }

    verification powerRatingLoadTest {
        doc /* Method: test. Load the station with an electronic DC load at maximum rating and confirm output power does not exceed 150 kW. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqDcPowerRating;
        }
    }

    verification energyMeasurementTest {
        doc /* Method: test. Compare session energy reported by the station with a reference meter over several sessions. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqEnergyMeasurement;
        }
    }

    verification displayContentInspection {
        doc /* Method: demonstration. During a simulated charging session, confirm the display shows state of charge, delivered energy and elapsed time. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqDisplayStatus;
        }
    }

    verification ocppConformanceTest {
        doc /* Method: test. Run an OCPP 2.0.1 conformance test against a CPO test server and verify session start, session stop and meter value messages. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqOcppReporting;
        }
    }

    verification sessionStopTest {
        doc /* Method: test. During charging, re-present the authorising card and press the stop button separately; confirm energy transfer stops in each case. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqSessionStop;
        }
    }

    verification insulationFaultInterruptionTest {
        doc /* Method: test. Inject an insulation fault during charging and measure the time from fault to cessation of DC output; confirm it is at most 100 ms. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqInsulationInterrupt;
        }
    }

    verification midCertificationInspection {
        doc /* Method: inspection. Inspect the MID class B type-approval certificate of the energy meter and confirm the installed meter variant matches it. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqMidCompliance;
        }
    }

    verification availabilityAnalysis {
        doc /* Method: analysis. Derive availability from component MTBF and MTTR values and the planned maintenance model; confirm at least 97 % per calendar year. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqAvailability;
        }
    }

    verification environmentalChamberTest {
        doc /* Method: test. Operate the station in an environmental chamber at -25 °C and at 45 °C and confirm nominal function at both limits. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqAmbientRange;
        }
    }

    verification tlsClientCertificateInspection {
        doc /* Method: inspection. Inspect the OCPP gateway configuration and capture the TLS handshake to confirm the CPO link requires a client certificate. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqTlsClientCertificates;
        }
    }

    verification displayLanguageInspection {
        doc /* Method: inspection. Inspect the display text resources and confirm user instructions are available in English and German. */
        subject sut : EvDcChargingStation;
        objective {
            verify reqDisplayLanguages;
        }
    }
}
```