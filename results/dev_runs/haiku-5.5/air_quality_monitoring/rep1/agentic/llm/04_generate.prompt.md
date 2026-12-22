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
  "id": "AQ-01",
  "original_text": "Each station shall measure NO2 and O3 concentrations.",
  "normalized_text": "The station shall measure NO2 and O3 concentrations.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-02",
  "original_text": "Each station shall measure PM2.5 and PM10 concentrations.",
  "normalized_text": "The station shall measure PM2.5 and PM10 concentrations.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-03",
  "original_text": "Stations shall transmit 10-minute averages to the data platform.",
  "normalized_text": "The station shall transmit 10-minute averages to the data platform.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "averaging interval",
    "operator": "=",
    "value": "10",
    "unit": "min",
    "source_quote": "10-minute averages",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-04",
  "original_text": "The data platform shall flag measurements that fail plausibility checks.",
  "normalized_text": "The data platform shall flag measurements that fail plausibility checks.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-05",
  "original_text": "Validated hourly values shall be published on the open-data portal.",
  "normalized_text": "The data platform shall publish validated hourly values on the open-data portal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AQ-06",
  "original_text": "The platform shall alert the operator when a PM10 daily mean exceeds 50 \u00b5g/m\u00b3.",
  "normalized_text": "The platform shall alert the operator when the PM10 daily mean exceeds 50 \u00b5g/m\u00b3.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "PM10 daily mean",
    "operator": ">",
    "value": "50",
    "unit": "\u00b5g/m\u00b3",
    "source_quote": "PM10 daily mean exceeds 50 \u00b5g/m\u00b3",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-07",
  "original_text": "Stations shall operate autonomously on solar power for at least 5 days without sunshine.",
  "normalized_text": "The station shall operate autonomously on solar power for at least 5 days without sunshine.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "autonomous operation without sunshine",
    "operator": ">=",
    "value": "5",
    "unit": "days",
    "source_quote": "operate autonomously on solar power for at least 5 days without sunshine",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-08",
  "original_text": "Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.",
  "normalized_text": "The station shall keep measurement uncertainty for NO2 at the hourly limit value at or below 25 %.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "measurement uncertainty for NO2 at the hourly limit value",
    "operator": "<=",
    "value": "25",
    "unit": "%",
    "source_quote": "Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-09",
  "original_text": "Stations shall buffer at least 7 days of data locally when the mobile network is unavailable.",
  "normalized_text": "The station shall buffer at least 7 days of data locally when the mobile network is unavailable.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "local data buffer duration",
    "operator": ">=",
    "value": "7",
    "unit": "days",
    "source_quote": "buffer at least 7 days of data locally",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AQ-10",
  "original_text": "Data exports shall follow the INSPIRE data specification for environmental monitoring facilities.",
  "normalized_text": "The system shall ensure that data exports follow the INSPIRE data specification for environmental monitoring facilities.",
  "type": "non-functional",
  "subtype": "interoperability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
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
   "ports": [
    {
     "name": "sampleInlet",
     "port_type": "AmbientAirPort",
     "direction": "in",
     "items": [
      "AmbientAir"
     ]
    },
    {
     "name": "gasMeasurementOut",
     "port_type": "GasMeasurementPort",
     "direction": "out",
     "items": [
      "GasConcentrationSample"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "no2UncertaintyLimit",
     "type": "Real",
     "value": "25",
     "unit": "%",
     "source_requirement": "AQ-08"
    }
   ],
   "external": false
  },
  {
   "name": "ParticulateMonitor",
   "usage_name": "particulateMonitor",
   "description": "Measures PM2.5 and PM10 mass concentrations in ambient air.",
   "ports": [
    {
     "name": "sampleInlet",
     "port_type": "AmbientAirPort",
     "direction": "in",
     "items": [
      "AmbientAir"
     ]
    },
    {
     "name": "particulateMeasurementOut",
     "port_type": "ParticulateMeasurementPort",
     "direction": "out",
     "items": [
      "ParticulateConcentrationSample"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DataLogger",
   "usage_name": "dataLogger",
   "description": "Collects gas and particulate measurements and forms 10-minute averages for onward storage and transmission.",
   "ports": [
    {
     "name": "gasIn",
     "port_type": "GasMeasurementPort",
     "direction": "in",
     "items": [
      "GasConcentrationSample"
     ]
    },
    {
     "name": "particulateIn",
     "port_type": "ParticulateMeasurementPort",
     "direction": "in",
     "items": [
      "ParticulateConcentrationSample"
     ]
    },
    {
     "name": "averagedOut",
     "port_type": "LocalStoragePort",
     "direction": "out",
     "items": [
      "AveragedRecord"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "averagingInterval",
     "type": "DurationValue",
     "value": "10",
     "unit": "min",
     "source_requirement": "AQ-03"
    }
   ],
   "external": false
  },
  {
   "name": "LocalDataBuffer",
   "usage_name": "localDataBuffer",
   "description": "Stores averaged records on the station so that at least 7 days of data are retained while the mobile network is unavailable.",
   "ports": [
    {
     "name": "bufferIn",
     "port_type": "LocalStoragePort",
     "direction": "in",
     "items": [
      "AveragedRecord"
     ]
    },
    {
     "name": "bufferOut",
     "port_type": "AveragedDataPort",
     "direction": "out",
     "items": [
      "AveragedRecord"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "bufferDuration",
     "type": "DurationValue",
     "value": "7",
     "unit": "days",
     "source_requirement": "AQ-09"
    }
   ],
   "external": false
  },
  {
   "name": "TelemetryModem",
   "usage_name": "telemetryModem",
   "description": "Transmits 10-minute averaged records from the local buffer to the data platform over the mobile network.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "AveragedDataPort",
     "direction": "in",
     "items": [
      "AveragedRecord"
     ]
    },
    {
     "name": "mobileLink",
     "port_type": "MobileNetworkPort",
     "direction": "inout",
     "items": [
      "AveragedRecord"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PowerSystem",
   "usage_name": "powerSystem",
   "description": "Harvests solar energy and stores it so the station runs autonomously for at least 5 days without sunshine.",
   "ports": [
    {
     "name": "powerOut",
     "port_type": "ElectricalPowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "autonomyDuration",
     "type": "DurationValue",
     "value": "5",
     "unit": "days",
     "source_requirement": "AQ-07"
    }
   ],
   "external": false
  },
  {
   "name": "DataValidator",
   "usage_name": "dataValidator",
   "description": "Runs plausibility checks on received averaged records and flags those that fail, producing validated records.",
   "ports": [
    {
     "name": "receivedIn",
     "port_type": "AveragedDataPort",
     "direction": "in",
     "items": [
      "AveragedRecord"
     ]
    },
    {
     "name": "validatedOut",
     "port_type": "ValidatedDataPort",
     "direction": "out",
     "items": [
      "ValidatedRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AlertService",
   "usage_name": "alertService",
   "description": "Computes the PM10 daily mean from validated records and alerts the operator when it exceeds 50 µg/m³.",
   "ports": [
    {
     "name": "validatedIn",
     "port_type": "ValidatedDataPort",
     "direction": "in",
     "items": [
      "ValidatedRecord"
     ]
    },
    {
     "name": "alertOut",
     "port_type": "OperatorAlertPort",
     "direction": "out",
     "items": [
      "OperatorAlert"
     ]
    }
   ],
   "attributes": [
    {
     "name": "pm10DailyMeanThreshold",
     "type": "Real",
     "value": "50",
     "unit": "µg/m³",
     "source_requirement": "AQ-06"
    }
   ],
   "external": false
  },
  {
   "name": "OpenDataPublisher",
   "usage_name": "openDataPublisher",
   "description": "Aggregates validated records into hourly values and exports them in an INSPIRE environmental monitoring facilities data specification to the open-data portal.",
   "ports": [
    {
     "name": "validatedIn",
     "port_type": "ValidatedDataPort",
     "direction": "in",
     "items": [
      "ValidatedRecord"
     ]
    },
    {
     "name": "exportOut",
     "port_type": "OpenDataExportPort",
     "direction": "out",
     "items": [
      "InspireDataset"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Operator",
   "usage_name": "operator",
   "description": "Person responsible for the station who receives alerts.",
   "ports": [
    {
     "name": "alertIn",
     "port_type": "OperatorAlertPort",
     "direction": "in",
     "items": [
      "OperatorAlert"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "OpenDataPortal",
   "usage_name": "openDataPortal",
   "description": "External open-data portal that publishes the validated hourly values.",
   "ports": [
    {
     "name": "exportIn",
     "port_type": "OpenDataExportPort",
     "direction": "in",
     "items": [
      "InspireDataset"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "MobileNetwork",
   "usage_name": "mobileNetwork",
   "description": "External mobile carrier network providing the transport link between the station and the data platform.",
   "ports": [
    {
     "name": "networkPort",
     "port_type": "MobileNetworkPort",
     "direction": "inout",
     "items": [
      "AveragedRecord"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "AmbientAir",
   "usage_name": "ambientAir",
   "description": "External ambient air, the medium sampled by the station.",
   "ports": [
    {
     "name": "airOut",
     "port_type": "AmbientAirPort",
     "direction": "out",
     "items": [
      "AmbientAir"
     ]
    }
   ],
   "attributes": [],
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
  {
   "name": "ambientToGas",
   "source": "ambientAir.airOut",
   "target": "gasAnalyser.sampleInlet",
   "description": "Ambient air supplied to the gas analyser inlet."
  },
  {
   "name": "ambientToParticulate",
   "source": "ambientAir.airOut",
   "target": "particulateMonitor.sampleInlet",
   "description": "Ambient air supplied to the particulate monitor inlet."
  },
  {
   "name": "gasToLogger",
   "source": "gasAnalyser.gasMeasurementOut",
   "target": "dataLogger.gasIn",
   "description": "NO2 and O3 samples passed to the data logger."
  },
  {
   "name": "particulateToLogger",
   "source": "particulateMonitor.particulateMeasurementOut",
   "target": "dataLogger.particulateIn",
   "description": "PM2.5 and PM10 samples passed to the data logger."
  },
  {
   "name": "loggerToBuffer",
   "source": "dataLogger.averagedOut",
   "target": "localDataBuffer.bufferIn",
   "description": "10-minute averaged records written to the local buffer."
  },
  {
   "name": "bufferToModem",
   "source": "localDataBuffer.bufferOut",
   "target": "telemetryModem.recordIn",
   "description": "Buffered records released to the telemetry modem for transmission."
  },
  {
   "name": "modemToNetwork",
   "source": "telemetryModem.mobileLink",
   "target": "mobileNetwork.networkPort",
   "interface": "MobileNetworkInterface",
   "description": "Records transmitted over the mobile network."
  },
  {
   "name": "networkToValidator",
   "source": "mobileNetwork.networkPort",
   "target": "dataValidator.receivedIn",
   "interface": "MobileNetworkInterface",
   "description": "Records delivered from the mobile network to the data platform validator."
  },
  {
   "name": "validatorToAlert",
   "source": "dataValidator.validatedOut",
   "target": "alertService.validatedIn",
   "description": "Validated records provided to the alert service."
  },
  {
   "name": "validatorToPublisher",
   "source": "dataValidator.validatedOut",
   "target": "openDataPublisher.validatedIn",
   "description": "Validated records provided to the open-data publisher."
  },
  {
   "name": "alertToOperator",
   "source": "alertService.alertOut",
   "target": "operator.alertIn",
   "description": "PM10 daily mean alert delivered to the operator."
  },
  {
   "name": "publisherToPortal",
   "source": "openDataPublisher.exportOut",
   "target": "openDataPortal.exportIn",
   "interface": "InspireExportInterface",
   "description": "INSPIRE-conformant hourly dataset published to the open-data portal."
  },
  {
   "name": "powerToGas",
   "source": "powerSystem.powerOut",
   "target": "gasAnalyser.powerIn",
   "description": "Electrical power supplied to the gas analyser."
  },
  {
   "name": "powerToParticulate",
   "source": "powerSystem.powerOut",
   "target": "particulateMonitor.powerIn",
   "description": "Electrical power supplied to the particulate monitor."
  },
  {
   "name": "powerToLogger",
   "source": "powerSystem.powerOut",
   "target": "dataLogger.powerIn",
   "description": "Electrical power supplied to the data logger."
  },
  {
   "name": "powerToBuffer",
   "source": "powerSystem.powerOut",
   "target": "localDataBuffer.powerIn",
   "description": "Electrical power supplied to the local buffer."
  },
  {
   "name": "powerToModem",
   "source": "powerSystem.powerOut",
   "target": "telemetryModem.powerIn",
   "description": "Electrical power supplied to the telemetry modem."
  }
 ],
 "allocations": [
  {
   "requirement_id": "AQ-01",
   "components": [
    "gasAnalyser"
   ],
   "rationale": "NO2 and O3 measurement is performed solely by the gas analyser."
  },
  {
   "requirement_id": "AQ-02",
   "components": [
    "particulateMonitor"
   ],
   "rationale": "PM2.5 and PM10 measurement is performed solely by the particulate monitor."
  },
  {
   "requirement_id": "AQ-03",
   "components": [
    "dataLogger",
    "telemetryModem"
   ],
   "rationale": "The data logger forms the 10-minute averages (averaging interval constraint); the telemetry modem performs the transmission to the platform. Both are genuinely involved."
  },
  {
   "requirement_id": "AQ-04",
   "components": [
    "dataValidator"
   ],
   "rationale": "Plausibility checks and flagging are performed by the data validator on the platform."
  },
  {
   "requirement_id": "AQ-05",
   "components": [
    "openDataPublisher"
   ],
   "rationale": "Hourly aggregation and publication of validated values is performed by the open-data publisher."
  },
  {
   "requirement_id": "AQ-06",
   "components": [
    "alertService"
   ],
   "rationale": "The PM10 daily mean threshold check and operator alerting are performed by the alert service."
  },
  {
   "requirement_id": "AQ-07",
   "components": [
    "powerSystem"
   ],
   "rationale": "Autonomy without sunshine is a property of the solar and energy storage subsystem."
  },
  {
   "requirement_id": "AQ-08",
   "components": [
    "gasAnalyser"
   ],
   "rationale": "NO2 measurement uncertainty is a performance property of the gas analyser."
  },
  {
   "requirement_id": "AQ-09",
   "components": [
    "localDataBuffer"
   ],
   "rationale": "Local retention of at least 7 days of data during network outages is performed by the local buffer."
  },
  {
   "requirement_id": "AQ-10",
   "components": [
    "openDataPublisher"
   ],
   "rationale": "The export format conforming to the INSPIRE specification is produced by the open-data publisher."
  }
 ],
 "verifications": [
  {
   "name": "verifyGasMeasurement",
   "requirement_ids": [
    "AQ-01"
   ],
   "method": "test",
   "description": "Expose the gas analyser to reference NO2 and O3 gas standards and confirm that both species are reported."
  },
  {
   "name": "verifyParticulateMeasurement",
   "requirement_ids": [
    "AQ-02"
   ],
   "method": "test",
   "description": "Expose the particulate monitor to reference aerosol and confirm that PM2.5 and PM10 are reported."
  },
  {
   "name": "verifyAveragingAndTransmission",
   "requirement_ids": [
    "AQ-03"
   ],
   "method": "test",
   "description": "Run the station for several hours and confirm that 10-minute averages are formed and received by the platform at the 10-minute interval."
  },
  {
   "name": "verifyPlausibilityFlagging",
   "requirement_ids": [
    "AQ-04"
   ],
   "method": "test",
   "description": "Inject out-of-range and implausible records and confirm that the validator flags each of them."
  },
  {
   "name": "verifyHourlyPublication",
   "requirement_ids": [
    "AQ-05"
   ],
   "method": "demonstration",
   "description": "Demonstrate that validated hourly values appear on the open-data portal after a test period."
  },
  {
   "name": "verifyPm10Alert",
   "requirement_ids": [
    "AQ-06"
   ],
   "method": "test",
   "description": "Feed a PM10 daily mean above 50 µg/m³ and confirm that the operator receives an alert; confirm no alert below the threshold."
  },
  {
   "name": "verifyAutonomousOperation",
   "requirement_ids": [
    "AQ-07"
   ],
   "method": "demonstration",
   "description": "Operate the station with solar input disabled for 5 days and confirm continuous measurement and transmission."
  },
  {
   "name": "verifyNo2Uncertainty",
   "requirement_ids": [
    "AQ-08"
   ],
   "method": "test",
   "description": "Evaluate NO2 measurement uncertainty at the hourly limit value using a calibration against reference standards and confirm it is at or below 25 %."
  },
  {
   "name": "verifyLocalBuffering",
   "requirement_ids": [
    "AQ-09"
   ],
   "method": "test",
   "description": "Disconnect the mobile network for 7 days and confirm that all records are retained locally and delivered after reconnection."
  },
  {
   "name": "inspectInspireCompliance",
   "requirement_ids": [
    "AQ-10"
   ],
   "method": "inspection",
   "description": "Inspect exported datasets against the INSPIRE data specification for environmental monitoring facilities."
  }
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

