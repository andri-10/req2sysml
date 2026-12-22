```json
{
  "system_name": "FleetTelematicsSystem",
  "description": "A fleet management system consisting of an in-vehicle telematics unit and in-cab tablet on each truck, plus a fleet backend. The telematics unit reports position every 60 s while ignition is on, logs cargo temperature every 2 minutes, downloads driving/rest times from the digital tachograph, and buffers up to 30 days of data when out of coverage. The backend ingests data, evaluates temperature alerts against shipment ranges, filters location visibility by working hours, serves a dispatcher live-map and alert UI, dispatches transport orders to the tablet, and exposes a REST API through which delivery confirmations are forwarded to the customer TMS and third-party TMS products integrate.",
  "boundary": [
    "Inside: TelematicsUnit, InCabTablet, FleetBackend (with its internal parts), DispatcherConsole",
    "Inside: logical connectivity functions between truck and backend (modelled as interfaces, not as a separate component)",
    "Outside: Driver (human actor), Dispatcher (human actor)",
    "Outside: DigitalTachograph (existing truck equipment), CargoTemperatureSensor (existing/associated sensor), PositionSource (GNSS)",
    "Outside: CustomerTms and third-party TMS products (external systems)",
    "Outside: cellular network"
  ],
  "components": [
    {
      "name": "TelematicsUnit",
      "usage_name": "telematicsUnit",
      "description": "In-vehicle unit that samples position and cargo temperature, reads the digital tachograph, buffers data locally while out of coverage and uploads to the backend.",
      "parent": null,
      "ports": [
        {"name": "backendLink", "port_type": "TruckBackendPort", "direction": "inout", "items": ["PositionReport", "TemperatureLogRecord", "TachographRecord"]},
        {"name": "tachographPort", "port_type": "TachographDataPort", "direction": "in", "items": ["TachographRecord"]},
        {"name": "temperaturePort", "port_type": "TemperatureSensorPort", "direction": "in", "items": ["TemperatureSample"]},
        {"name": "positionPort", "port_type": "PositionInputPort", "direction": "in", "items": ["PositionFix"]},
        {"name": "ignitionPort", "port_type": "IgnitionSignalPort", "direction": "in", "items": ["IgnitionState"]}
      ],
      "attributes": [
        {"name": "positionReportInterval", "type": "DurationValue", "value": "60", "unit": "s", "source_requirement": "FT-01"},
        {"name": "temperatureLogInterval", "type": "DurationValue", "value": "2", "unit": "min", "source_requirement": "FT-02"},
        {"name": "offlineStorageDuration", "type": "DurationValue", "value": "30", "unit": "day", "source_requirement": "FT-08"}
      ],
      "multiplicity": "1 per truck",
      "external": false
    },
    {
      "name": "InCabTablet",
      "usage_name": "inCabTablet",
      "description": "Driver-facing tablet that receives and displays new transport orders and returns delivery confirmations.",
      "parent": null,
      "ports": [
        {"name": "backendLink", "port_type": "TabletBackendPort", "direction": "inout", "items": ["TransportOrder", "DeliveryConfirmation"]}
      ],
      "attributes": [],
      "multiplicity": "1 per truck",
      "external": false
    },
    {
      "name": "FleetBackend",
      "usage_name": "fleetBackend",
      "description": "Backend that ingests truck data and hosts the services for tracking, alerting, order dispatch, privacy filtering and integration.",
      "parent": null,
      "ports": [
        {"name": "truckLink", "port_type": "TruckBackendPort", "direction": "inout", "items": ["PositionReport", "TemperatureLogRecord", "TachographRecord"]},
        {"name": "tabletLink", "port_type": "TabletBackendPort", "direction": "inout", "items": ["TransportOrder", "DeliveryConfirmation"]},
        {"name": "dispatcherLink", "port_type": "DispatcherPort", "direction": "inout", "items": ["VisiblePosition", "TemperatureAlert"]},
        {"name": "tmsApi", "port_type": "TmsRestPort", "direction": "inout", "items": ["DeliveryConfirmation", "TransportOrder"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TelemetryIngestService",
      "usage_name": "telemetryIngestService",
      "description": "Receives and stores position, temperature and tachograph records from telematics units, including back-filled buffered data.",
      "parent": "FleetBackend",
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TemperatureAlertService",
      "usage_name": "temperatureAlertService",
      "description": "Compares logged cargo temperature with the range configured for the shipment and raises an alert to the dispatcher on violation.",
      "parent": "FleetBackend",
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LocationPrivacyFilter",
      "usage_name": "locationPrivacyFilter",
      "description": "Withholds driver location data recorded outside working hours from dispatcher-facing outputs.",
      "parent": "FleetBackend",
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OrderDispatchService",
      "usage_name": "orderDispatchService",
      "description": "Manages transport orders and delivers new orders to the in-cab tablet; receives delivery confirmations.",
      "parent": "FleetBackend",
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TmsIntegrationApi",
      "usage_name": "tmsIntegrationApi",
      "description": "REST API for third-party TMS products; also forwards delivery confirmations to the customer TMS.",
      "parent": "FleetBackend",
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DispatcherConsole",
      "usage_name": "dispatcherConsole",
      "description": "Dispatcher web UI showing all trucks on a live map and presenting temperature alerts.",
      "parent": null,
      "ports": [
        {"name": "backendLink", "port_type": "DispatcherPort", "direction": "inout", "items": ["VisiblePosition", "TemperatureAlert"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DigitalTachograph",
      "usage_name": "digitalTachograph",
      "description": "Existing truck tachograph holding driving and rest times.",
      "parent": null,
      "ports": [
        {"name": "dataOut", "port_type": "TachographDataPort", "direction": "out", "items": ["TachographRecord"]}
      ],
      "attributes": [],
      "multiplicity": "1 per truck",
      "external": true
    },
    {
      "name": "CargoTemperatureSensor",
      "usage_name": "cargoTemperatureSensor",
      "description": "Sensor measuring cargo compartment temperature.",
      "parent": null,
      "ports": [
        {"name": "sampleOut", "port_type": "TemperatureSensorPort", "direction": "out", "items": ["TemperatureSample"]}
      ],
      "attributes": [],
      "multiplicity": "1 per truck",
      "external": true
    },
    {
      "name": "PositionSource",
      "usage_name": "positionSource",
      "description": "GNSS receiver and vehicle ignition signal source.",
      "parent": null,
      "ports": [
        {"name": "fixOut", "port_type": "PositionInputPort", "direction": "out", "items": ["PositionFix"]},
        {"name": "ignitionOut", "port_type": "IgnitionSignalPort", "direction": "out", "items": ["IgnitionState"]}
      ],
      "attributes": [],
      "multiplicity": "1 per truck",
      "external": true
    },
    {
      "name": "CustomerTms",
      "usage_name": "customerTms",
      "description": "Customer transport management system receiving delivery confirmations and integrating via REST.",
      "parent": null,
      "ports": [
        {"name": "apiClient", "port_type": "TmsRestPort", "direction": "inout", "items": ["DeliveryConfirmation", "TransportOrder"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "TruckBackendPort",
    "TabletBackendPort",
    "DispatcherPort",
    "TmsRestPort",
    "TachographDataPort",
    "TemperatureSensorPort",
    "PositionInputPort",
    "IgnitionSignalPort"
  ],
  "interfaces": [
    "TruckBackendInterface",
    "TabletBackendInterface",
    "DispatcherInterface",
    "TmsRestInterface",
    "TachographInterface",
    "TemperatureSensorInterface",
    "PositionInterface",
    "IgnitionInterface"
  ],
  "connections": [
    {"name": "truckToBackend", "source": "telematicsUnit.backendLink", "target": "fleetBackend.truckLink", "interface": "TruckBackendInterface", "description": "Position, temperature and tachograph uploads."},
    {"name": "tabletToBackend", "source": "inCabTablet.backendLink", "target": "fleetBackend.tabletLink", "interface": "TabletBackendInterface", "description": "Transport orders to tablet; delivery confirmations back."},
    {"name": "backendToDispatcher", "source": "fleetBackend.dispatcherLink", "target": "dispatcherConsole.backendLink", "interface": "DispatcherInterface", "description": "Privacy-filtered positions and temperature alerts."},
    {"name": "backendToTms", "source": "fleetBackend.tmsApi", "target": "customerTms.apiClient", "interface": "TmsRestInterface", "description": "REST integration with customer and third-party TMS."},
    {"name": "tachographToTelematics", "source": "digitalTachograph.dataOut", "target": "telematicsUnit.tachographPort", "interface": "TachographInterface", "description": "Driving and rest time download."},
    {"name": "sensorToTelematics", "source": "cargoTemperatureSensor.sampleOut", "target": "telematicsUnit.temperaturePort", "interface": "TemperatureSensorInterface", "description": "Cargo temperature samples."},
    {"name": "positionToTelematics", "source": "positionSource.fixOut", "target": "telematicsUnit.positionPort", "interface": "PositionInterface", "description": "GNSS position fixes."},
    {"name": "ignitionToTelematics", "source": "positionSource.ignitionOut", "target": "telematicsUnit.ignitionPort", "interface": "IgnitionInterface", "description": "Ignition state."}
  ],
  "allocations": [
    {"requirement_id": "FT-01", "components": ["telematicsUnit"], "rationale": "The unit samples position and sends it every 60 s while ignition is on."},
    {"requirement_id": "FT-02", "components": ["telematicsUnit"], "rationale": "The unit samples and logs cargo temperature every 2 minutes; the backend stores it, but the logging cadence is owned by the unit."},
    {"requirement_id": "FT-03", "components": ["temperatureAlertService"], "rationale": "Alert evaluation against the shipment range is a backend function."},
    {"requirement_id": "FT-04", "components": ["dispatcherConsole"], "rationale": "The live map is rendered on the dispatcher console, fed by the backend."},
    {"requirement_id": "FT-05", "components": ["orderDispatchService", "inCabTablet"], "rationale": "The backend sends orders and the tablet delivers them to the driver."},
    {"requirement_id": "FT-06", "components": ["telematicsUnit"], "rationale": "The unit downloads data from the tachograph."},
    {"requirement_id": "FT-07", "components": ["tmsIntegrationApi"], "rationale": "The integration API forwards confirmations to the customer TMS."},
    {"requirement_id": "FT-08", "components": ["telematicsUnit"], "rationale": "Local buffering is a unit function."},
    {"requirement_id": "FT-09", "components": ["locationPrivacyFilter"], "rationale": "The filter withholds off-hours location data from dispatchers."},
    {"requirement_id": "FT-10", "components": ["tmsIntegrationApi"], "rationale": "The REST API is provided by the integration component."}
  ],
  "verifications": [
    {"name": "positionIntervalTest", "requirement_ids": ["FT-01"], "method": "test", "description": "With ignition on, measure the interval between position reports at the backend; expect 60 s. Verify no reports with ignition off."},
    {"name": "temperatureLogIntervalTest", "requirement_ids": ["FT-02"], "method": "test", "description": "Check timestamps of logged cargo temperature records for 2-minute spacing."},
    {"name": "temperatureAlertTest", "requirement_ids": ["FT-03"], "method": "test", "description": "Inject temperature values inside and outside the shipment range and verify that the dispatcher receives an alert only when outside."},
    {"name": "liveMapDemonstration", "requirement_ids": ["FT-04"], "method": "demonstration", "description": "Demonstrate that all active trucks appear on the live map and update."},
    {"name": "orderDeliveryTest", "requirement_ids": ["FT-05"], "method": "test", "description": "Create a transport order and verify it appears on the target tablet."},
    {"name": "tachographDownloadTest", "requirement_ids": ["FT-06"], "method": "test", "description": "Connect to a tachograph (or simulator) and verify that driving and rest times are downloaded and reach the backend."},
    {"name": "deliveryForwardingTest", "requirement_ids": ["FT-07"], "method": "test", "description": "Submit a delivery confirmation and verify that it is received by a customer TMS test endpoint."},
    {"name": "offlineBufferTest", "requirement_ids": ["FT-08"], "method": "test", "description": "Simulate loss of coverage for 30 days and verify that no data is lost and that it is uploaded on reconnection. Complement with a storage-sizing analysis."},
    {"name": "privacyFilterTest", "requirement_ids": ["FT-09"], "method": "test", "description": "Record positions inside and outside working hours and verify that only in-hours positions are visible to dispatchers."},
    {"name": "restApiTest", "requirement_ids": ["FT-10"], "method": "test", "description": "Exercise the REST API with a third-party TMS client and verify the documented endpoints and behaviour."}
  ],
  "assumptions": [
    "Working hours are defined per driver (or per shift) and are available to the backend; their source and format are not specified.",
    "The shipment temperature range is supplied with the transport order or shipment data and is available to the backend.",
    "The 'system' in FT-02 is allocated to the telematics unit as the sampling and logging point; the backend persists the records.",
    "Telematics-unit-to-backend communication uses cellular data; the network is outside the system boundary.",
    "The in-cab tablet and telematics unit are separate devices; the tablet communicates with the backend directly.",
    "The delivery confirmation originates on the in-cab tablet (driver action).",
    "CustomerTms is modelled as a single external system that is also representative of third-party TMS clients of the REST API.",
    "Position reports are suppressed while ignition is off, and the 60 s interval applies only while it is on.",
    "The privacy filter acts on dispatcher-facing outputs (map and alert views); raw data may still be stored in the backend for legal purposes such as tachograph compliance.",
    "Position reports and temperature records use the telematics unit's buffered timestamps so back-filled data after an outage keeps the correct time order.",
    "The tachograph download frequency and mechanism are not specified; it is assumed to be a periodic or on-demand download via the vehicle interface.",
    "The 30-day figure is treated as a maximum storage capacity of the unit (<=), as per the stated constraint.",
    "Authentication, authorisation and security are not covered because no requirement states them.",
    "The live map is assumed to display only trucks whose location data is permitted by the privacy filter, which is interpreted as 'all trucks' during working hours."
  ]
}
```