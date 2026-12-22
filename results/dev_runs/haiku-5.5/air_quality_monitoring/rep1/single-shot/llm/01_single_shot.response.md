```sysml
package UrbanAirQualityMonitoringModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def RawMeasurement;
    item def AveragedMeasurement;
    item def ValidatedMeasurement;
    item def HourlyValue;
    item def OperatorAlert;

    // ---------------- Ports ----------------
    port def RawDataPort {
        out item data : RawMeasurement;
    }
    port def AveragedDataPort {
        out item data : AveragedMeasurement;
    }
    port def ValidatedDataPort {
        out item data : ValidatedMeasurement;
    }
    port def HourlyDataPort {
        out item data : HourlyValue;
    }
    port def AlertPort {
        out item alert : OperatorAlert;
    }

    // ---------------- Structure: station ----------------
    part def GasSensor {
        port rawOut : RawDataPort;
        attribute no2RelativeUncertainty : Real;
    }

    part def ParticulateSensor {
        port rawOut : RawDataPort;
    }

    part def DataLogger {
        port gasIn : ~RawDataPort;
        port pmIn : ~RawDataPort;
        port avgOut : AveragedDataPort;
        attribute averagingPeriod : DurationValue;
        attribute bufferDuration : DurationValue;
    }

    part def Transmitter {
        port avgIn : ~AveragedDataPort;
        port uplink : AveragedDataPort;
    }

    part def SolarPowerSystem {
        attribute autonomyDuration : DurationValue;
    }

    part def Station {
        part gasSensor : GasSensor;
        part particulateSensor : ParticulateSensor;
        part dataLogger : DataLogger;
        part transmitter : Transmitter;
        part solarPower : SolarPowerSystem;

        connect gasSensor.rawOut to dataLogger.gasIn;
        connect particulateSensor.rawOut to dataLogger.pmIn;
        connect dataLogger.avgOut to transmitter.avgIn;
    }

    // ---------------- Structure: data platform ----------------
    part def DataValidator {
        port uplinkIn : ~AveragedDataPort;
        port validOut : ValidatedDataPort;
        attribute plausibilityChecksEnabled : Boolean;
    }

    part def DataPublisher {
        port validIn : ~ValidatedDataPort;
        port hourlyOut : HourlyDataPort;
    }

    part def AlertService {
        port validIn : ~ValidatedDataPort;
        port alertOut : AlertPort;
        attribute pm10AlertThreshold : Real;
    }

    part def DataPlatform {
        part validator : DataValidator;
        part publisher : DataPublisher;
        part alerting : AlertService;

        connect validator.validOut to publisher.validIn;
        connect validator.validOut to alerting.validIn;
    }

    // ---------------- Structure: open-data portal ----------------
    part def OpenDataPortal {
        port hourlyIn : ~HourlyDataPort;
    }

    // ---------------- Structure: network ----------------
    // The national environment agency is external and is not modeled here.
    part def UrbanAirQualityNetwork {
        attribute plannedStationCount : Integer = 40;
        part station : Station;
        part dataPlatform : DataPlatform;
        part openDataPortal : OpenDataPortal;

        connect station.transmitter.uplink to dataPlatform.validator.uplinkIn;
        connect dataPlatform.publisher.hourlyOut to openDataPortal.hourlyIn;
    }

    part urbanAirQualityNetwork : UrbanAirQualityNetwork;

    // ---------------- Requirements ----------------
    requirement <'AQ-01'> aq01GasMeasurement {
        doc /* Each station shall measure NO2 and O3 concentrations. */
    }

    requirement <'AQ-02'> aq02ParticulateMeasurement {
        doc /* Each station shall measure PM2.5 and PM10 concentrations. */
    }

    requirement <'AQ-03'> aq03TenMinuteAverages {
        doc /* Stations shall transmit 10-minute averages to the data platform. */
        subject dataLogger : DataLogger;
        attribute requiredAveragingPeriod : DurationValue = 10 [min];
        require constraint { dataLogger.averagingPeriod == requiredAveragingPeriod }
    }

    requirement <'AQ-04'> aq04PlausibilityFlagging {
        doc /* The data platform shall flag measurements that fail plausibility checks. */
    }

    requirement <'AQ-05'> aq05HourlyPublication {
        doc /* Validated hourly values shall be published on the open-data portal. */
    }

    requirement <'AQ-06'> aq06Pm10Alert {
        doc /* The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³. */
        subject alerting : AlertService;
        attribute pm10Limit : Real = 50;
        require constraint { alerting.pm10AlertThreshold == pm10Limit }
    }

    requirement <'AQ-07'> aq07SolarAutonomy {
        doc /* Stations shall operate autonomously on solar power for at least 5 days without sunshine. */
        subject solarPower : SolarPowerSystem;
        attribute minAutonomy : DurationValue = 120 [h];
        require constraint { solarPower.autonomyDuration >= minAutonomy }
    }

    requirement <'AQ-08'> aq08No2Uncertainty {
        doc /* Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value. */
        subject gasSensor : GasSensor;
        attribute maxUncertainty : Real = 25;
        require constraint { gasSensor.no2RelativeUncertainty <= maxUncertainty }
    }

    requirement <'AQ-09'> aq09LocalBuffer {
        doc /* Stations shall buffer at least 7 days of data locally when the mobile network is unavailable. */
        subject dataLogger : DataLogger;
        attribute minBufferDuration : DurationValue = 168 [h];
        require constraint { dataLogger.bufferDuration >= minBufferDuration }
    }

    requirement <'AQ-10'> aq10InspireExport {
        doc /* Data exports shall follow the INSPIRE data specification for environmental monitoring facilities. */
    }

    // ---------------- Satisfaction ----------------
    satisfy aq01GasMeasurement by urbanAirQualityNetwork.station.gasSensor;
    satisfy aq02ParticulateMeasurement by urbanAirQualityNetwork.station.particulateSensor;
    satisfy aq03TenMinuteAverages by urbanAirQualityNetwork.station.dataLogger;
    satisfy aq03TenMinuteAverages by urbanAirQualityNetwork.station.transmitter;
    satisfy aq04PlausibilityFlagging by urbanAirQualityNetwork.dataPlatform.validator;
    satisfy aq05HourlyPublication by urbanAirQualityNetwork.dataPlatform.publisher;
    satisfy aq05HourlyPublication by urbanAirQualityNetwork.openDataPortal;
    satisfy aq06Pm10Alert by urbanAirQualityNetwork.dataPlatform.alerting;
    satisfy aq07SolarAutonomy by urbanAirQualityNetwork.station.solarPower;
    satisfy aq08No2Uncertainty by urbanAirQualityNetwork.station.gasSensor;
    satisfy aq09LocalBuffer by urbanAirQualityNetwork.station.dataLogger;
    satisfy aq10InspireExport by urbanAirQualityNetwork.openDataPortal;

    // ---------------- Verification ----------------
    verification verifyStationMeasurement {
        subject testSubject : Station;
        objective {
            verify aq01GasMeasurement;
            verify aq02ParticulateMeasurement;
            verify aq03TenMinuteAverages;
            verify aq07SolarAutonomy;
            verify aq08No2Uncertainty;
            verify aq09LocalBuffer;
        }
    }

    verification verifyPlatformProcessing {
        subject testSubject : DataPlatform;
        objective {
            verify aq04PlausibilityFlagging;
            verify aq06Pm10Alert;
        }
    }

    verification verifyNetworkPublication {
        subject testSubject : UrbanAirQualityNetwork;
        objective {
            verify aq05HourlyPublication;
            verify aq10InspireExport;
        }
    }
}
```