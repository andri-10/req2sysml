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
  "normalized_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "position report interval",
    "operator": "=",
    "value": "60",
    "unit": "s",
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
  "normalized_text": "The telematics unit shall store up to 30 days of data while out of network coverage.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "offline data storage duration",
    "operator": ">=",
    "value": "30",
    "unit": "days",
    "source_quote": "up to 30 days of data",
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
  "type": "non-functional",
  "subtype": "interoperability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "FleetTelematicsSystem",
 "description": "A fleet telematics system made of a truck-mounted telematics unit, an in-cab tablet and a fleet backend. The backend is split into telemetry ingestion, temperature alerting, a location visibility filter, order management and a TMS integration API, and is accompanied by a dispatcher console. The telematics unit samples position and cargo temperature, downloads tachograph data and buffers everything while offline. The backend delivers transport orders to the tablet, alerts dispatchers on temperature excursions, and shows trucks on a live map with driver privacy applied. Delivery confirmations are forwarded to customer TMS products through a REST API.",
 "boundary": [
  "Inside: TelematicsUnit, InCabTablet, TelemetryService, AlertService, VisibilityFilter, OrderService, DispatcherConsole, TmsIntegrationApi.",
  "Outside: CargoTemperatureSensor (truck or reefer hardware), DigitalTachograph (vehicle unit) and CustomerTms (third-party systems).",
  "Dispatchers and drivers are human users reached through DispatcherConsole and InCabTablet. They are not modelled as components."
 ],
 "components": [
  {
   "name": "TelematicsUnit",
   "usage_name": "telematicsUnit",
   "description": "Truck-mounted unit. Reports position every 60 s while the ignition is on and logs cargo temperature every 2 minutes. It downloads driving and rest times from the tachograph and buffers all data locally while out of network coverage.",
   "ports": [
    {
     "name": "sensorIn",
     "port_type": "TemperatureSensorPort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "tachoIn",
     "port_type": "TachographPort",
     "direction": "in",
     "items": [
      "TachographData"
     ]
    },
    {
     "name": "telemetryOut",
     "port_type": "TelemetryPort",
     "direction": "out",
     "items": [
      "PositionReport",
      "TemperatureLog",
      "TachographData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "positionReportInterval",
     "type": "Integer",
     "value": "60",
     "unit": "s",
     "source_requirement": "FT-01"
    },
    {
     "name": "temperatureLogInterval",
     "type": "Integer",
     "value": "2",
     "unit": "minutes",
     "source_requirement": "FT-02"
    },
    {
     "name": "offlineStorageDuration",
     "type": "Integer",
     "value": "30",
     "unit": "days",
     "source_requirement": "FT-08"
    }
   ],
   "external": false
  },
  {
   "name": "InCabTablet",
   "usage_name": "inCabTablet",
   "description": "Driver tablet. Shows new transport orders and lets the driver confirm deliveries.",
   "ports": [
    {
     "name": "orderIn",
     "port_type": "OrderPort",
     "direction": "in",
     "items": [
      "TransportOrder"
     ]
    },
    {
     "name": "confirmationOut",
     "port_type": "ConfirmationPort",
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
   "name": "TelemetryService",
   "usage_name": "telemetryService",
   "description": "Backend ingestion and storage of position reports, temperature logs and tachograph data. It tags each position report with a working-hours status.",
   "ports": [
    {
     "name": "telemetryIn",
     "port_type": "TelemetryPort",
     "direction": "in",
     "items": [
      "PositionReport",
      "TemperatureLog",
      "TachographData"
     ]
    },
    {
     "name": "positionOut",
     "port_type": "PositionPort",
     "direction": "out",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "temperatureOut",
     "port_type": "TemperatureLogPort",
     "direction": "out",
     "items": [
      "TemperatureLog"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AlertService",
   "usage_name": "alertService",
   "description": "Compares logged cargo temperature with the temperature range of the shipment and raises an alert for the dispatcher when the temperature leaves that range.",
   "ports": [
    {
     "name": "temperatureIn",
     "port_type": "TemperatureLogPort",
     "direction": "in",
     "items": [
      "TemperatureLog"
     ]
    },
    {
     "name": "rangeIn",
     "port_type": "RangePort",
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
   "name": "VisibilityFilter",
   "usage_name": "visibilityFilter",
   "description": "Privacy gate. It passes driver location data to dispatcher-facing functions only for positions reported within working hours.",
   "ports": [
    {
     "name": "positionIn",
     "port_type": "PositionPort",
     "direction": "in",
     "items": [
      "PositionReport"
     ]
    },
    {
     "name": "visiblePositionOut",
     "port_type": "PositionPort",
     "direction": "out",
     "items": [
      "PositionReport"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "OrderService",
   "usage_name": "orderService",
   "description": "Manages transport orders and delivers them to the in-cab tablet. It supplies the shipment temperature range to alerting, receives delivery confirmations and forwards them to the TMS integration API.",
   "ports": [
    {
     "name": "orderOut",
     "port_type": "OrderPort",
     "direction": "out",
     "items": [
      "TransportOrder"
     ]
    },
    {
     "name": "rangeOut",
     "port_type": "RangePort",
     "direction": "out",
     "items": [
      "ShipmentTemperatureRange"
     ]
    },
    {
     "name": "confirmationIn",
     "port_type": "ConfirmationPort",
     "direction": "in",
     "items": [
      "DeliveryConfirmation"
     ]
    },
    {
     "name": "confirmationOut",
     "port_type": "ConfirmationPort",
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
   "name": "DispatcherConsole",
   "usage_name": "dispatcherConsole",
   "description": "Dispatcher user interface. It shows all trucks on a live map and presents temperature alerts.",
   "ports": [
    {
     "name": "positionIn",
     "port_type": "PositionPort",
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
   "name": "TmsIntegrationApi",
   "usage_name": "tmsIntegrationApi",
   "description": "REST API of the backend for third-party TMS products. It forwards delivery confirmations to the customer TMS.",
   "ports": [
    {
     "name": "confirmationIn",
     "port_type": "ConfirmationPort",
     "direction": "in",
     "items": [
      "DeliveryConfirmation"
     ]
    },
    {
     "name": "tmsOut",
     "port_type": "RestApiPort",
     "direction": "inout",
     "items": [
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CargoTemperatureSensor",
   "usage_name": "cargoTemperatureSensor",
   "description": "External sensor measuring cargo temperature.",
   "ports": [
    {
     "name": "tempOut",
     "port_type": "TemperatureSensorPort",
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
   "name": "DigitalTachograph",
   "usage_name": "digitalTachograph",
   "description": "External vehicle tachograph holding driving and rest times.",
   "ports": [
    {
     "name": "dataOut",
     "port_type": "TachographPort",
     "direction": "out",
     "items": [
      "TachographData"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CustomerTms",
   "usage_name": "customerTms",
   "description": "External customer transport management system receiving delivery confirmations.",
   "ports": [
    {
     "name": "apiPort",
     "port_type": "RestApiPort",
     "direction": "inout",
     "items": [
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "TemperatureSensorPort",
  "TachographPort",
  "TelemetryPort",
  "PositionPort",
  "TemperatureLogPort",
  "RangePort",
  "AlertPort",
  "OrderPort",
  "ConfirmationPort",
  "RestApiPort"
 ],
 "interfaces": [
  "TemperatureSensorInterface",
  "TachographInterface",
  "TelemetryInterface",
  "PositionInterface",
  "TemperatureLogInterface",
  "RangeInterface",
  "AlertInterface",
  "OrderInterface",
  "ConfirmationInterface",
  "RestApiInterface"
 ],
 "connections": [
  {
   "name": "sensorToTelematics",
   "source": "cargoTemperatureSensor.tempOut",
   "target": "telematicsUnit.sensorIn",
   "interface": "TemperatureSensorInterface",
   "description": "Cargo temperature readings to the telematics unit."
  },
  {
   "name": "tachographToTelematics",
   "source": "digitalTachograph.dataOut",
   "target": "telematicsUnit.tachoIn",
   "interface": "TachographInterface",
   "description": "Driving and rest time download."
  },
  {
   "name": "telematicsToTelemetry",
   "source": "telematicsUnit.telemetryOut",
   "target": "telemetryService.telemetryIn",
   "interface": "TelemetryInterface",
   "description": "Position reports, temperature logs and tachograph data, including data buffered while offline."
  },
  {
   "name": "telemetryToFilter",
   "source": "telemetryService.positionOut",
   "target": "visibilityFilter.positionIn",
   "interface": "PositionInterface",
   "description": "Position reports to the privacy filter."
  },
  {
   "name": "filterToConsole",
   "source": "visibilityFilter.visiblePositionOut",
   "target": "dispatcherConsole.positionIn",
   "interface": "PositionInterface",
   "description": "Only permitted positions reach the live map."
  },
  {
   "name": "telemetryToAlert",
   "source": "telemetryService.temperatureOut",
   "target": "alertService.temperatureIn",
   "interface": "TemperatureLogInterface",
   "description": "Temperature logs for range checking."
  },
  {
   "name": "orderToAlert",
   "source": "orderService.rangeOut",
   "target": "alertService.rangeIn",
   "interface": "RangeInterface",
   "description": "Temperature range of the shipment."
  },
  {
   "name": "alertToConsole",
   "source": "alertService.alertOut",
   "target": "dispatcherConsole.alertIn",
   "interface": "AlertInterface",
   "description": "Temperature alerts to the dispatcher."
  },
  {
   "name": "orderToTablet",
   "source": "orderService.orderOut",
   "target": "inCabTablet.orderIn",
   "interface": "OrderInterface",
   "description": "New transport orders to the driver."
  },
  {
   "name": "tabletToOrder",
   "source": "inCabTablet.confirmationOut",
   "target": "orderService.confirmationIn",
   "interface": "ConfirmationInterface",
   "description": "Delivery confirmation from the driver."
  },
  {
   "name": "orderToTmsApi",
   "source": "orderService.confirmationOut",
   "target": "tmsIntegrationApi.confirmationIn",
   "interface": "ConfirmationInterface",
   "description": "Delivery confirmations to the integration API."
  },
  {
   "name": "apiToCustomerTms",
   "source": "tmsIntegrationApi.tmsOut",
   "target": "customerTms.apiPort",
   "interface": "RestApiInterface",
   "description": "REST exchange with the customer TMS."
  }
 ],
 "allocations": [
  {
   "requirement_id": "FT-01",
   "components": [
    "telematicsUnit",
    "telemetryService"
   ],
   "rationale": "The telematics unit generates the 60 s position reports. The telemetry service receives them."
  },
  {
   "requirement_id": "FT-02",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The telematics unit samples and logs cargo temperature every 2 minutes."
  },
  {
   "requirement_id": "FT-03",
   "components": [
    "alertService"
   ],
   "rationale": "The alert service compares temperature with the shipment range and raises alerts."
  },
  {
   "requirement_id": "FT-04",
   "components": [
    "dispatcherConsole"
   ],
   "rationale": "The console renders the live map of all trucks."
  },
  {
   "requirement_id": "FT-05",
   "components": [
    "orderService",
    "inCabTablet"
   ],
   "rationale": "The order service sends new orders and the tablet presents them to the driver."
  },
  {
   "requirement_id": "FT-06",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The telematics unit interfaces with the tachograph and downloads its data."
  },
  {
   "requirement_id": "FT-07",
   "components": [
    "orderService",
    "tmsIntegrationApi"
   ],
   "rationale": "The order service holds confirmations and the integration API forwards them to the customer TMS."
  },
  {
   "requirement_id": "FT-08",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "Offline buffering of 30 days of data is done in the telematics unit."
  },
  {
   "requirement_id": "FT-09",
   "components": [
    "visibilityFilter"
   ],
   "rationale": "The filter withholds out-of-hours location data from dispatcher-facing functions."
  },
  {
   "requirement_id": "FT-10",
   "components": [
    "tmsIntegrationApi"
   ],
   "rationale": "The integration API exposes the REST interface for third-party TMS products."
  }
 ],
 "verifications": [
  {
   "name": "verifyPositionInterval",
   "requirement_ids": [
    "FT-01"
   ],
   "method": "test",
   "description": "With ignition on, record position report timestamps at the backend over a long period and check a 60 s interval. Check that no reports are sent with ignition off."
  },
  {
   "name": "verifyTemperatureLoggingInterval",
   "requirement_ids": [
    "FT-02"
   ],
   "method": "test",
   "description": "Feed a simulated temperature signal and check that log entries are created every 2 minutes."
  },
  {
   "name": "verifyTemperatureAlert",
   "requirement_ids": [
    "FT-03"
   ],
   "method": "test",
   "description": "Inject temperature values above and below the shipment range and check that the dispatcher console receives alerts only when the range is left."
  },
  {
   "name": "verifyLiveMap",
   "requirement_ids": [
    "FT-04"
   ],
   "method": "demonstration",
   "description": "Demonstrate with several simulated trucks that all of them appear and update on the live map."
  },
  {
   "name": "verifyOrderDelivery",
   "requirement_ids": [
    "FT-05"
   ],
   "method": "demonstration",
   "description": "Create a transport order and show that it appears on the in-cab tablet."
  },
  {
   "name": "verifyTachographDownload",
   "requirement_ids": [
    "FT-06"
   ],
   "method": "test",
   "description": "Connect a tachograph simulator and compare the data arriving at the backend with the source data."
  },
  {
   "name": "verifyDeliveryForwarding",
   "requirement_ids": [
    "FT-07"
   ],
   "method": "test",
   "description": "Confirm a delivery on the tablet and check that a mock customer TMS receives the confirmation."
  },
  {
   "name": "verifyOfflineStorage",
   "requirement_ids": [
    "FT-08"
   ],
   "method": "test",
   "description": "Operate the telematics unit without network coverage for 30 days of simulated data, then restore coverage and check that all records are uploaded without loss."
  },
  {
   "name": "verifyLocationPrivacy",
   "requirement_ids": [
    "FT-09"
   ],
   "method": "test",
   "description": "Send positions inside and outside working hours and check that the dispatcher console and its data access never show the out-of-hours positions."
  },
  {
   "name": "verifyRestApi",
   "requirement_ids": [
    "FT-10"
   ],
   "method": "inspection",
   "description": "Inspect the published REST API specification and run an integration test with a sample third-party TMS client."
  }
 ],
 "assumptions": [
  "Working hours are derived from tachograph driving and rest data or a configured shift schedule. TelemetryService tags each position report with a working-hours status.",
  "The temperature range is part of the transport order and is available to AlertService through OrderService.",
  "The driver confirms deliveries on the in-cab tablet. OrderService is the source of confirmations forwarded to the customer TMS.",
  "The tablet communicates with the backend directly over cellular and not through the telematics unit.",
  "The cargo temperature sensor and the digital tachograph are existing external hardware. The telematics unit only reads from them.",
  "The 2-minute temperature logging runs in the telematics unit and also continues while offline. Ignition state is not a condition for it.",
  "Transport orders are created by an existing dispatch function inside OrderService. Order creation is not specified.",
  "Dispatchers and drivers are not modelled as components. They are reached through DispatcherConsole and InCabTablet.",
  "The TMS integration API forwards confirmations to customer TMS endpoints through the same REST interface style.",
  "FT-09 is satisfied at the backend. Out-of-hours positions may be stored but are not shown to dispatchers."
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

