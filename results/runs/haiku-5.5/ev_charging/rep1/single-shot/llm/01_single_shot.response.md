```sysml
package PublicDCFastChargingStationModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and interfaces ----------------
    item def RfidCard;
    item def RemoteStartCommand;
    item def SessionAuthorisation;
    item def ChargingParameters;
    item def EnergyTransfer;
    item def MeterValues;
    item def SessionEvent;
    item def StatusInfo;
    item def InsulationFaultSignal;
    item def StopCommand;
    item def GridPower;
    item def VehicleLink;
    item def OcppMessage;
    item def TlsChannelData;

    port def UserAuthPort {
        in item card : RfidCard;
        in item stopRequest : StopCommand;
    }
    port def CpoPort {
        out item sessionEvent : SessionEvent;
        out item meterReport : MeterValues;
        in item remoteStart : RemoteStartCommand;
        in item ocppData : OcppMessage;
    }
    port def VehiclePort {
        out item chargingParams : ChargingParameters;
        out item energy : EnergyTransfer;
        in item vehicleParams : ChargingParameters;
    }
    port def GridPort {
        in item power : GridPower;
    }
    port def DisplayPort {
        out item status : StatusInfo;
    }
    port def FaultPort {
        out item fault : InsulationFaultSignal;
    }
    port def MeterPort {
        out item meterValues : MeterValues;
    }
    port def SecureCpoPort {
        out item tlsData : TlsChannelData;
    }

    // ---------------- Component definitions ----------------
    part def RfidReader {
        port userAuth : UserAuthPort;
        port authOut : ~UserAuthPort;
    }
    part def SessionController {
        port cpoPort : CpoPort;
        port vehiclePort : VehiclePort;
        port displayOut : DisplayPort;
        port faultIn : ~FaultPort;
        port meterIn : ~MeterPort;
        port userAuth : UserAuthPort;
        attribute maxPower : PowerValue = 150000 [W];
    }
    part def PowerConverter {
        port gridIn : GridPort;
        port vehicleOut : VehiclePort;
        attribute ratedPower : PowerValue = 150000 [W];
    }
    part def EnergyMeter {
        port meterOut : MeterPort;
        attribute midClass : String;
    }
    part def InsulationMonitor {
        port faultOut : FaultPort;
        attribute detectionTime : TimeValue = 0.1 [s];
    }
    part def Display {
        port statusIn : ~DisplayPort;
        attribute supportedLanguages : String;
    }
    part def CommunicationGateway {
        port cpoPort : CpoPort;
        port secureCpo : SecureCpoPort;
    }
    part def VehicleInterface {
        port vehiclePort : VehiclePort;
    }
    part def ChargingStation {
        attribute availability : Real;
        attribute operatingTempMin : TemperatureValue = -25 [K];
        attribute operatingTempMax : TemperatureValue = 45 [K];

        part rfidReader : RfidReader;
        part sessionController : SessionController;
        part powerConverter : PowerConverter;
        part energyMeter : EnergyMeter;
        part insulationMonitor : InsulationMonitor;
        part display : Display;
        part commGateway : CommunicationGateway;
        part vehicleInterface : VehicleInterface;

        connect rfidReader.authOut to sessionController.userAuth;
        connect sessionController.vehiclePort to powerConverter.vehicleOut;
        connect sessionController.vehiclePort to vehicleInterface.vehiclePort;
        connect energyMeter.meterOut to sessionController.meterIn;
        connect insulationMonitor.faultOut to sessionController.faultIn;
        connect sessionController.displayOut to display.statusIn;
        connect sessionController.cpoPort to commGateway.cpoPort;
    }

    part def ExternalGrid;
    part def ChargePointOperatorBackend;
    part def ElectricVehicle;

    part chargingStation : ChargingStation;

    // ---------------- Requirements ----------------
    requirement <'EVC-001'> sessionAuthorisation {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }

    requirement <'EVC-002'> chargingParameterNegotiation {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }

    requirement <'EVC-003'> dcChargingPower {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        subject converter : PowerConverter;
        attribute maxPowerLimit : PowerValue = 150000 [W];
        require constraint { converter.ratedPower <= maxPowerLimit }
    }

    requirement <'EVC-004'> energyMeasurement {
        doc /* The station shall measure the energy delivered in each session. */
    }

    requirement <'EVC-005'> displayChargingStatus {
        doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
    }

    requirement <'EVC-006'> ocppReporting {
        doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
    }

    requirement <'EVC-007'> sessionStop {
        doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
    }

    requirement <'EVC-008'> insulationFaultInterruption {
        doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
        subject monitor : InsulationMonitor;
        attribute maxInterruptTime : TimeValue = 0.1 [s];
        require constraint { monitor.detectionTime <= maxInterruptTime }
    }

    requirement <'EVC-009'> meterCalibrationCompliance {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
        subject meter : EnergyMeter;
        attribute requiredClass : String = "MID class B";
        require constraint { meter.midClass == requiredClass }
    }

    requirement <'EVC-010'> stationAvailability {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        subject station : ChargingStation;
        attribute minAvailability : Real = 0.97;
        require constraint { station.availability >= minAvailability }
    }

    requirement <'EVC-011'> operatingTemperatureRange {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        subject station : ChargingStation;
        attribute tempMin : TemperatureValue = -25 [K];
        attribute tempMax : TemperatureValue = 45 [K];
        require constraint { station.operatingTempMin <= tempMin and station.operatingTempMax >= tempMax }
    }

    requirement <'EVC-012'> secureCpoCommunication {
        doc /* Communication with the CPO back-end shall use TLS with client certificates. */
    }

    requirement <'EVC-013'> displayLanguages {
        doc /* User instructions on the display shall be available in at least English and German. */
        subject display : Display;
        attribute supportedLanguages : String;
        require constraint { display.supportedLanguages != "" }
    }

    // ---------------- Satisfaction ----------------
    satisfy sessionAuthorisation by chargingStation.rfidReader;
    satisfy sessionAuthorisation by chargingStation.sessionController;
    satisfy sessionAuthorisation by chargingStation.commGateway;

    satisfy chargingParameterNegotiation by chargingStation.sessionController;
    satisfy chargingParameterNegotiation by chargingStation.vehicleInterface;
    satisfy chargingParameterNegotiation by chargingStation.powerConverter;

    satisfy dcChargingPower by chargingStation.powerConverter;
    satisfy dcChargingPower by chargingStation.sessionController;

    satisfy energyMeasurement by chargingStation.energyMeter;

    satisfy displayChargingStatus by chargingStation.display;
    satisfy displayChargingStatus by chargingStation.sessionController;

    satisfy ocppReporting by chargingStation.commGateway;
    satisfy ocppReporting by chargingStation.sessionController;

    satisfy sessionStop by chargingStation.rfidReader;
    satisfy sessionStop by chargingStation.sessionController;

    satisfy insulationFaultInterruption by chargingStation.insulationMonitor;
    satisfy insulationFaultInterruption by chargingStation.sessionController;

    satisfy meterCalibrationCompliance by chargingStation.energyMeter;

    satisfy stationAvailability by chargingStation;

    satisfy operatingTemperatureRange by chargingStation;

    satisfy secureCpoCommunication by chargingStation.commGateway;

    satisfy displayLanguages by chargingStation.display;

    // ---------------- Verification ----------------
    verification sessionAuthorisationTest {
        subject testSubject : ChargingStation;
        objective {
            verify sessionAuthorisation;
        }
    }

    verification chargingParameterNegotiationTest {
        subject testSubject : ChargingStation;
        objective {
            verify chargingParameterNegotiation;
        }
    }

    verification dcChargingPowerTest {
        subject testSubject : PowerConverter;
        objective {
            verify dcChargingPower;
        }
    }

    verification energyMeasurementTest {
        subject testSubject : EnergyMeter;
        objective {
            verify energyMeasurement;
        }
    }

    verification displayChargingStatusTest {
        subject testSubject : Display;
        objective {
            verify displayChargingStatus;
        }
    }

    verification ocppReportingTest {
        subject testSubject : CommunicationGateway;
        objective {
            verify ocppReporting;
        }
    }

    verification sessionStopTest {
        subject testSubject : ChargingStation;
        objective {
            verify sessionStop;
        }
    }

    verification insulationFaultInterruptionTest {
        subject testSubject : InsulationMonitor;
        objective {
            verify insulationFaultInterruption;
        }
    }

    verification meterCalibrationComplianceTest {
        subject testSubject : EnergyMeter;
        objective {
            verify meterCalibrationCompliance;
        }
    }

    verification stationAvailabilityTest {
        subject testSubject : ChargingStation;
        objective {
            verify stationAvailability;
        }
    }

    verification operatingTemperatureRangeTest {
        subject testSubject : ChargingStation;
        objective {
            verify operatingTemperatureRange;
        }
    }

    verification secureCpoCommunicationTest {
        subject testSubject : CommunicationGateway;
        objective {
            verify secureCpoCommunication;
        }
    }

    verification displayLanguagesTest {
        subject testSubject : Display;
        objective {
            verify displayLanguages;
        }
    }
}
```