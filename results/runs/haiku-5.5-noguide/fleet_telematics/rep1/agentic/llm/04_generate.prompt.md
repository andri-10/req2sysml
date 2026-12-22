# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "FT-01",
  "original_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01).",
  "normalized_text": "The truck shall report its position to the fleet backend every 60 seconds while the ignition is on.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "position reporting interval",
    "operator": "=",
    "value": "60",
    "unit": "seconds",
    "source_quote": "every 60 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-02",
  "original_text": "The system shall log the cargo temperature every 2 minutes (FT-02).",
  "normalized_text": "The system shall log the cargo temperature every 2 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "cargo temperature logging interval",
    "operator": "=",
    "value": "2",
    "unit": "minutes",
    "source_quote": "every 2 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-03",
  "original_text": "The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).",
  "normalized_text": "The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-04",
  "original_text": "Dispatchers shall see all trucks on a live map (FT-04).",
  "normalized_text": "The system shall display all trucks to dispatchers on a live map.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-05",
  "original_text": "Drivers shall receive new transport orders on the in-cab tablet (FT-05).",
  "normalized_text": "The system shall deliver new transport orders to drivers on the in-cab tablet.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-06",
  "original_text": "The system shall download driving and rest times from the digital tachograph (FT-06).",
  "normalized_text": "The system shall download driving and rest times from the digital tachograph.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-07",
  "original_text": "Delivery confirmations shall be forwarded to the customer TMS (FT-07).",
  "normalized_text": "The system shall forward delivery confirmations to the customer TMS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-08",
  "original_text": "The telematics unit shall store up to 30 days of data while out of network coverage (FT-08).",
  "normalized_text": "The telematics unit shall store data for up to 30 days while out of network coverage.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "data storage duration",
    "operator": "<=",
    "value": "30",
    "unit": "days",
    "source_quote": "up to 30 days",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-09",
  "original_text": "Driver location data outside working hours shall not be visible to dispatchers (FT-09).",
  "normalized_text": "The system shall not make driver location data outside working hours visible to dispatchers.",
  "type": "non-functional",
  "subtype": "privacy",
  "constraints": []
 },
 {
  "id": "FT-10",
  "original_text": "The backend shall provide a REST API for integration with third-party TMS products (FT-10).",
  "normalized_text": "The backend shall provide a REST API for integration with third-party TMS products.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "FleetTelematicsSystem",
 "description": "FleetTelematicsSystem collects position, cargo temperature, and tachograph data from trucks, stores and shares it through a fleet backend, and supports dispatch and customer integration. An in-truck TelematicsUnit reports position every 60 seconds while ignition is on, logs cargo temperature every 2 minutes, downloads tachograph records, and buffers data for up to 30 days when out of coverage. The backend stores incoming data, raises dispatcher alerts when cargo temperature leaves the shipment range, filters driver location outside working hours, and feeds the DispatcherConsole live map. Transport orders are delivered to the DriverTablet, delivery confirmations are forwarded to the customer TMS, and a REST API supports third-party TMS integration. Sensors, the tachograph, customer and third-party TMS systems, dispatchers, and drivers are outside the boundary.",
 "boundary": [
  "Inside: TelematicsUnit (truck-mounted telematics unit)",
  "Inside: FleetDataService (backend ingestion and storage of positions and temperatures)",
  "Inside: TemperatureAlertService (cargo temperature range checking and dispatcher alerting)",
  "Inside: LocationVisibilityFilter (working-hours filter on driver location)",
  "Inside: TransportOrderService (transport order management and dispatch to tablets)",
  "Inside: DriverTablet (in-cab tablet application)",
  "Inside: DeliveryConfirmationForwarder (forwarding of delivery confirmations to customer TMS)",
  "Inside: TmsRestApi (REST API for third-party TMS products)",
  "Inside: DispatcherConsole (dispatcher web interface with live map and alerts)",
  "Outside: cargo temperature sensor, digital tachograph, customer TMS, third-party TMS products, dispatchers, drivers, vehicle ignition signal source, mobile network operator"
 ],
 "components": [
  {
   "name": "TelematicsUnit",
   "usage_name": "telematicsUnit",
   "description": "Truck-mounted unit that reports position, logs cargo temperature, downloads tachograph data, and buffers data during loss of network coverage.",
   "ports": [
    {
     "name": "positionOut",
     "port_type": "PositionReportPort",
     "direction": "out",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "temperatureOut",
     "port_type": "TemperatureReportPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "sensorIn",
     "port_type": "CargoSensorPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "tachographIn",
     "port_type": "TachographPort",
     "direction": "in",
     "items": [
      "TachographRecord"
     ]
    }
   ],
   "attributes": [
    {
     "name": "positionReportInterval",
     "type": "DurationValue",
     "value": "60",
     "unit": "s",
     "source_requirement": "FT-01"
    },
    {
     "name": "cargoLogInterval",
     "type": "DurationValue",
     "value": "2",
     "unit": "min",
     "source_requirement": "FT-02"
    },
    {
     "name": "offlineRetentionLimit",
     "type": "DurationValue",
     "value": "30",
     "unit": "d",
     "source_requirement": "FT-08"
    }
   ],
   "external": false
  },
  {
   "name": "FleetDataService",
   "usage_name": "fleetDataService",
   "description": "Backend service that ingests position and temperature data from trucks, stores it, and supplies it to the alerting, filtering, and map functions.",
   "ports": [
    {
     "name": "positionIn",
     "port_type": "PositionReportPort",
     "direction": "in",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "temperatureIn",
     "port_type": "TemperatureReportPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "positionOut",
     "port_type": "MapFeedPort",
     "direction": "out",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "temperatureOut",
     "port_type": "TemperatureReportPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TemperatureAlertService",
   "usage_name": "temperatureAlertService",
   "description": "Compares each cargo temperature reading with the range set for the shipment and raises an alert to the dispatcher when the range is left.",
   "ports": [
    {
     "name": "temperatureIn",
     "port_type": "TemperatureReportPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "rangeIn",
     "port_type": "ShipmentRangePort",
     "direction": "in",
     "items": [
      "ShipmentTemperatureRange"
     ]
    },
    {
     "name": "alertOut",
     "port_type": "AlertPort",
     "direction": "out",
     "items": [
      "TemperatureAlert"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LocationVisibilityFilter",
   "usage_name": "locationVisibilityFilter",
   "description": "Removes driver location data recorded outside working hours before it is made available to dispatchers.",
   "ports": [
    {
     "name": "positionIn",
     "port_type": "MapFeedPort",
     "direction": "in",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "filteredOut",
     "port_type": "MapFeedPort",
     "direction": "out",
     "items": [
      "PositionReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "workingHoursDefinition",
     "type": "String",
     "source_requirement": "FT-09"
    }
   ],
   "external": false
  },
  {
   "name": "TransportOrderService",
   "usage_name": "transportOrderService",
   "description": "Manages transport orders, including the shipment temperature range, and sends new orders to drivers' tablets and to the REST API.",
   "ports": [
    {
     "name": "orderOut",
     "port_type": "TransportOrderPort",
     "direction": "out",
     "items": [
      "TransportOrder"
     ]
    },
    {
     "name": "rangeOut",
     "port_type": "ShipmentRangePort",
     "direction": "out",
     "items": [
      "ShipmentTemperatureRange"
     ]
    },
    {
     "name": "apiIn",
     "port_type": "RestApiPort",
     "direction": "in",
     "items": [
      "TransportOrder",
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DriverTablet",
   "usage_name": "driverTablet",
   "description": "In-cab tablet application that receives transport orders for the driver and captures delivery confirmations.",
   "ports": [
    {
     "name": "orderIn",
     "port_type": "TransportOrderPort",
     "direction": "in",
     "items": [
      "TransportOrder"
     ]
    },
    {
     "name": "confirmationOut",
     "port_type": "DeliveryConfirmationPort",
     "direction": "out",
     "items": [
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DeliveryConfirmationForwarder",
   "usage_name": "deliveryConfirmationForwarder",
   "description": "Receives delivery confirmations from drivers and forwards them to the customer TMS.",
   "ports": [
    {
     "name": "confirmationIn",
     "port_type": "DeliveryConfirmationPort",
     "direction": "in",
     "items": [
      "DeliveryConfirmation"
     ]
    },
    {
     "name": "tmsOut",
     "port_type": "CustomerTmsPort",
     "direction": "out",
     "items": [
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TmsRestApi",
   "usage_name": "tmsRestApi",
   "description": "REST API exposed by the backend so that third-party TMS products can integrate with transport orders and delivery data.",
   "ports": [
    {
     "name": "requestIn",
     "port_type": "RestApiPort",
     "direction": "in",
     "items": [
      "TransportOrder",
      "DeliveryConfirmation"
     ]
    },
    {
     "name": "serviceOut",
     "port_type": "RestApiPort",
     "direction": "out",
     "items": [
      "TransportOrder",
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DispatcherConsole",
   "usage_name": "dispatcherConsole",
   "description": "Dispatcher web interface that displays all trucks on a live map and shows temperature alerts.",
   "ports": [
    {
     "name": "mapIn",
     "port_type": "MapFeedPort",
     "direction": "in",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "alertIn",
     "port_type": "AlertPort",
     "direction": "in",
     "items": [
      "TemperatureAlert"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CargoTemperatureSensor",
   "usage_name": "cargoTemperatureSensor",
   "description": "External sensor that measures cargo temperature inside the trailer.",
   "ports": [
    {
     "name": "readingOut",
     "port_type": "CargoSensorPort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Tachograph",
   "usage_name": "tachograph",
   "description": "External digital tachograph that holds driving and rest time records.",
   "ports": [
    {
     "name": "recordOut",
     "port_type": "TachographPort",
     "direction": "out",
     "items": [
      "TachographRecord"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CustomerTms",
   "usage_name": "customerTms",
   "description": "External transport management system of the customer that receives delivery confirmations.",
   "ports": [
    {
     "name": "confirmationIn",
     "port_type": "CustomerTmsPort",
     "direction": "in",
     "items": [
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ThirdPartyTms",
   "usage_name": "thirdPartyTms",
   "description": "External third-party TMS product that integrates through the REST API.",
   "ports": [
    {
     "name": "requestOut",
     "port_type": "RestApiPort",
     "direction": "out",
     "items": [
      "TransportOrder",
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "PositionReportPort",
  "TemperatureReportPort",
  "CargoSensorPort",
  "TachographPort",
  "MapFeedPort",
  "AlertPort",
  "ShipmentRangePort",
  "TransportOrderPort",
  "DeliveryConfirmationPort",
  "CustomerTmsPort",
  "RestApiPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "cargoSensorLink",
   "source": "cargoTemperatureSensor.readingOut",
   "target": "telematicsUnit.sensorIn",
   "description": "Cargo temperature readings from the trailer sensor to the telematics unit."
  },
  {
   "name": "tachographLink",
   "source": "tachograph.recordOut",
   "target": "telematicsUnit.tachographIn",
   "description": "Driving and rest time records downloaded from the digital tachograph."
  },
  {
   "name": "truckPositionFeed",
   "source": "telematicsUnit.positionOut",
   "target": "fleetDataService.positionIn",
   "description": "Position reports sent every 60 seconds while ignition is on."
  },
  {
   "name": "truckTemperatureFeed",
   "source": "telematicsUnit.temperatureOut",
   "target": "fleetDataService.temperatureIn",
   "description": "Cargo temperature log entries sent to the backend."
  },
  {
   "name": "temperatureToAlert",
   "source": "fleetDataService.temperatureOut",
   "target": "temperatureAlertService.temperatureIn",
   "description": "Temperature readings evaluated against the shipment range."
  },
  {
   "name": "shipmentRangeLink",
   "source": "transportOrderService.rangeOut",
   "target": "temperatureAlertService.rangeIn",
   "description": "Shipment temperature range taken from the transport order."
  },
  {
   "name": "alertToDispatcher",
   "source": "temperatureAlertService.alertOut",
   "target": "dispatcherConsole.alertIn",
   "description": "Temperature excursion alerts shown to the dispatcher."
  },
  {
   "name": "positionToFilter",
   "source": "fleetDataService.positionOut",
   "target": "locationVisibilityFilter.positionIn",
   "description": "Stored positions passed to the working-hours filter before any dispatcher access."
  },
  {
   "name": "filteredMapFeed",
   "source": "locationVisibilityFilter.filteredOut",
   "target": "dispatcherConsole.mapIn",
   "description": "Filtered positions for the dispatcher live map."
  },
  {
   "name": "orderToTablet",
   "source": "transportOrderService.orderOut",
   "target": "driverTablet.orderIn",
   "description": "New transport orders delivered to the in-cab tablet."
  },
  {
   "name": "confirmationFromTablet",
   "source": "driverTablet.confirmationOut",
   "target": "deliveryConfirmationForwarder.confirmationIn",
   "description": "Delivery confirmations captured on the tablet forwarded for customer delivery."
  },
  {
   "name": "confirmationToCustomerTms",
   "source": "deliveryConfirmationForwarder.tmsOut",
   "target": "customerTms.confirmationIn",
   "description": "Delivery confirmations forwarded to the customer TMS."
  },
  {
   "name": "thirdPartyRequests",
   "source": "thirdPartyTms.requestOut",
   "target": "tmsRestApi.requestIn",
   "description": "Requests from third-party TMS products to the REST API."
  },
  {
   "name": "restApiToOrders",
   "source": "tmsRestApi.serviceOut",
   "target": "transportOrderService.apiIn",
   "description": "REST API requests passed to the transport order and delivery data services."
  }
 ],
 "allocations": [
  {
   "requirement_id": "FT-01",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The telematics unit holds the ignition-gated 60-second position reporting cycle."
  },
  {
   "requirement_id": "FT-02",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The telematics unit reads the cargo sensor and logs temperature every 2 minutes."
  },
  {
   "requirement_id": "FT-03",
   "components": [
    "temperatureAlertService"
   ],
   "rationale": "The alert service compares readings to the shipment range and raises dispatcher alerts on excursion."
  },
  {
   "requirement_id": "FT-04",
   "components": [
    "dispatcherConsole",
    "fleetDataService"
   ],
   "rationale": "The console renders the live map while the backend data service supplies current positions for all trucks."
  },
  {
   "requirement_id": "FT-05",
   "components": [
    "transportOrderService",
    "driverTablet"
   ],
   "rationale": "The order service issues new orders and the tablet is the driver-facing endpoint that receives them."
  },
  {
   "requirement_id": "FT-06",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The telematics unit has the tachograph interface and performs the download."
  },
  {
   "requirement_id": "FT-07",
   "components": [
    "deliveryConfirmationForwarder"
   ],
   "rationale": "The forwarder is the dedicated component that sends delivery confirmations to the customer TMS."
  },
  {
   "requirement_id": "FT-08",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The telematics unit stores data locally during outages up to the 30-day limit."
  },
  {
   "requirement_id": "FT-09",
   "components": [
    "locationVisibilityFilter"
   ],
   "rationale": "The filter is the single point that removes driver location outside working hours before dispatcher access."
  },
  {
   "requirement_id": "FT-10",
   "components": [
    "tmsRestApi"
   ],
   "rationale": "The REST API component exposes backend interfaces to third-party TMS products."
  }
 ],
 "verifications": [
  {
   "name": "verifyPositionReportingInterval",
   "requirement_ids": [
    "FT-01"
   ],
   "method": "test",
   "description": "With ignition on, log position messages from the telematics unit over several hours and confirm a 60-second period, and that no reports are sent with ignition off."
  },
  {
   "name": "verifyCargoTemperatureLogging",
   "requirement_ids": [
    "FT-02"
   ],
   "method": "test",
   "description": "Connect a simulated cargo sensor and confirm temperature log entries are created at 2-minute intervals."
  },
  {
   "name": "verifyTemperatureExcursionAlert",
   "requirement_ids": [
    "FT-03"
   ],
   "method": "test",
   "description": "Inject readings inside and outside the shipment range and confirm an alert reaches the dispatcher console only for out-of-range values."
  },
  {
   "name": "demonstrateLiveFleetMap",
   "requirement_ids": [
    "FT-04"
   ],
   "method": "demonstration",
   "description": "Operate a fleet of simulated trucks and show that all trucks appear on the dispatcher live map with current positions."
  },
  {
   "name": "verifyOrderDeliveryToTablet",
   "requirement_ids": [
    "FT-05"
   ],
   "method": "test",
   "description": "Create a transport order and confirm it appears on the target driver tablet."
  },
  {
   "name": "verifyTachographDownload",
   "requirement_ids": [
    "FT-06"
   ],
   "method": "test",
   "description": "Connect a tachograph test card or simulator and confirm driving and rest time records are downloaded and available in the backend."
  },
  {
   "name": "verifyDeliveryConfirmationForwarding",
   "requirement_ids": [
    "FT-07"
   ],
   "method": "test",
   "description": "Submit a delivery confirmation and confirm it is received by the customer TMS test endpoint."
  },
  {
   "name": "analyzeOfflineRetention",
   "requirement_ids": [
    "FT-08"
   ],
   "method": "analysis",
   "description": "Verify the buffer capacity and purge policy support at least the 30-day retention for the worst-case reporting rate, and test an outage-and-recovery scenario."
  },
  {
   "name": "inspectWorkingHoursFilter",
   "requirement_ids": [
    "FT-09"
   ],
   "method": "inspection",
   "description": "Review the filter logic and run tests with positions inside and outside working hours, confirming that out-of-hours positions never reach the dispatcher console."
  },
  {
   "name": "verifyRestApiIntegration",
   "requirement_ids": [
    "FT-10"
   ],
   "method": "test",
   "description": "Run a reference third-party TMS client against the REST API and confirm it can exchange transport orders and delivery data."
  }
 ],
 "assumptions": [
  "The cargo temperature sensor is a separate external device that the telematics unit reads over a local bus or wired link.",
  "The vehicle ignition state is available to the telematics unit from the vehicle bus.",
  "The telematics unit communicates with the backend over a mobile network, and data is buffered locally when coverage is lost and sent on reconnection.",
  "The 30-day storage requirement is treated as a maximum, so the buffer may purge older data after that time.",
  "FleetDataService is an inferred backend ingestion and storage component needed to support FT-03 and FT-04; the requirements do not specify its existence.",
  "The shipment temperature range is supplied with each transport order by TransportOrderService.",
  "Working hours are defined per driver or per carrier in the backend; the definition is not given in the requirements.",
  "Driver positions outside working hours are hidden from dispatchers but may still be stored by the backend.",
  "Delivery confirmations originate on the DriverTablet; the requirements do not state the origin.",
  "Dispatcher alerts are delivered through DispatcherConsole only; other notification channels are not specified.",
  "Live map refresh rate and latency are not specified and are left to the implementation.",
  "The REST API scope is assumed to cover transport orders and delivery confirmations; authentication and authorisation are not specified.",
  "Tachograph download is performed by the telematics unit and pushed to the backend, not by a separate component."
 ]
}

Model requirements:
- One `requirement <'ID'> name { doc /* original text */ ... }` usage per requirement listed above, using
  exactly these IDs (no additions, no omissions).
- Part definitions, part usages, ports, items, connections/interfaces and attributes from the architecture.
- One `satisfy <requirement> by <system>.<part>;` statement for every allocation in the architecture.
- Verification cases (`verification ... { subject ...; objective { verify <requirement>; } }`) covering
  every requirement according to the architecture's verification entries.
- Measurable constraints from the requirements as attributes / `require constraint` where the subject
  attribute exists. Do not invent values that are not in the requirements.

Return ONLY the SysML v2 model in a single ```sysml code block.

