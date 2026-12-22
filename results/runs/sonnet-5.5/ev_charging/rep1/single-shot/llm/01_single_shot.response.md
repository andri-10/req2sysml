```sysml
package ChargingStationModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def AuthorisationRequest;
    item def ChargingParameters;
    item def ElectricEnergy;
    item def MeterValue;
    item def SessionReport;
    item def StopCommand;
    item def FaultSignal;
    item def DisplayData;
    item def PowerFlow;

    // ---------------- Ports ----------------
    port def AuthPort {
        out item request : AuthorisationRequest;
    }
    port def ParameterPort {
        out item parameters : ChargingParameters;
    }
    port def PowerPort {
        out item power : PowerFlow;
    }
    port def MeterPort {
        out item meterValue : MeterValue;
    }
    port def ReportPort {
        out item report : SessionReport;
    }
    port def StopPort {
        out item stop : StopCommand;
    }
    port def FaultPort {
        out item fault : FaultSignal;
    }
    port def DisplayPort {
        out item data : DisplayData;
    }

    // ---------------- Structure ----------------
    part def RfidReader {
        port authOut : AuthPort;
    }
    part def StopButton {
        port stopOut : StopPort;
    }
    part def VehicleCommunicationController {
        attribute supportedProtocol : String = "ISO 15118-2";
        port parametersOut : ParameterPort;
    }
    part def PowerElectronics {
        attribute maxPower : PowerValue;
        attribute minOperatingTemperature : TemperatureValue;
        attribute maxOperatingTemperature : TemperatureValue;
        port powerOut : PowerPort;
        port stopIn : ~StopPort;
        port faultIn : ~FaultPort;
    }
    part def EnergyMeter {
        attribute accuracyClass : String = "MID class B";
        attribute calibrationLawCompliant : Boolean;
        port meterOut : MeterPort;
        port powerIn : ~PowerPort;
    }
    part def InsulationMonitor {
        attribute interruptTime : DurationValue;
        port faultOut : FaultPort;
    }
    part def Display {
        attribute supportedLanguageCount : Integer;
        attribute showsStateOfCharge : Boolean;
        attribute showsDeliveredEnergy : Boolean;
        attribute showsElapsedTime : Boolean;
        port dataIn : ~DisplayPort;
    }
    part def BackendCommunicationUnit {
        attribute ocppVersion : String = "2.0.1";
        attribute tlsClientCertificates : Boolean;
        port reportOut : ReportPort;
        port meterIn : ~MeterPort;
        port authIn : ~AuthPort;
    }
    part def SessionController {
        attribute availability : Real;
        port authIn : ~AuthPort;
        port parametersIn : ~ParameterPort;
        port stopOut : StopPort;
        port stopButtonIn : ~StopPort;
        port displayOut : DisplayPort;
        port meterIn : ~MeterPort;
    }
    part def ChargingStation {
        part rfidReader : RfidReader;
        part stopButton : StopButton;
        part vehicleComm : VehicleCommunicationController;
        part powerElectronics : PowerElectronics;
        part energyMeter : EnergyMeter;
        part insulationMonitor : InsulationMonitor;
        part display : Display;
        part backendComm : BackendCommunicationUnit;
        part sessionController : SessionController;

        connect rfidReader.authOut to sessionController.authIn;
        connect vehicleComm.parametersOut to sessionController.parametersIn;
        connect sessionController.stopOut to powerElectronics.stopIn;
        connect stopButton.stopOut to sessionController.stopButtonIn;
        connect insulationMonitor.faultOut to powerElectronics.faultIn;
        connect powerElectronics.powerOut to energyMeter.powerIn;
        connect energyMeter.meterOut to sessionController.meterIn;
        connect sessionController.displayOut to display.dataIn;
    }

    part chargingStation : ChargingStation;

    // ---------------- Requirements ----------------
    requirement <'EVC-001'> authoriseSession {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }
    requirement <'EVC-002'> negotiateParameters {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }
    requirement <'EVC-003'> deliverChargingPower {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        subject powerElectronics : PowerElectronics;
        attribute requiredMaxPower : PowerValue = 150 [kW];
        require constraint { powerElectronics.maxPower >= requiredMaxPower }
    }
    requirement <'EVC-004'> measureEnergy {
        doc /* The station shall measure the energy delivered in each session. */
    }
    requirement <'EVC-005'> displaySessionInfo {
        doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
        subject display : Display;
        require constraint { display.showsStateOfCharge and display.showsDeliveredEnergy and display.showsElapsedTime }
    }
    requirement <'EVC-006'> reportToBackend {
        doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
    }
    requirement <'EVC-007'> stopEnergyTransfer {
        doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
    }
    requirement <'EVC-008'> insulationFaultInterrupt {
        doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
        subject insulationMonitor : InsulationMonitor;
        attribute maxInterruptTime : DurationValue = 0.1 [s];
        require constraint { insulationMonitor.interruptTime <= maxInterruptTime }
    }
    requirement <'EVC-009'> meterCalibrationCompliance {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
        subject energyMeter : EnergyMeter;
        require constraint { energyMeter.calibrationLawCompliant }
    }
    requirement <'EVC-010'> stationAvailability {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        subject sessionController : SessionController;
        attribute minAvailability : Real = 97.0;
        require constraint { sessionController.availability >= minAvailability }
    }
    requirement <'EVC-011'> operatingTemperatureRange {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        subject powerElectronics : PowerElectronics;
        attribute requiredMinTemperature : TemperatureValue = 248.15 [K];
        attribute requiredMaxTemperature : TemperatureValue = 318.15 [K];
        require constraint { powerElectronics.minOperatingTemperature <= requiredMinTemperature }
        require constraint { powerElectronics.maxOperatingTemperature >= requiredMaxTemperature }
    }
    requirement <'EVC-012'> secureBackendCommunication {
        doc /* Communication with the CPO back-end shall use TLS with client certificates. */
        subject backendComm : BackendCommunicationUnit;
        require constraint { backendComm.tlsClientCertificates }
    }
    requirement <'EVC-013'> multilingualInstructions {
        doc /* User instructions on the display shall be available in at least English and German. */
        subject display : Display;
        attribute minLanguages : Integer = 2;
        require constraint { display.supportedLanguageCount >= minLanguages }
    }

    // ---------------- Satisfaction ----------------
    satisfy authoriseSession by chargingStation.rfidReader;
    satisfy authoriseSession by chargingStation.backendComm;
    satisfy authoriseSession by chargingStation.sessionController;
    satisfy negotiateParameters by chargingStation.vehicleComm;
    satisfy deliverChargingPower by chargingStation.powerElectronics;
    satisfy measureEnergy by chargingStation.energyMeter;
    satisfy displaySessionInfo by chargingStation.display;
    satisfy displaySessionInfo by chargingStation.sessionController;
    satisfy reportToBackend by chargingStation.backendComm;
    satisfy stopEnergyTransfer by chargingStation.rfidReader;
    satisfy stopEnergyTransfer by chargingStation.stopButton;
    satisfy stopEnergyTransfer by chargingStation.sessionController;
    satisfy stopEnergyTransfer by chargingStation.powerElectronics;
    satisfy insulationFaultInterrupt by chargingStation.insulationMonitor;
    satisfy insulationFaultInterrupt by chargingStation.powerElectronics;
    satisfy meterCalibrationCompliance by chargingStation.energyMeter;
    satisfy stationAvailability by chargingStation.sessionController;
    satisfy operatingTemperatureRange by chargingStation.powerElectronics;
    satisfy secureBackendCommunication by chargingStation.backendComm;
    satisfy multilingualInstructions by chargingStation.display;

    // ---------------- Verification ----------------
    verification authorisationTest {
        subject testSubject : ChargingStation;
        objective {
            verify authoriseSession;
        }
    }
    verification protocolNegotiationTest {
        subject testSubject : ChargingStation;
        objective {
            verify negotiateParameters;
        }
    }
    verification powerDeliveryTest {
        subject testSubject : ChargingStation;
        objective {
            verify deliverChargingPower;
        }
    }
    verification energyMeasurementTest {
        subject testSubject : ChargingStation;
        objective {
            verify measureEnergy;
            verify meterCalibrationCompliance;
        }
    }
    verification displayTest {
        subject testSubject : ChargingStation;
        objective {
            verify displaySessionInfo;
            verify multilingualInstructions;
        }
    }
    verification backendReportingTest {
        subject testSubject : ChargingStation;
        objective {
            verify reportToBackend;
            verify secureBackendCommunication;
        }
    }
    verification stopTest {
        subject testSubject : ChargingStation;
        objective {
            verify stopEnergyTransfer;
        }
    }
    verification insulationFaultTest {
        subject testSubject : ChargingStation;
        objective {
            verify insulationFaultInterrupt;
        }
    }
    verification availabilityAnalysisTest {
        subject testSubject : ChargingStation;
        objective {
            verify stationAvailability;
        }
    }
    verification environmentalTest {
        subject testSubject : ChargingStation;
        objective {
            verify operatingTemperatureRange;
        }
    }
}
```