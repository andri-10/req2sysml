# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "FT-01",
  "original_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01).",
  "normalized_text": "The truck telematics unit shall report its position to the fleet backend every 60 seconds while the ignition is on.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "position reporting interval",
    "operator": "=",
    "value": "60",
    "unit": "seconds",
    "source_quote": "every 60 seconds while the ignition is on",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-02",
  "original_text": "The system shall log the cargo temperature every 2 minutes (FT-02).",
  "normalized_text": "The telematics system shall log the cargo temperature every 2 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "cargo temperature logging interval",
    "operator": "=",
    "value": "2",
    "unit": "minutes",
    "source_quote": "log the cargo temperature every 2 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "FT-03",
  "original_text": "The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).",
  "normalized_text": "The telematics system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-04",
  "original_text": "Dispatchers shall see all trucks on a live map (FT-04).",
  "normalized_text": "The dispatcher interface shall display all trucks on a live map.",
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
  "normalized_text": "The telematics system shall download driving and rest times from the digital tachograph.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "FT-07",
  "original_text": "Delivery confirmations shall be forwarded to the customer TMS (FT-07).",
  "normalized_text": "The telematics system shall forward delivery confirmations to the customer TMS.",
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
    "operator": "<=",
    "value": "30",
    "unit": "days",
    "source_quote": "store up to 30 days of data while out of network coverage",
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
  "normalized_text": "The fleet backend shall provide a REST API for integration with third-party TMS products.",
  "type": "non-functional",
  "subtype": "interoperability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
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
     "port_type": "TemperaturePort",
     "direction": "out",
     "items": [
      "TemperatureSample"
     ]
    },
    {
     "name": "tachographIn",
     "port_type": "TachographPort",
     "direction": "in",
     "items": [
      "DrivingRestRecord"
     ]
    }
   ],
   "attributes": [
    {
     "name": "positionReportingInterval",
     "type": "DurationValue",
     "value": "60",
     "unit": "seconds",
     "source_requirement": "FT-01"
    },
    {
     "name": "cargoLoggingInterval",
     "type": "DurationValue",
     "value": "2",
     "unit": "minutes",
     "source_requirement": "FT-02"
    },
    {
     "name": "offlineStorageLimit",
     "type": "DurationValue",
     "value": "30",
     "unit": "days",
     "source_requirement": "FT-08"
    }
   ],
   "external": false
  },
  {
   "name": "FleetTrackingService",
   "usage_name": "fleetTrackingService",
   "description": "Backend service that ingests truck position reports, maintains current truck positions, and serves position data to the dispatcher interface. Applies the working-hours visibility rule to driver location data.",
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
     "name": "truckPositionOut",
     "port_type": "TruckPositionPort",
     "direction": "out",
     "items": [
      "TruckPosition"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CargoAlertService",
   "usage_name": "cargoAlertService",
   "description": "Backend service that compares received cargo temperature samples with the temperature range set for each shipment and raises an alert to the dispatcher when the range is exceeded.",
   "ports": [
    {
     "name": "temperatureIn",
     "port_type": "TemperaturePort",
     "direction": "in",
     "items": [
      "TemperatureSample"
     ]
    },
    {
     "name": "alertOut",
     "port_type": "AlertPort",
     "direction": "out",
     "items": [
      "DispatcherAlert"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "OrderDispatchService",
   "usage_name": "orderDispatchService",
   "description": "Backend service that delivers new transport orders to the driver tablet of the assigned truck.",
   "ports": [
    {
     "name": "orderOut",
     "port_type": "OrderPort",
     "direction": "out",
     "items": [
      "TransportOrder"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TmsIntegrationAdapter",
   "usage_name": "tmsIntegrationAdapter",
   "description": "Backend adapter that receives delivery confirmations from the driver tablet and forwards them to the customer TMS.",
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
   "name": "FleetApiGateway",
   "usage_name": "fleetApiGateway",
   "description": "Backend REST API gateway that exposes fleet data and services to third-party TMS products.",
   "ports": [
    {
     "name": "apiIn",
     "port_type": "ApiPort",
     "direction": "in",
     "items": [
      "ApiRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DispatcherInterface",
   "usage_name": "dispatcherInterface",
   "description": "User interface for dispatchers. Displays all trucks on a live map and shows cargo temperature alerts.",
   "ports": [
    {
     "name": "alertIn",
     "port_type": "AlertPort",
     "direction": "in",
     "items": [
      "DispatcherAlert"
     ]
    },
    {
     "name": "mapIn",
     "port_type": "TruckPositionPort",
     "direction": "in",
     "items": [
      "TruckPosition"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DriverTablet",
   "usage_name": "driverTablet",
   "description": "In-cab tablet used by the driver. Receives transport orders and submits delivery confirmations. Outside the system boundary.",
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
     "port_type": "DeliveryConfirmationPort",
     "direction": "out",
     "items": [
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "DigitalTachograph",
   "usage_name": "digitalTachograph",
   "description": "Vehicle-mounted digital tachograph that holds driving and rest time records. Outside the system boundary.",
   "ports": [
    {
     "name": "tachoOut",
     "port_type": "TachographPort",
     "direction": "out",
     "items": [
      "DrivingRestRecord"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CustomerTms",
   "usage_name": "customerTms",
   "description": "Customer transport management system that receives delivery confirmations. Outside the system boundary.",
   "ports": [
    {
     "name": "confirmationIn",
     "port_type": "DeliveryConfirmationPort",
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
   "description": "Third-party TMS products that integrate with the fleet backend through its REST API. Outside the system boundary.",
   "ports": [
    {
     "name": "apiOut",
     "port_type": "ApiPort",
     "direction": "out",
     "items": [
      "ApiRequest"
     ]
    }
   ],
   "attributes": [],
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
   "description": "Periodic truck position reports sent over the network while ignition is on."
  },
  {
   "name": "temperatureLink",
   "source": "telematicsUnit.temperatureOut",
   "target": "cargoAlertService.temperatureIn",
   "description": "Cargo temperature samples sent to the backend for range evaluation."
  },
  {
   "name": "tachographLink",
   "source": "digitalTachograph.tachoOut",
   "target": "telematicsUnit.tachographIn",
   "description": "Driving and rest time records downloaded from the digital tachograph."
  },
  {
   "name": "orderLink",
   "source": "orderDispatchService.orderOut",
   "target": "driverTablet.orderIn",
   "description": "New transport orders pushed to the driver tablet."
  },
  {
   "name": "confirmationUplink",
   "source": "driverTablet.confirmationOut",
   "target": "tmsIntegrationAdapter.confirmationIn",
   "description": "Delivery confirmations submitted from the driver tablet to the backend."
  },
  {
   "name": "customerConfirmationLink",
   "source": "tmsIntegrationAdapter.tmsOut",
   "target": "customerTms.confirmationIn",
   "description": "Delivery confirmations forwarded to the customer TMS."
  },
  {
   "name": "alertLink",
   "source": "cargoAlertService.alertOut",
   "target": "dispatcherInterface.alertIn",
   "description": "Temperature excursion alerts shown to the dispatcher."
  },
  {
   "name": "mapLink",
   "source": "fleetTrackingService.truckPositionOut",
   "target": "dispatcherInterface.mapIn",
   "description": "Truck positions for the live map, filtered by working-hours rules."
  },
  {
   "name": "thirdPartyApiLink",
   "source": "thirdPartyTms.apiOut",
   "target": "fleetApiGateway.apiIn",
   "description": "REST requests from third-party TMS products to the fleet backend."
  }
 ],
 "allocations": [
  {
   "requirement_id": "FT-01",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "Position is acquired and reported by the in-vehicle unit at the 60 s interval while ignition is on."
  },
  {
   "requirement_id": "FT-02",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "Cargo temperature is sampled and logged by the in-vehicle unit every 2 minutes."
  },
  {
   "requirement_id": "FT-03",
   "components": [
    "cargoAlertService"
   ],
   "rationale": "The backend holds the shipment temperature range and performs the comparison and dispatcher alerting."
  },
  {
   "requirement_id": "FT-04",
   "components": [
    "dispatcherInterface"
   ],
   "rationale": "The live map is a presentation function of the dispatcher interface."
  },
  {
   "requirement_id": "FT-05",
   "components": [
    "orderDispatchService"
   ],
   "rationale": "Delivery of transport orders to the driver tablet is a backend dispatch function."
  },
  {
   "requirement_id": "FT-06",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The unit is the vehicle-side data acquirer that reads driving and rest times from the digital tachograph."
  },
  {
   "requirement_id": "FT-07",
   "components": [
    "tmsIntegrationAdapter"
   ],
   "rationale": "Forwarding of delivery confirmations to customer TMS systems is performed by the integration adapter."
  },
  {
   "requirement_id": "FT-08",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "Offline buffering of data on the unit is needed because the unit is the component that loses network coverage."
  },
  {
   "requirement_id": "FT-09",
   "components": [
    "fleetTrackingService"
   ],
   "rationale": "The visibility restriction must be enforced where location data is served, before it reaches the dispatcher interface."
  },
  {
   "requirement_id": "FT-10",
   "components": [
    "fleetApiGateway"
   ],
   "rationale": "The REST API for third-party TMS integration is provided by the API gateway."
  }
 ],
 "verifications": [
  {
   "name": "verifyPositionReportingInterval",
   "requirement_ids": [
    "FT-01"
   ],
   "method": "test",
   "description": "Run the unit with ignition on for at least 30 minutes against a backend stub and check that position reports arrive at 60 s intervals within tolerance. Confirm no reports are sent with ignition off."
  },
  {
   "name": "verifyTemperatureLoggingInterval",
   "requirement_ids": [
    "FT-02"
   ],
   "method": "test",
   "description": "Run the unit with a temperature sensor simulator for at least one hour and confirm log entries are created every 2 minutes."
  },
  {
   "name": "verifyTemperatureExcursionAlert",
   "requirement_ids": [
    "FT-03"
   ],
   "method": "test",
   "description": "Inject temperature samples inside and outside a shipment range and confirm that an alert reaches the dispatcher interface only when the range is left."
  },
  {
   "name": "verifyDispatcherLiveMap",
   "requirement_ids": [
    "FT-04"
   ],
   "method": "demonstration",
   "description": "With a fleet of simulated trucks reporting, show that the dispatcher map displays every active truck."
  },
  {
   "name": "verifyTransportOrderDelivery",
   "requirement_ids": [
    "FT-05"
   ],
   "method": "test",
   "description": "Create a transport order for a truck and confirm it appears on the driver tablet and is acknowledged by the backend."
  },
  {
   "name": "verifyTachographDownload",
   "requirement_ids": [
    "FT-06"
   ],
   "method": "test",
   "description": "Connect the unit to a tachograph simulator with known driving and rest records and confirm the downloaded data matches the source."
  },
  {
   "name": "verifyDeliveryConfirmationForwarding",
   "requirement_ids": [
    "FT-07"
   ],
   "method": "test",
   "description": "Submit a delivery confirmation from the driver tablet and confirm it arrives at the customer TMS stub with the correct content."
  },
  {
   "name": "verifyOfflineDataStorage",
   "requirement_ids": [
    "FT-08"
   ],
   "method": "test",
   "description": "Disable network coverage on the unit for 30 days of simulated time at the configured logging rates, then restore it and confirm all buffered data is delivered without loss."
  },
  {
   "name": "verifyWorkingHoursLocationPrivacy",
   "requirement_ids": [
    "FT-09"
   ],
   "method": "test",
   "description": "Generate position data outside configured working hours and confirm that dispatcher-facing interfaces and API responses do not expose it."
  },
  {
   "name": "verifyThirdPartyRestApi",
   "requirement_ids": [
    "FT-10"
   ],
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

