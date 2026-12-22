```json
{
  "system_name": "AirQualityMonitoringSystem",
  "description": "The AirQualityMonitoringSystem is a solar-powered ambient air quality monitoring station with an associated data platform. At the station, a gas analyser measures NO2 and O3, a particulate monitor measures PM2.5 and PM10, and a data logger forms 10-minute averages. Averages are held in a local buffer that retains at least 7 days of data, and a telemetry modem transmits them over the mobile network. On the data platform, a validator flags measurements that fail plausibility checks, an alert service notifies the operator when the PM10 daily mean exceeds 50 µg/m³, and an open-data publisher releases validated hourly values in INSPIRE-conformant form on the open-data portal. A power system provides at least 5 days of autonomous operation without sunshine.",
  "boundary": [
    "Inside: gasAnalyser, particulateMonitor, dataLogger, localDataBuffer, telemetryModem, powerSystem, dataValidator, alertService, openDataPublisher",
    "Outside: operator (receives alerts), openDataPortal (consumes published data), mobileNetwork (carrier transport), ambientAir (measured medium)"
  ],
  "components": [
    {
      "name": "GasAnalyser",
      "usage_name": "gasAnalyser",
      "description": "Measures NO2 and O3 concentrations in ambient air and keeps NO2 measurement uncertainty at the hourly limit value within 25 %.",
      "parent": null,
      "ports": [
        {"name": "sampleInlet", "port_type": "AmbientAirPort", "direction": "in", "items": ["AmbientAir"]},
        {"name": "gasMeasurementOut", "port_type": "GasMeasurementPort", "direction": "out", "items": ["GasConcentrationSample"]},
        {"name": "powerIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]}
      ],
      "attributes": [
        {"name": "no2UncertaintyLimit", "type": "Real", "value": 25, "unit": "%", "source_requirement": "AQ-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ParticulateMonitor",
      "usage_name": "particulateMonitor",
      "description": "Measures PM2.5 and PM10 mass concentrations in ambient air.",
      "parent": null,
      "ports": [
        {"name": "sampleInlet", "port_type": "AmbientAirPort", "direction": "in", "items": ["AmbientAir"]},
        {"name": "particulateMeasurementOut", "port_type": "ParticulateMeasurementPort", "direction": "out", "items": ["ParticulateConcentrationSample"]},
        {"name": "powerIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DataLogger",
      "usage_name": "dataLogger",
      "description": "Collects gas and particulate measurements and forms 10-minute averages for onward storage and transmission.",
      "parent": null,
      "ports": [
        {"name": "gasIn", "port_type": "GasMeasurementPort", "direction": "in", "items": ["GasConcentrationSample"]},
        {"name": "particulateIn", "port_type": "ParticulateMeasurementPort", "direction": "in", "items": ["ParticulateConcentrationSample"]},
        {"name": "averagedOut", "port_type": "LocalStoragePort", "direction": "out", "items": ["AveragedRecord"]},
        {"name": "powerIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]}
      ],
      "attributes": [
        {"name": "averagingInterval", "type": "DurationValue", "value": 10, "unit": "min", "source_requirement": "AQ-03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LocalDataBuffer",
      "usage_name": "localDataBuffer",
      "description": "Stores averaged records on the station so that at least 7 days of data are retained while the mobile network is unavailable.",
      "parent": null,
      "ports": [
        {"name": "bufferIn", "port_type": "LocalStoragePort", "direction": "in", "items": ["AveragedRecord"]},
        {"name": "bufferOut", "port_type": "AveragedDataPort", "direction": "out", "items": ["AveragedRecord"]},
        {"name": "powerIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]}
      ],
      "attributes": [
        {"name": "bufferDuration", "type": "DurationValue", "value": 7, "unit": "days", "source_requirement": "AQ-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TelemetryModem",
      "usage_name": "telemetryModem",
      "description": "Transmits 10-minute averaged records from the local buffer to the data platform over the mobile network.",
      "parent": null,
      "ports": [
        {"name": "recordIn", "port_type": "AveragedDataPort", "direction": "in", "items": ["AveragedRecord"]},
        {"name": "mobileLink", "port_type": "MobileNetworkPort", "direction": "inout", "items": ["AveragedRecord"]},
        {"name": "powerIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerSystem",
      "usage_name": "powerSystem",
      "description": "Harvests solar energy and stores it so the station runs autonomously for at least 5 days without sunshine.",
      "parent": null,
      "ports": [
        {"name": "powerOut", "port_type": "ElectricalPowerPort", "direction": "out", "items": ["ElectricalPower"]}
      ],
      "attributes": [
        {"name": "autonomyDuration", "type": "DurationValue", "value": 5, "unit": "days", "source_requirement": "AQ-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DataValidator",
      "usage_name": "dataValidator",
      "description": "Runs plausibility checks on received averaged records and flags those that fail, producing validated records.",
      "parent": null,
      "ports": [
        {"name": "receivedIn", "port_type": "AveragedDataPort", "direction": "in", "items": ["AveragedRecord"]},
        {"name": "validatedOut", "port_type": "ValidatedDataPort", "direction": "out", "items": ["ValidatedRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AlertService",
      "usage_name": "alertService",
      "description": "Computes the PM10 daily mean from validated records and alerts the operator when it exceeds 50 µg/m³.",
      "parent": null,
      "ports": [
        {"name": "validatedIn", "port_type": "ValidatedDataPort", "direction": "in", "items": ["ValidatedRecord"]},
        {"name": "alertOut", "port_type": "OperatorAlertPort", "direction": "out", "items": ["OperatorAlert"]}
      ],
      "attributes": [
        {"name": "pm10DailyMeanThreshold", "type": "Real", "value": 50, "unit": "µg/m³", "source_requirement": "AQ-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OpenDataPublisher",
      "usage_name": "openDataPublisher",
      "description": "Aggregates validated records into hourly values and exports them in an INSPIRE environmental monitoring facilities data specification to the open-data portal.",
      "parent": null,
      "ports": [
        {"name": "validatedIn", "port_type": "ValidatedDataPort", "direction": "in", "items": ["ValidatedRecord"]},
        {"name": "exportOut", "port_type": "OpenDataExportPort", "direction": "out", "items": ["InspireDataset"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Operator",
      "usage_name": "operator",
      "description": "Person responsible for the station who receives alerts.",
      "parent": null,
      "ports": [
        {"name": "alertIn", "port_type": "OperatorAlertPort", "direction": "in", "items": ["OperatorAlert"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "OpenDataPortal",
      "usage_name": "openDataPortal",
      "description": "External open-data portal that publishes the validated hourly values.",
      "parent": null,
      "ports": [
        {"name": "exportIn", "port_type": "OpenDataExportPort", "direction": "in", "items": ["InspireDataset"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "MobileNetwork",
      "usage_name": "mobileNetwork",
      "description": "External mobile carrier network providing the transport link between the station and the data platform.",
      "parent": null,
      "ports": [
        {"name": "networkPort", "port_type": "MobileNetworkPort", "direction": "inout", "items": ["AveragedRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "AmbientAir",
      "usage_name": "ambientAir",
      "description": "External ambient air, the medium sampled by the station.",
      "parent": null,
      "ports": [
        {"name": "airOut", "port_type": "AmbientAirPort", "direction": "out", "items": ["AmbientAir"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "AmbientAirPort",
    "GasMeasurementPort",
    "ParticulateMeasurementPort",
    "AveragedDataPort",
    "LocalStoragePort",
    "MobileNetworkPort",
    "ElectricalPowerPort",
    "ValidatedDataPort",
    "OperatorAlertPort",
    "OpenDataExportPort"
  ],
  "interfaces": [
    "MobileNetworkInterface",
    "InspireExportInterface"
  ],
  "connections": [
    {"name": "ambientToGas", "source": "ambientAir.airOut", "target": "gasAnalyser.sampleInlet", "interface": null, "description": "Ambient air supplied to the gas analyser inlet."},
    {"name": "ambientToParticulate", "source": "ambientAir.airOut", "target": "particulateMonitor.sampleInlet", "interface": null, "description": "Ambient air supplied to the particulate monitor inlet."},
    {"name": "gasToLogger", "source": "gasAnalyser.gasMeasurementOut", "target": "dataLogger.gasIn", "interface": null, "description": "NO2 and O3 samples passed to the data logger."},
    {"name": "particulateToLogger", "source": "particulateMonitor.particulateMeasurementOut", "target": "dataLogger.particulateIn", "interface": null, "description": "PM2.5 and PM10 samples passed to the data logger."},
    {"name": "loggerToBuffer", "source": "dataLogger.averagedOut", "target": "localDataBuffer.bufferIn", "interface": null, "description": "10-minute averaged records written to the local buffer."},
    {"name": "bufferToModem", "source": "localDataBuffer.bufferOut", "target": "telemetryModem.recordIn", "interface": null, "description": "Buffered records released to the telemetry modem for transmission."},
    {"name": "modemToNetwork", "source": "telemetryModem.mobileLink", "target": "mobileNetwork.networkPort", "interface": "MobileNetworkInterface", "description": "Records transmitted over the mobile network."},
    {"name": "networkToValidator", "source": "mobileNetwork.networkPort", "target": "dataValidator.receivedIn", "interface": "MobileNetworkInterface", "description": "Records delivered from the mobile network to the data platform validator."},
    {"name": "validatorToAlert", "source": "dataValidator.validatedOut", "target": "alertService.validatedIn", "interface": null, "description": "Validated records provided to the alert service."},
    {"name": "validatorToPublisher", "source": "dataValidator.validatedOut", "target": "openDataPublisher.validatedIn", "interface": null, "description": "Validated records provided to the open-data publisher."},
    {"name": "alertToOperator", "source": "alertService.alertOut", "target": "operator.alertIn", "interface": null, "description": "PM10 daily mean alert delivered to the operator."},
    {"name": "publisherToPortal", "source": "openDataPublisher.exportOut", "target": "openDataPortal.exportIn", "interface": "InspireExportInterface", "description": "INSPIRE-conformant hourly dataset published to the open-data portal."},
    {"name": "powerToGas", "source": "powerSystem.powerOut", "target": "gasAnalyser.powerIn", "interface": null, "description": "Electrical power supplied to the gas analyser."},
    {"name": "powerToParticulate", "source": "powerSystem.powerOut", "target": "particulateMonitor.powerIn", "interface": null, "description": "Electrical power supplied to the particulate monitor."},
    {"name": "powerToLogger", "source": "powerSystem.powerOut", "target": "dataLogger.powerIn", "interface": null, "description": "Electrical power supplied to the data logger."},
    {"name": "powerToBuffer", "source": "powerSystem.powerOut", "target": "localDataBuffer.powerIn", "interface": null, "description": "Electrical power supplied to the local buffer."},
    {"name": "powerToModem", "source": "powerSystem.powerOut", "target": "telemetryModem.powerIn", "interface": null, "description": "Electrical power supplied to the telemetry modem."}
  ],
  "allocations": [
    {"requirement_id": "AQ-01", "components": ["gasAnalyser"], "rationale": "NO2 and O3 measurement is performed solely by the gas analyser."},
    {"requirement_id": "AQ-02", "components": ["particulateMonitor"], "rationale": "PM2.5 and PM10 measurement is performed solely by the particulate monitor."},
    {"requirement_id": "AQ-03", "components": ["dataLogger", "telemetryModem"], "rationale": "The data logger forms the 10-minute averages (averaging interval constraint); the telemetry modem performs the transmission to the platform. Both are genuinely involved."},
    {"requirement_id": "AQ-04", "components": ["dataValidator"], "rationale": "Plausibility checks and flagging are performed by the data validator on the platform."},
    {"requirement_id": "AQ-05", "components": ["openDataPublisher"], "rationale": "Hourly aggregation and publication of validated values is performed by the open-data publisher."},
    {"requirement_id": "AQ-06", "components": ["alertService"], "rationale": "The PM10 daily mean threshold check and operator alerting are performed by the alert service."},
    {"requirement_id": "AQ-07", "components": ["powerSystem"], "rationale": "Autonomy without sunshine is a property of the solar and energy storage subsystem."},
    {"requirement_id": "AQ-08", "components": ["gasAnalyser"], "rationale": "NO2 measurement uncertainty is a performance property of the gas analyser."},
    {"requirement_id": "AQ-09", "components": ["localDataBuffer"], "rationale": "Local retention of at least 7 days of data during network outages is performed by the local buffer."},
    {"requirement_id": "AQ-10", "components": ["openDataPublisher"], "rationale": "The export format conforming to the INSPIRE specification is produced by the open-data publisher."}
  ],
  "verifications": [
    {"name": "verifyGasMeasurement", "requirement_ids": ["AQ-01"], "method": "test", "description": "Expose the gas analyser to reference NO2 and O3 gas standards and confirm that both species are reported."},
    {"name": "verifyParticulateMeasurement", "requirement_ids": ["AQ-02"], "method": "test", "description": "Expose the particulate monitor to reference aerosol and confirm that PM2.5 and PM10 are reported."},
    {"name": "verifyAveragingAndTransmission", "requirement_ids": ["AQ-03"], "method": "test", "description": "Run the station for several hours and confirm that 10-minute averages are formed and received by the platform at the 10-minute interval."},
    {"name": "verifyPlausibilityFlagging", "requirement_ids": ["AQ-04"], "method": "test", "description": "Inject out-of-range and implausible records and confirm that the validator flags each of them."},
    {"name": "verifyHourlyPublication", "requirement_ids": ["AQ-05"], "method": "demonstration", "description": "Demonstrate that validated hourly values appear on the open-data portal after a test period."},
    {"name": "verifyPm10Alert", "requirement_ids": ["AQ-06"], "method": "test", "description": "Feed a PM10 daily mean above 50 µg/m³ and confirm that the operator receives an alert; confirm no alert below the threshold."},
    {"name": "verifyAutonomousOperation", "requirement_ids": ["AQ-07"], "method": "demonstration", "description": "Operate the station with solar input disabled for 5 days and confirm continuous measurement and transmission."},
    {"name": "verifyNo2Uncertainty", "requirement_ids": ["AQ-08"], "method": "test", "description": "Evaluate NO2 measurement uncertainty at the hourly limit value using a calibration against reference standards and confirm it is at or below 25 %."},
    {"name": "verifyLocalBuffering", "requirement_ids": ["AQ-09"], "method": "test", "description": "Disconnect the mobile network for 7 days and confirm that all records are retained locally and delivered after reconnection."},
    {"name": "inspectInspireCompliance", "requirement_ids": ["AQ-10"], "method": "inspection", "description": "Inspect exported datasets against the INSPIRE data specification for environmental monitoring facilities."}
  ],
  "assumptions": [
    "The data platform is inside the system boundary because AQ-04, AQ-05 and AQ-06 require platform functions.",
    "Measurement sampling is by a shared ambient air inlet, which is not specified in the requirements.",
    "Hourly values are derived from 10-minute averages on the platform; the aggregation method is not specified.",
    "The local buffer sits between the data logger and the modem, so all averages pass through it (store-and-forward).",
    "Connectivity to the data platform uses the mobile network as the only transport; no alternative link is required.",
    "Plausibility check rules are not defined in the requirements and are assumed to be configured on the validator.",
    "The PM10 daily mean is computed on the platform from validated records; the operator alert channel is not specified.",
    "The solar and energy storage sizing that delivers 5 days of autonomy is a design decision not stated in the requirements.",
    "Measurement technologies for NO2, O3, PM2.5 and PM10 are not specified and are assumed to be commercially available analysers.",
    "The INSPIRE data specification is applied to the publication export; the data model mapping is an assumption.",
    "The operator and open-data portal are external actors and their internal behaviour is out of scope.",
    "Power distribution to all station components is a single shared power bus, which is an assumed simplification."
  ]
}
```