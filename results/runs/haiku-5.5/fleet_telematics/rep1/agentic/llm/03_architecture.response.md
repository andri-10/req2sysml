```json
{
  "system_name": "FleetTelematicsSystem",
  "description": "The fleet telematics system tracks trucks and cargo, and supports dispatch and customer integration. An in-vehicle telematics unit reports position, logs cargo temperature, buffers data during network outages, and downloads driving and rest times from the digital tachograph. A fleet backend ingests this data, raises dispatcher alerts when cargo temperature leaves the shipment range, enforces working-hours visibility limits on driver location, and pushes transport orders to the driver tablet. A dispatcher interface shows all trucks on a live map. Delivery confirmations are forwarded to the customer TMS, and a REST API lets third-party TMS products integrate with the backend.",
  "boundary": [
    "Inside: telematicsUnit (in-vehicle telematics unit with position, temperature, offline storage, and tachograph download functions)",
    "Inside: fleetTrackingService (backend position ingestion, live truck position data, working-hours location filtering)",
    "Inside: cargoAlertService (backend evaluation of cargo temperature against shipment range and dispatcher alerting)",
    "Inside: orderDispatchService (backend transport order delivery to drivers)",
    "Inside: tmsIntegrationAdapter (outbound delivery confirmation forwarding to the customer TMS)",
    "Inside: fleetApiGateway (REST API exposed to third-party TMS products)",
    "Inside: dispatcherInterface (dispatcher user interface with live map and alerts)",
    "Outside: driverTablet (in-cab tablet, receives orders and emits delivery confirmations)",
    "Outside: digitalTachograph (vehicle-mounted tachograph, data source)",
    "Outside: customerTms (customer transport management system, receives confirmations)",
    "Outside: thirdPartyTms (third-party TMS products, API consumers)",
    "Outside: mobile network coverage and cellular carrier infrastructure"
  ],
  "components": [
    {
      "name": "TelematicsUnit",
      "usage_name": "telematicsUnit",
      "description": "In-vehicle telematics unit. Reports position every 60 s while ignition is on, logs cargo temperature every 2 minutes, stores up to 30 days of data during network outages, and downloads driving and rest times from the digital tachograph.",
      "parent": null,
      "ports": [
        {"name": "positionOut", "port_type": "PositionReportPort", "direction": "out", "items": ["PositionReport"]},
        {"name": "temperatureOut", "port_type": "TemperaturePort", "direction": "out", "items": ["TemperatureSample"]},
        {"name": "tachographIn", "port_type": "TachographPort", "direction": "in", "items": ["DrivingRestRecord"]}
      ],
      "attributes": [
        {"name": "positionReportingInterval", "type": "DurationValue", "value": 60, "unit": "seconds", "source_requirement": "FT-01"},
        {"name": "cargoLoggingInterval", "type": "DurationValue", "value": 2, "unit": "minutes", "source_requirement": "FT-02"},
        {"name": "offlineStorageLimit", "type": "DurationValue", "value": 30, "unit": "days", "source_requirement": "FT-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FleetTrackingService",
      "usage_name": "fleetTrackingService",
      "description": "Backend service that ingests truck position reports, maintains current truck positions, and serves position data to the dispatcher interface. Applies the working-hours visibility rule to driver location data.",
      "parent": null,
      "ports": [
        {"name": "positionIn", "port_type": "PositionReportPort", "direction": "in", "items": ["PositionReport"]},
        {"name": "truckPositionOut", "port_type": "TruckPositionPort", "direction": "out", "items": ["TruckPosition"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CargoAlertService",
      "usage_name": "cargoAlertService",
      "description": "Backend service that compares received cargo temperature samples with the temperature range set for each shipment and raises an alert to the dispatcher when the range is exceeded.",
      "parent": null,
      "ports": [
        {"name": "temperatureIn", "port_type": "TemperaturePort", "direction": "in", "items": ["TemperatureSample"]},
        {"name": "alertOut", "port_type": "AlertPort", "direction": "out", "items": ["DispatcherAlert"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OrderDispatchService",
      "usage_name": "orderDispatchService",
      "description": "Backend service that delivers new transport orders to the driver tablet of the assigned truck.",
      "parent": null,
      "ports": [
        {"name": "orderOut", "port_type": "OrderPort", "direction": "out", "items": ["TransportOrder"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TmsIntegrationAdapter",
      "usage_name": "tmsIntegrationAdapter",
      "description": "Backend adapter that receives delivery confirmations from the driver tablet and forwards them to the customer TMS.",
      "parent": null,
      "ports": [
        {"name": "confirmationIn", "port_type": "DeliveryConfirmationPort", "direction": "in", "items": ["DeliveryConfirmation"]},
        {"name": "tmsOut", "port_type": "DeliveryConfirmationPort", "direction": "out", "items": ["DeliveryConfirmation"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FleetApiGateway",
      "usage_name": "fleetApiGateway",
      "description": "Backend REST API gateway that exposes fleet data and services to third-party TMS products.",
      "parent": null,
      "ports": [
        {"name": "apiIn", "port_type": "ApiPort", "direction": "in", "items": ["ApiRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DispatcherInterface",
      "usage_name": "dispatcherInterface",
      "description": "User interface for dispatchers. Displays all trucks on a live map and shows cargo temperature alerts.",
      "parent": null,
      "ports": [
        {"name": "alertIn", "port_type": "AlertPort", "direction": "in", "items": ["DispatcherAlert"]},
        {"name": "mapIn", "port_type": "TruckPositionPort", "direction": "in", "items": ["TruckPosition"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DriverTablet",
      "usage_name": "driverTablet",
      "description": "In-cab tablet used by the driver. Receives transport orders and submits delivery confirmations. Outside the system boundary.",
      "parent": null,
      "ports": [
        {"name": "orderIn", "port_type": "OrderPort", "direction": "in", "items": ["TransportOrder"]},
        {"name": "confirmationOut", "port_type": "DeliveryConfirmationPort", "direction": "out", "items": ["DeliveryConfirmation"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "DigitalTachograph",
      "usage_name": "digitalTachograph",
      "description": "Vehicle-mounted digital tachograph that holds driving and rest time records. Outside the system boundary.",
      "parent": null,
      "ports": [
        {"name": "tachoOut", "port_type": "TachographPort", "direction": "out", "items": ["DrivingRestRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "CustomerTms",
      "usage_name": "customerTms",
      "description": "Customer transport management system that receives delivery confirmations. Outside the system boundary.",
      "parent": null,
      "ports": [
        {"name": "confirmationIn", "port_type": "DeliveryConfirmationPort", "direction": "in", "items": ["DeliveryConfirmation"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ThirdPartyTms",
      "usage_name": "thirdPartyTms",
      "description": "Third-party TMS products that integrate with the fleet backend through its REST API. Outside the system boundary.",
      "parent": null,
      "ports": [
        {"name": "apiOut", "port_type": "ApiPort", "direction": "out", "items": ["ApiRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "PositionReportPort",
    "TemperaturePort",
    "TachographPort",
    "TruckPositionPort",
    "AlertPort",
    "OrderPort",
    "DeliveryConfirmationPort",
    "ApiPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "positionReportLink",
      "source": "telematicsUnit.positionOut",
      "target": "fleetTrackingService.positionIn",
      "interface": null,
      "description": "Periodic truck position reports sent over the network while ignition is on."
    },
    {
      "name": "temperatureLink",
      "source": "telematicsUnit.temperatureOut",
      "target": "cargoAlertService.temperatureIn",
      "interface": null,
      "description": "Cargo temperature samples sent to the backend for range evaluation."
    },
    {
      "name": "tachographLink",
      "source": "digitalTachograph.tachoOut",
      "target": "telematicsUnit.tachographIn",
      "interface": null,
      "description": "Driving and rest time records downloaded from the digital tachograph."
    },
    {
      "name": "orderLink",
      "source": "orderDispatchService.orderOut",
      "target": "driverTablet.orderIn",
      "interface": null,
      "description": "New transport orders pushed to the driver tablet."
    },
    {
      "name": "confirmationUplink",
      "source": "driverTablet.confirmationOut",
      "target": "tmsIntegrationAdapter.confirmationIn",
      "interface": null,
      "description": "Delivery confirmations submitted from the driver tablet to the backend."
    },
    {
      "name": "customerConfirmationLink",
      "source": "tmsIntegrationAdapter.tmsOut",
      "target": "customerTms.confirmationIn",
      "interface": null,
      "description": "Delivery confirmations forwarded to the customer TMS."
    },
    {
      "name": "alertLink",
      "source": "cargoAlertService.alertOut",
      "target": "dispatcherInterface.alertIn",
      "interface": null,
      "description": "Temperature excursion alerts shown to the dispatcher."
    },
    {
      "name": "mapLink",
      "source": "fleetTrackingService.truckPositionOut",
      "target": "dispatcherInterface.mapIn",
      "interface": null,
      "description": "Truck positions for the live map, filtered by working-hours rules."
    },
    {
      "name": "thirdPartyApiLink",
      "source": "thirdPartyTms.apiOut",
      "target": "fleetApiGateway.apiIn",
      "interface": null,
      "description": "REST requests from third-party TMS products to the fleet backend."
    }
  ],
  "allocations": [
    {
      "requirement_id": "FT-01",
      "components": ["telematicsUnit"],
      "rationale": "Position is acquired and reported by the in-vehicle unit at the 60 s interval while ignition is on."
    },
    {
      "requirement_id": "FT-02",
      "components": ["telematicsUnit"],
      "rationale": "Cargo temperature is sampled and logged by the in-vehicle unit every 2 minutes."
    },
    {
      "requirement_id": "FT-03",
      "components": ["cargoAlertService"],
      "rationale": "The backend holds the shipment temperature range and performs the comparison and dispatcher alerting."
    },
    {
      "requirement_id": "FT-04",
      "components": ["dispatcherInterface"],
      "rationale": "The live map is a presentation function of the dispatcher interface."
    },
    {
      "requirement_id": "FT-05",
      "components": ["orderDispatchService"],
      "rationale": "Delivery of transport orders to the driver tablet is a backend dispatch function."
    },
    {
      "requirement_id": "FT-06",
      "components": ["telematicsUnit"],
      "rationale": "The unit is the vehicle-side data acquirer that reads driving and rest times from the digital tachograph."
    },
    {
      "requirement_id": "FT-07",
      "components": ["tmsIntegrationAdapter"],
      "rationale": "Forwarding of delivery confirmations to customer TMS systems is performed by the integration adapter."
    },
    {
      "requirement_id": "FT-08",
      "components": ["telematicsUnit"],
      "rationale": "Offline buffering of data on the unit is needed because the unit is the component that loses network coverage."
    },
    {
      "requirement_id": "FT-09",
      "components": ["fleetTrackingService"],
      "rationale": "The visibility restriction must be enforced where location data is served, before it reaches the dispatcher interface."
    },
    {
      "requirement_id": "FT-10",
      "components": ["fleetApiGateway"],
      "rationale": "The REST API for third-party TMS integration is provided by the API gateway."
    }
  ],
  "verifications": [
    {
      "name": "verifyPositionReportingInterval",
      "requirement_ids": ["FT-01"],
      "method": "test",
      "description": "Run the unit with ignition on for at least 30 minutes against a backend stub and check that position reports arrive at 60 s intervals within tolerance. Confirm no reports are sent with ignition off."
    },
    {
      "name": "verifyTemperatureLoggingInterval",
      "requirement_ids": ["FT-02"],
      "method": "test",
      "description": "Run the unit with a temperature sensor simulator for at least one hour and confirm log entries are created every 2 minutes."
    },
    {
      "name": "verifyTemperatureExcursionAlert",
      "requirement_ids": ["FT-03"],
      "method": "test",
      "description": "Inject temperature samples inside and outside a shipment range and confirm that an alert reaches the dispatcher interface only when the range is left."
    },
    {
      "name": "verifyDispatcherLiveMap",
      "requirement_ids": ["FT-04"],
      "method": "demonstration",
      "description": "With a fleet of simulated trucks reporting, show that the dispatcher map displays every active truck."
    },
    {
      "name": "verifyTransportOrderDelivery",
      "requirement_ids": ["FT-05"],
      "method": "test",
      "description": "Create a transport order for a truck and confirm it appears on the driver tablet and is acknowledged by the backend."
    },
    {
      "name": "verifyTachographDownload",
      "requirement_ids": ["FT-06"],
      "method": "test",
      "description": "Connect the unit to a tachograph simulator with known driving and rest records and confirm the downloaded data matches the source."
    },
    {
      "name": "verifyDeliveryConfirmationForwarding",
      "requirement_ids": ["FT-07"],
      "method": "test",
      "description": "Submit a delivery confirmation from the driver tablet and confirm it arrives at the customer TMS stub with the correct content."
    },
    {
      "name": "verifyOfflineDataStorage",
      "requirement_ids": ["FT-08"],
      "method": "test",
      "description": "Disable network coverage on the unit for 30 days of simulated time at the configured logging rates, then restore it and confirm all buffered data is delivered without loss."
    },
    {
      "name": "verifyWorkingHoursLocationPrivacy",
      "requirement_ids": ["FT-09"],
      "method": "test",
      "description": "Generate position data outside configured working hours and confirm that dispatcher-facing interfaces and API responses do not expose it."
    },
    {
      "name": "verifyThirdPartyRestApi",
      "requirement_ids": ["FT-10"],
      "method": "test",
      "description": "Execute the documented REST endpoints from a sample third-party TMS client and check responses against the published API specification."
    }
  ],
  "assumptions": [
    "Temperature range for each shipment is held by the backend and supplied to CargoAlertService; the unit forwards raw samples rather than evaluating the range locally.",
    "Cargo temperature alerts raised during network outage are delayed until connectivity returns; real-time alerting is not required during outage.",
    "The driver tablet connects to the backend directly over the network and is not routed through the telematics unit.",
    "Delivery confirmations originate on the driver tablet and are sent to the backend, which then forwards them to the customer TMS.",
    "Working hours are defined per driver and are known to the backend; the definition is not given in the requirements.",
    "FT-08 is treated as a maximum retention limit of 30 days, consistent with the source constraint operator <=.",
    "Position reporting and temperature logging intervals are fixed configuration values on the unit.",
    "The connection between the telematics unit and the digital tachograph is wired and its protocol is not specified.",
    "Tachograph download occurs on a schedule defined by the unit; the frequency is not specified in the requirements.",
    "Authentication, authorisation, and transport encryption for the REST API are not specified and are not modelled as separate components.",
    "The fleet backend is modelled as a set of logical services; their deployment topology (single or multiple servers) is not specified.",
    "Dispatcher user roles and access rights beyond the working-hours visibility rule are not specified."
  ]
}
```