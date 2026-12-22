```sysml
package DcChargingStationModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def SessionCommand;
    item def SessionStatus;
    item def SessionEvent;
    item def SessionState;
    item def MeterReading;
    item def SafetyEvent;
    item def SafetyTrip;
    item def VehicleMessage;
    item def PowerRequest;
    item def DcPower;
    item def UserMessage;

    // ---------------- Port definitions ----------------
    port def UserIoPort {
        inout item sessionCommand : SessionCommand;
        inout item userMessage : UserMessage;
        inout item sessionStatus : SessionStatus;
    }
    port def BackendLinkPort {
        inout item sessionCommand : SessionCommand;
        inout item sessionEvent : SessionEvent;
        inout item meterReading : MeterReading;
    }
    port def VehicleLinkPort {
        inout item vehicleMessage : VehicleMessage;
    }
    port def PowerPort {
        inout item dcPower : DcPower;
        inout item powerRequest : PowerRequest;
    }
    port def MeterPort {
        inout item meterReading : MeterReading;
    }
    port def SafetyPort {
        inout item safetyTrip : SafetyTrip;
        inout item safetyEvent : SafetyEvent;
    }
    port def SessionPort {
        inout item sessionState : SessionState;
    }

    // ---------------- Interface definitions ----------------
    interface def Ocpp201Interface {
        end cpoEnd : BackendLinkPort;
        end stationEnd : ~BackendLinkPort;
    }
    interface def Iso15118Interface {
        end vehicleEnd : VehicleLinkPort;
        end stationEnd : ~VehicleLinkPort;
    }

    // ---------------- Component part definitions ----------------
    part def ChargingController {
        port userCommand : ~UserIoPort;
        port remoteCommand : ~BackendLinkPort;
        port sessionStatus : UserIoPort;
        port sessionEvents : BackendLinkPort;
        port meterValues : ~MeterPort;
        port safetyEvent : ~SafetyPort;
        port vehicleSession : SessionPort;
    }

    part def VehicleCommModule {
        port sessionControl : ~SessionPort;
        port vehicleLink : ~VehicleLinkPort;
        port powerRequest : PowerPort;
    }

    part def PowerConversionUnit {
        port powerRequest : ~PowerPort;
        port dcOutput : PowerPort;
        port safetyTrip : ~SafetyPort;
        attribute maxDcPower : PowerValue = 150 [kW];
    }

    part def EnergyMeter {
        port powerInlet : ~PowerPort;
        port powerOutlet : PowerPort;
        port meterValues : MeterPort;
        attribute meterClass : String = "B";
    }

    part def InsulationMonitor {
        port safetyTrip : SafetyPort;
        port faultNotice : SafetyPort;
        attribute interruptionTimeLimit : DurationValue = 0.1 [s];
    }

    part def UserInterface {
        port driverIo : ~UserIoPort;
        port statusIn : ~UserIoPort;
        port commandOut : UserIoPort;
        attribute instructionLanguages : String = "English, German";
    }

    part def OcppGateway {
        port backendLink : ~BackendLinkPort;
        port commandOut : BackendLinkPort;
        port sessionEventsIn : ~BackendLinkPort;
        port meterValuesIn : ~MeterPort;
        attribute ocppVersion : String = "2.0.1";
        attribute transportSecurity : String = "TLS with client certificates";
    }

    part def Enclosure {
        attribute ambientTemperatureMin : Real = -25;
        attribute ambientTemperatureMax : Real = 45;
    }

    // ---------------- System part definition ----------------
    part def ChargingStation {
        attribute availabilityTarget : Real = 97;

        part chargingController : ChargingController;
        part vehicleCommModule : VehicleCommModule;
        part powerConversionUnit : PowerConversionUnit;
        part energyMeter : EnergyMeter;
        part insulationMonitor : InsulationMonitor;
        part userInterface : UserInterface;
        part ocppGateway : OcppGateway;
        part enclosure : Enclosure;

        connect userInterface.commandOut to chargingController.userCommand;
        connect chargingController.sessionStatus to userInterface.statusIn;
        connect ocppGateway.commandOut to chargingController.remoteCommand;
        connect chargingController.sessionEvents to ocppGateway.sessionEventsIn;
        connect energyMeter.meterValues to ocppGateway.meterValuesIn;
        connect energyMeter.meterValues to chargingController.meterValues;
        connect chargingController.vehicleSession to vehicleCommModule.sessionControl;
        connect vehicleCommModule.powerRequest to powerConversionUnit.powerRequest;
        connect powerConversionUnit.dcOutput to energyMeter.powerInlet;
        connect insulationMonitor.safetyTrip to powerConversionUnit.safetyTrip;
        connect insulationMonitor.faultNotice to chargingController.safetyEvent;
    }

    // ---------------- External actor part definitions ----------------
    part def EvDriver {
        port userIo : UserIoPort;
    }

    part def EvVehicle {
        port vehicleLink : VehicleLinkPort;
        port dcInput : ~PowerPort;
    }

    part def CpoBackend {
        port backendLink : BackendLinkPort;
    }

    // ---------------- Top-level usages ----------------
    part chargingStation : ChargingStation;
    part evDriver : EvDriver;
    part evVehicle : EvVehicle;
    part cpoBackend : CpoBackend;

    // External connections (system boundary)
    connect evDriver.userIo to chargingStation.userInterface.driverIo;
    interface ocppLink : Ocpp201Interface connect cpoEnd ::> cpoBackend.backendLink to stationEnd ::> chargingStation.ocppGateway.backendLink;
    interface vehicleCommLink : Iso15118Interface connect vehicleEnd ::> evVehicle.vehicleLink to stationEnd ::> chargingStation.vehicleCommModule.vehicleLink;
    connect chargingStation.energyMeter.powerOutlet to evVehicle.dcInput;

    // ---------------- Requirements ----------------
    requirement <'EVC-001'> sessionAuthorisation {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }

    requirement <'EVC-002'> iso15118Negotiation {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }

    requirement <'EVC-003'> dcPowerLimit {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        subject pcu : PowerConversionUnit;
        attribute maxPowerLimit : PowerValue = 150 [kW];
        require constraint { pcu.maxDcPower <= maxPowerLimit }
    }

    requirement <'EVC-004'> energyMeasurement {
        doc /* The station shall measure the energy delivered in each session. */
    }

    requirement <'EVC-005'> displayContent {
        doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
    }

    requirement <'EVC-006'> ocppReporting {
        doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
    }

    requirement <'EVC-007'> sessionStop {
        doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
    }

    requirement <'EVC-008'> insulationInterruptTime {
        doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
        subject monitor : InsulationMonitor;
        attribute maxInterruptionTime : DurationValue = 0.1 [s];
        require constraint { monitor.interruptionTimeLimit <= maxInterruptionTime }
    }

    requirement <'EVC-009'> meterCalibrationClassB {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
    }

    requirement <'EVC-010'> stationAvailability {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        subject station : ChargingStation;
        attribute minAvailability : Real = 97;
        require constraint { station.availabilityTarget >= minAvailability }
    }

    requirement <'EVC-011'> ambientOperatingRange {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        subject housing : Enclosure;
        attribute lowerAmbient : Real = -25;
        attribute upperAmbient : Real = 45;
        require constraint { housing.ambientTemperatureMin <= lowerAmbient and housing.ambientTemperatureMax >= upperAmbient }
    }

    requirement <'EVC-012'> tlsClientCertificates {
        doc /* Communication with the CPO back-end shall use TLS with client certificates. */
    }

    requirement <'EVC-013'> bilingualInstructions {
        doc /* User instructions on the display shall be available in at least English and German. */
    }

    // ---------------- Satisfaction ----------------
    satisfy sessionAuthorisation by chargingStation.chargingController;
    satisfy iso15118Negotiation by chargingStation.vehicleCommModule;
    satisfy dcPowerLimit by chargingStation.powerConversionUnit;
    satisfy energyMeasurement by chargingStation.energyMeter;
    satisfy displayContent by chargingStation.userInterface;
    satisfy ocppReporting by chargingStation.ocppGateway;
    satisfy sessionStop by chargingStation.chargingController;
    satisfy insulationInterruptTime by chargingStation.insulationMonitor;
    satisfy insulationInterruptTime by chargingStation.powerConversionUnit;
    satisfy meterCalibrationClassB by chargingStation.energyMeter;
    satisfy stationAvailability by chargingStation;
    satisfy ambientOperatingRange by chargingStation.enclosure;
    satisfy tlsClientCertificates by chargingStation.ocppGateway;
    satisfy bilingualInstructions by chargingStation.userInterface;

    // ---------------- Verification ----------------
    verification verifySessionAuthorisation {
        doc /* Method: test. Authorise sessions via RFID and via remote start from a simulated CPO back-end and confirm session start. */
        subject testSubject : ChargingStation;
        objective {
            verify sessionAuthorisation;
        }
    }

    verification verifyIso15118Negotiation {
        doc /* Method: test. Run ISO 15118-2 conformance test cases against a reference vehicle and confirm parameter negotiation precedes energy transfer. */
        subject testSubject : ChargingStation;
        objective {
            verify iso15118Negotiation;
        }
    }

    verification verifyDcPowerRating {
        doc /* Method: test. Measure delivered DC power under maximum load and confirm it does not exceed 150 kW. */
        subject testSubject : ChargingStation;
        objective {
            verify dcPowerLimit;
        }
    }

    verification verifyEnergyMeasurement {
        doc /* Method: test. Compare per-session energy reported by the meter against a reference meter. */
        subject testSubject : ChargingStation;
        objective {
            verify energyMeasurement;
        }
    }

    verification verifyDisplayContent {
        doc /* Method: demonstration. During a charging session, confirm the display shows state of charge, delivered energy and elapsed time. */
        subject testSubject : ChargingStation;
        objective {
            verify displayContent;
        }
    }

    verification verifyOcppReporting {
        doc /* Method: test. Confirm OCPP 2.0.1 conformance for session start, session stop and meter value messages against the CPO test system. */
        subject testSubject : ChargingStation;
        objective {
            verify ocppReporting;
        }
    }

    verification verifySessionStop {
        doc /* Method: test. Stop sessions by re-presenting the RFID card and by pressing the stop button; confirm energy transfer ends. */
        subject testSubject : ChargingStation;
        objective {
            verify sessionStop;
        }
    }

    verification verifyInsulationInterruptTime {
        doc /* Method: test. Inject an insulation fault and measure the time from fault to DC power interruption; confirm it is 100 ms or less. */
        subject testSubject : ChargingStation;
        objective {
            verify insulationInterruptTime;
        }
    }

    verification verifyMidClassB {
        doc /* Method: inspection. Inspect the meter type approval and MID class B certificate and confirm accuracy class. */
        subject testSubject : ChargingStation;
        objective {
            verify meterCalibrationClassB;
        }
    }

    verification analyseAvailability {
        doc /* Method: analysis. Model failure rates and repair times from component reliability data and confirm predicted availability is at least 97 % per calendar year. */
        subject testSubject : ChargingStation;
        objective {
            verify stationAvailability;
        }
    }

    verification testAmbientRange {
        doc /* Method: test. Operate the station in an environmental chamber at -25 °C and 45 °C and confirm functional operation. */
        subject testSubject : ChargingStation;
        objective {
            verify ambientOperatingRange;
        }
    }

    verification verifyTlsClientCertificates {
        doc /* Method: test. Attempt connections without a client certificate and with an invalid one; confirm rejection, and confirm a valid certificate establishes TLS. */
        subject testSubject : ChargingStation;
        objective {
            verify tlsClientCertificates;
        }
    }

    verification inspectBilingualInstructions {
        doc /* Method: inspection. Inspect the user interface software and labels to confirm instructions are available in English and German. */
        subject testSubject : ChargingStation;
        objective {
            verify bilingualInstructions;
        }
    }
}
```