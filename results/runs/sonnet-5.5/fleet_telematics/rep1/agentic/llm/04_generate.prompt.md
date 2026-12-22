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
  "normalized_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "position report interval",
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
  "normalized_text": "The telematics unit shall store up to 30 days of data while out of network coverage.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "offline data storage duration",
    "operator": "<=",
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
   "ports": [
    {
     "name": "backendLink",
     "port_type": "TruckBackendPort",
     "direction": "inout",
     "items": [
      "PositionReport",
      "TemperatureLogRecord",
      "TachographRecord"
     ]
    },
    {
     "name": "tachographPort",
     "port_type": "TachographDataPort",
     "direction": "in",
     "items": [
      "TachographRecord"
     ]
    },
    {
     "name": "temperaturePort",
     "port_type": "TemperatureSensorPort",
     "direction": "in",
     "items": [
      "TemperatureSample"
     ]
    },
    {
     "name": "positionPort",
     "port_type": "PositionInputPort",
     "direction": "in",
     "items": [
      "PositionFix"
     ]
    },
    {
     "name": "ignitionPort",
     "port_type": "IgnitionSignalPort",
     "direction": "in",
     "items": [
      "IgnitionState"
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
     "name": "temperatureLogInterval",
     "type": "DurationValue",
     "value": "2",
     "unit": "min",
     "source_requirement": "FT-02"
    },
    {
     "name": "offlineStorageDuration",
     "type": "DurationValue",
     "value": "30",
     "unit": "day",
     "source_requirement": "FT-08"
    }
   ],
   "multiplicity": "1 per truck",
   "external": false
  },
  {
   "name": "InCabTablet",
   "usage_name": "inCabTablet",
   "description": "Driver-facing tablet that receives and displays new transport orders and returns delivery confirmations.",
   "ports": [
    {
     "name": "backendLink",
     "port_type": "TabletBackendPort",
     "direction": "inout",
     "items": [
      "TransportOrder",
      "DeliveryConfirmation"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1 per truck",
   "external": false
  },
  {
   "name": "FleetBackend",
   "usage_name": "fleetBackend",
   "description": "Backend that ingests truck data and hosts the services for tracking, alerting, order dispatch, privacy filtering and integration.",
   "ports": [
    {
     "name": "truckLink",
     "port_type": "TruckBackendPort",
     "direction": "inout",
     "items": [
      "PositionReport",
      "TemperatureLogRecord",
      "TachographRecord"
     ]
    },
    {
     "name": "tabletLink",
     "port_type": "TabletBackendPort",
     "direction": "inout",
     "items": [
      "TransportOrder",
      "DeliveryConfirmation"
     ]
    },
    {
     "name": "dispatcherLink",
     "port_type": "DispatcherPort",
     "direction": "inout",
     "items": [
      "VisiblePosition",
      "TemperatureAlert"
     ]
    },
    {
     "name": "tmsApi",
     "port_type": "TmsRestPort",
     "direction": "inout",
     "items": [
      "DeliveryConfirmation",
      "TransportOrder"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TelemetryIngestService",
   "usage_name": "telemetryIngestService",
   "description": "Receives and stores position, temperature and tachograph records from telematics units, including back-filled buffered data.",
   "parent": "FleetBackend",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "TemperatureAlertService",
   "usage_name": "temperatureAlertService",
   "description": "Compares logged cargo temperature with the range configured for the shipment and raises an alert to the dispatcher on violation.",
   "parent": "FleetBackend",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "LocationPrivacyFilter",
   "usage_name": "locationPrivacyFilter",
   "description": "Withholds driver location data recorded outside working hours from dispatcher-facing outputs.",
   "parent": "FleetBackend",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "OrderDispatchService",
   "usage_name": "orderDispatchService",
   "description": "Manages transport orders and delivers new orders to the in-cab tablet; receives delivery confirmations.",
   "parent": "FleetBackend",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "TmsIntegrationApi",
   "usage_name": "tmsIntegrationApi",
   "description": "REST API for third-party TMS products; also forwards delivery confirmations to the customer TMS.",
   "parent": "FleetBackend",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "DispatcherConsole",
   "usage_name": "dispatcherConsole",
   "description": "Dispatcher web UI showing all trucks on a live map and presenting temperature alerts.",
   "ports": [
    {
     "name": "backendLink",
     "port_type": "DispatcherPort",
     "direction": "inout",
     "items": [
      "VisiblePosition",
      "TemperatureAlert"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DigitalTachograph",
   "usage_name": "digitalTachograph",
   "description": "Existing truck tachograph holding driving and rest times.",
   "ports": [
    {
     "name": "dataOut",
     "port_type": "TachographDataPort",
     "direction": "out",
     "items": [
      "TachographRecord"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1 per truck",
   "external": true
  },
  {
   "name": "CargoTemperatureSensor",
   "usage_name": "cargoTemperatureSensor",
   "description": "Sensor measuring cargo compartment temperature.",
   "ports": [
    {
     "name": "sampleOut",
     "port_type": "TemperatureSensorPort",
     "direction": "out",
     "items": [
      "TemperatureSample"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1 per truck",
   "external": true
  },
  {
   "name": "PositionSource",
   "usage_name": "positionSource",
   "description": "GNSS receiver and vehicle ignition signal source.",
   "ports": [
    {
     "name": "fixOut",
     "port_type": "PositionInputPort",
     "direction": "out",
     "items": [
      "PositionFix"
     ]
    },
    {
     "name": "ignitionOut",
     "port_type": "IgnitionSignalPort",
     "direction": "out",
     "items": [
      "IgnitionState"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1 per truck",
   "external": true
  },
  {
   "name": "CustomerTms",
   "usage_name": "customerTms",
   "description": "Customer transport management system receiving delivery confirmations and integrating via REST.",
   "ports": [
    {
     "name": "apiClient",
     "port_type": "TmsRestPort",
     "direction": "inout",
     "items": [
      "DeliveryConfirmation",
      "TransportOrder"
     ]
    }
   ],
   "attributes": [],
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
  {
   "name": "truckToBackend",
   "source": "telematicsUnit.backendLink",
   "target": "fleetBackend.truckLink",
   "interface": "TruckBackendInterface",
   "description": "Position, temperature and tachograph uploads."
  },
  {
   "name": "tabletToBackend",
   "source": "inCabTablet.backendLink",
   "target": "fleetBackend.tabletLink",
   "interface": "TabletBackendInterface",
   "description": "Transport orders to tablet; delivery confirmations back."
  },
  {
   "name": "backendToDispatcher",
   "source": "fleetBackend.dispatcherLink",
   "target": "dispatcherConsole.backendLink",
   "interface": "DispatcherInterface",
   "description": "Privacy-filtered positions and temperature alerts."
  },
  {
   "name": "backendToTms",
   "source": "fleetBackend.tmsApi",
   "target": "customerTms.apiClient",
   "interface": "TmsRestInterface",
   "description": "REST integration with customer and third-party TMS."
  },
  {
   "name": "tachographToTelematics",
   "source": "digitalTachograph.dataOut",
   "target": "telematicsUnit.tachographPort",
   "interface": "TachographInterface",
   "description": "Driving and rest time download."
  },
  {
   "name": "sensorToTelematics",
   "source": "cargoTemperatureSensor.sampleOut",
   "target": "telematicsUnit.temperaturePort",
   "interface": "TemperatureSensorInterface",
   "description": "Cargo temperature samples."
  },
  {
   "name": "positionToTelematics",
   "source": "positionSource.fixOut",
   "target": "telematicsUnit.positionPort",
   "interface": "PositionInterface",
   "description": "GNSS position fixes."
  },
  {
   "name": "ignitionToTelematics",
   "source": "positionSource.ignitionOut",
   "target": "telematicsUnit.ignitionPort",
   "interface": "IgnitionInterface",
   "description": "Ignition state."
  }
 ],
 "allocations": [
  {
   "requirement_id": "FT-01",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The unit samples position and sends it every 60 s while ignition is on."
  },
  {
   "requirement_id": "FT-02",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The unit samples and logs cargo temperature every 2 minutes; the backend stores it, but the logging cadence is owned by the unit."
  },
  {
   "requirement_id": "FT-03",
   "components": [
    "temperatureAlertService"
   ],
   "rationale": "Alert evaluation against the shipment range is a backend function."
  },
  {
   "requirement_id": "FT-04",
   "components": [
    "dispatcherConsole"
   ],
   "rationale": "The live map is rendered on the dispatcher console, fed by the backend."
  },
  {
   "requirement_id": "FT-05",
   "components": [
    "orderDispatchService",
    "inCabTablet"
   ],
   "rationale": "The backend sends orders and the tablet delivers them to the driver."
  },
  {
   "requirement_id": "FT-06",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "The unit downloads data from the tachograph."
  },
  {
   "requirement_id": "FT-07",
   "components": [
    "tmsIntegrationApi"
   ],
   "rationale": "The integration API forwards confirmations to the customer TMS."
  },
  {
   "requirement_id": "FT-08",
   "components": [
    "telematicsUnit"
   ],
   "rationale": "Local buffering is a unit function."
  },
  {
   "requirement_id": "FT-09",
   "components": [
    "locationPrivacyFilter"
   ],
   "rationale": "The filter withholds off-hours location data from dispatchers."
  },
  {
   "requirement_id": "FT-10",
   "components": [
    "tmsIntegrationApi"
   ],
   "rationale": "The REST API is provided by the integration component."
  }
 ],
 "verifications": [
  {
   "name": "positionIntervalTest",
   "requirement_ids": [
    "FT-01"
   ],
   "method": "test",
   "description": "With ignition on, measure the interval between position reports at the backend; expect 60 s. Verify no reports with ignition off."
  },
  {
   "name": "temperatureLogIntervalTest",
   "requirement_ids": [
    "FT-02"
   ],
   "method": "test",
   "description": "Check timestamps of logged cargo temperature records for 2-minute spacing."
  },
  {
   "name": "temperatureAlertTest",
   "requirement_ids": [
    "FT-03"
   ],
   "method": "test",
   "description": "Inject temperature values inside and outside the shipment range and verify that the dispatcher receives an alert only when outside."
  },
  {
   "name": "liveMapDemonstration",
   "requirement_ids": [
    "FT-04"
   ],
   "method": "demonstration",
   "description": "Demonstrate that all active trucks appear on the live map and update."
  },
  {
   "name": "orderDeliveryTest",
   "requirement_ids": [
    "FT-05"
   ],
   "method": "test",
   "description": "Create a transport order and verify it appears on the target tablet."
  },
  {
   "name": "tachographDownloadTest",
   "requirement_ids": [
    "FT-06"
   ],
   "method": "test",
   "description": "Connect to a tachograph (or simulator) and verify that driving and rest times are downloaded and reach the backend."
  },
  {
   "name": "deliveryForwardingTest",
   "requirement_ids": [
    "FT-07"
   ],
   "method": "test",
   "description": "Submit a delivery confirmation and verify that it is received by a customer TMS test endpoint."
  },
  {
   "name": "offlineBufferTest",
   "requirement_ids": [
    "FT-08"
   ],
   "method": "test",
   "description": "Simulate loss of coverage for 30 days and verify that no data is lost and that it is uploaded on reconnection. Complement with a storage-sizing analysis."
  },
  {
   "name": "privacyFilterTest",
   "requirement_ids": [
    "FT-09"
   ],
   "method": "test",
   "description": "Record positions inside and outside working hours and verify that only in-hours positions are visible to dispatchers."
  },
  {
   "name": "restApiTest",
   "requirement_ids": [
    "FT-10"
   ],
   "method": "test",
   "description": "Exercise the REST API with a third-party TMS client and verify the documented endpoints and behaviour."
  }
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
  "The live map is assumed to display only trucks whose location data is permitted by the privacy filter, which is interpreted as 'all trucks' during working hours.",
  "[consistency] component telemetryIngestService has unknown parent FleetBackend",
  "[consistency] component temperatureAlertService has unknown parent FleetBackend",
  "[consistency] component locationPrivacyFilter has unknown parent FleetBackend",
  "[consistency] component orderDispatchService has unknown parent FleetBackend",
  "[consistency] component tmsIntegrationApi has unknown parent FleetBackend",
  "[consistency] component fleetBackend satisfies no requirement (possibly unnecessary)",
  "[consistency] component telemetryIngestService satisfies no requirement (possibly unnecessary)"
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

