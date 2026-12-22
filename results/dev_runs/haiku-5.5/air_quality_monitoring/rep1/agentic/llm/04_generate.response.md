```sysml
package AirQualityMonitoringSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def AmbientAir;
    item def GasConcentrationSample;
    item def ParticulateConcentrationSample;
    item def ElectricalPower;
    item def AveragedRecord;
    item def ValidatedRecord;
    item def OperatorAlert;
    item def InspireDataset;

    // ---------------- Port definitions ----------------
    port def AmbientAirPort {
        out item ambientAir : AmbientAir;
    }
    port def GasMeasurementPort {
        out item gasSample : GasConcentrationSample;
    }
    port def ParticulateMeasurementPort {
        out item particulateSample : ParticulateConcentrationSample;
    }
    port def AveragedDataPort {
        out item averagedRecord : AveragedRecord;
    }
    port def LocalStoragePort {
        out item averagedRecord : AveragedRecord;
    }
    port def MobileNetworkPort {
        inout item averagedRecord : AveragedRecord;
    }
    port def ElectricalPowerPort {
        out item power : ElectricalPower;
    }
    port def ValidatedDataPort {
        out item validatedRecord : ValidatedRecord;
    }
    port def OperatorAlertPort {
        out item alert : OperatorAlert;
    }
    port def OpenDataExportPort {
        out item dataset : InspireDataset;
    }

    // ---------------- Interfaces ----------------
    interface def MobileNetworkInterface {
        end sourceEnd : MobileNetworkPort;
        end targetEnd : ~MobileNetworkPort;
    }
    interface def InspireExportInterface {
        end sourceEnd : OpenDataExportPort;
        end targetEnd : ~OpenDataExportPort;
    }

    // ---------------- Component definitions ----------------
    part def GasAnalyser {
        port sampleInlet : ~AmbientAirPort;
        port gasMeasurementOut : GasMeasurementPort;
        port powerIn : ~ElectricalPowerPort;
        attribute no2UncertaintyLimit : Real = 25;
    }

    part def ParticulateMonitor {
        port sampleInlet : ~AmbientAirPort;
        port particulateMeasurementOut : ParticulateMeasurementPort;
        port powerIn : ~ElectricalPowerPort;
    }

    part def DataLogger {
        port gasIn : ~GasMeasurementPort;
        port particulateIn : ~ParticulateMeasurementPort;
        port averagedOut : LocalStoragePort;
        port powerIn : ~ElectricalPowerPort;
        attribute averagingInterval : DurationValue = 10 [min];
    }

    part def LocalDataBuffer {
        port bufferIn : ~LocalStoragePort;
        port bufferOut : AveragedDataPort;
        port powerIn : ~ElectricalPowerPort;
        attribute bufferDuration : DurationValue = 7 [d];
    }

    part def TelemetryModem {
        port recordIn : ~AveragedDataPort;
        port mobileLink : MobileNetworkPort;
        port powerIn : ~ElectricalPowerPort;
    }

    part def PowerSystem {
        port powerOut : ElectricalPowerPort;
        attribute autonomyDuration : DurationValue = 5 [d];
    }

    part def DataValidator {
        port receivedIn : ~AveragedDataPort;
        port validatedOut : ValidatedDataPort;
    }

    part def AlertService {
        port validatedIn : ~ValidatedDataPort;
        port alertOut : OperatorAlertPort;
        attribute pm10DailyMeanThreshold : Real = 50;
    }

    part def OpenDataPublisher {
        port validatedIn : ~ValidatedDataPort;
        port exportOut : OpenDataExportPort;
    }

    part def Operator {
        port alertIn : ~OperatorAlertPort;
    }

    part def OpenDataPortal {
        port exportIn : ~OpenDataExportPort;
    }

    part def MobileNetwork {
        port networkPort : MobileNetworkPort;
    }

    part def AmbientAirSource {
        port airOut : AmbientAirPort;
    }

    // ---------------- System definition ----------------
    part def AirQualityMonitoringSystem {
        // Inside the system boundary
        part gasAnalyser : GasAnalyser;
        part particulateMonitor : ParticulateMonitor;
        part dataLogger : DataLogger;
        part localDataBuffer : LocalDataBuffer;
        part telemetryModem : TelemetryModem;
        part powerSystem : PowerSystem;
        part dataValidator : DataValidator;
        part alertService : AlertService;
        part openDataPublisher : OpenDataPublisher;

        // Outside the system boundary
        part operator : Operator;
        part openDataPortal : OpenDataPortal;
        part mobileNetwork : MobileNetwork;
        part ambientAir : AmbientAirSource;

        // Connections
        connect ambientAir.airOut to gasAnalyser.sampleInlet;
        connect ambientAir.airOut to particulateMonitor.sampleInlet;
        connect gasAnalyser.gasMeasurementOut to dataLogger.gasIn;
        connect particulateMonitor.particulateMeasurementOut to dataLogger.particulateIn;
        connect dataLogger.averagedOut to localDataBuffer.bufferIn;
        connect localDataBuffer.bufferOut to telemetryModem.recordIn;

        interface modemToNetwork : MobileNetworkInterface connect
            sourceEnd ::> telemetryModem.mobileLink to targetEnd ::> mobileNetwork.networkPort;
        interface networkToValidator : MobileNetworkInterface connect
            sourceEnd ::> mobileNetwork.networkPort to targetEnd ::> dataValidator.receivedIn;

        connect dataValidator.validatedOut to alertService.validatedIn;
        connect dataValidator.validatedOut to openDataPublisher.validatedIn;
        connect alertService.alertOut to operator.alertIn;

        interface publisherToPortal : InspireExportInterface connect
            sourceEnd ::> openDataPublisher.exportOut to targetEnd ::> openDataPortal.exportIn;

        connect powerSystem.powerOut to gasAnalyser.powerIn;
        connect powerSystem.powerOut to particulateMonitor.powerIn;
        connect powerSystem.powerOut to dataLogger.powerIn;
        connect powerSystem.powerOut to localDataBuffer.powerIn;
        connect powerSystem.powerOut to telemetryModem.powerIn;
    }

    part airQualityMonitoringSystem : AirQualityMonitoringSystem;

    // ---------------- Requirements ----------------
    requirement <'AQ-01'> measureNo2O3 {
        doc /* Each station shall measure NO2 and O3 concentrations. */
    }

    requirement <'AQ-02'> measurePm {
        doc /* Each station shall measure PM2.5 and PM10 concentrations. */
    }

    requirement <'AQ-03'> averageAndTransmit {
        doc /* Stations shall transmit 10-minute averages to the data platform. */
        attribute averagingIntervalLimit : DurationValue = 10 [min];
    }

    requirement <'AQ-04'> flagImplausibleMeasurements {
        doc /* The data platform shall flag measurements that fail plausibility checks. */
    }

    requirement <'AQ-05'> publishValidatedHourlyValues {
        doc /* Validated hourly values shall be published on the open-data portal. */
    }

    requirement <'AQ-06'> pm10DailyMeanAlert {
        doc /* The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³. */
        subject alertService : AlertService;
        attribute pm10Threshold : Real = 50;
        require constraint { alertService.pm10DailyMeanThreshold > pm10Threshold }
    }

    requirement <'AQ-07'> autonomousSolarOperation {
        doc /* Stations shall operate autonomously on solar power for at least 5 days without sunshine. */
        subject powerSystem : PowerSystem;
        attribute minAutonomy : DurationValue = 5 [d];
        require constraint { powerSystem.autonomyDuration >= minAutonomy }
    }

    requirement <'AQ-08'> no2MeasurementUncertainty {
        doc /* Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value. */
        subject gasAnalyser : GasAnalyser;
        attribute maxUncertainty : Real = 25;
        require constraint { gasAnalyser.no2UncertaintyLimit <= maxUncertainty }
    }

    requirement <'AQ-09'> localBuffering {
        doc /* Stations shall buffer at least 7 days of data locally when the mobile network is unavailable. */
        subject localDataBuffer : LocalDataBuffer;
        attribute minBufferDuration : DurationValue = 7 [d];
        require constraint { localDataBuffer.bufferDuration >= minBufferDuration }
    }

    requirement <'AQ-10'> inspireExportFormat {
        doc /* Data exports shall follow the INSPIRE data specification for environmental monitoring facilities. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureNo2O3 by airQualityMonitoringSystem.gasAnalyser;
    satisfy measurePm by airQualityMonitoringSystem.particulateMonitor;
    satisfy averageAndTransmit by airQualityMonitoringSystem.dataLogger;
    satisfy averageAndTransmit by airQualityMonitoringSystem.telemetryModem;
    satisfy flagImplausibleMeasurements by airQualityMonitoringSystem.dataValidator;
    satisfy publishValidatedHourlyValues by airQualityMonitoringSystem.openDataPublisher;
    satisfy pm10DailyMeanAlert by airQualityMonitoringSystem.alertService;
    satisfy autonomousSolarOperation by airQualityMonitoringSystem.powerSystem;
    satisfy no2MeasurementUncertainty by airQualityMonitoringSystem.gasAnalyser;
    satisfy localBuffering by airQualityMonitoringSystem.localDataBuffer;
    satisfy inspireExportFormat by airQualityMonitoringSystem.openDataPublisher;

    // ---------------- Verification ----------------
    verification verifyGasMeasurement {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify measureNo2O3;
        }
    }

    verification verifyParticulateMeasurement {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify measurePm;
        }
    }

    verification verifyAveragingAndTransmission {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify averageAndTransmit;
        }
    }

    verification verifyPlausibilityFlagging {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify flagImplausibleMeasurements;
        }
    }

    verification verifyHourlyPublication {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify publishValidatedHourlyValues;
        }
    }

    verification verifyPm10Alert {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify pm10DailyMeanAlert;
        }
    }

    verification verifyAutonomousOperation {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify autonomousSolarOperation;
        }
    }

    verification verifyNo2Uncertainty {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify no2MeasurementUncertainty;
        }
    }

    verification verifyLocalBuffering {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify localBuffering;
        }
    }

    verification inspectInspireCompliance {
        subject testSubject : AirQualityMonitoringSystem;
        objective {
            verify inspireExportFormat;
        }
    }
}
```