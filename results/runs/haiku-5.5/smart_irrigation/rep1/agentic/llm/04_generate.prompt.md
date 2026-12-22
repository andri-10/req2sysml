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
  "id": "R-001",
  "original_text": "The system shall measure the soil moisture in each zone.",
  "normalized_text": "The system shall measure the soil moisture in each zone.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The system shall open the valve of a zone when its soil moisture falls below the configured threshold.",
  "normalized_text": "The system shall open the valve of a zone when the soil moisture of that zone falls below the configured threshold.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
  "normalized_text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "forecast rainfall",
    "operator": ">",
    "value": "5",
    "unit": "mm",
    "source_quote": "predicts more than 5 mm of rain",
    "verified_in_source": true
   },
   {
    "parameter": "forecast look-ahead",
    "operator": "=",
    "value": "24",
    "unit": "hours",
    "source_quote": "in the next 24 hours",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-004",
  "original_text": "The pump shall only run while at least one zone valve is open.",
  "normalized_text": "The system shall run the pump only while at least one zone valve is open.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "The system shall record the water volume used per zone and per day.",
  "normalized_text": "The system shall record the water volume used per zone and per day.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "original_text": "The farmer shall be able to view moisture levels and water consumption on a web dashboard.",
  "normalized_text": "The system shall allow the farmer to view soil moisture levels and water consumption on a web dashboard.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
  "normalized_text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "Sensor nodes shall operate for at least two years on one battery set.",
  "normalized_text": "Sensor nodes shall operate for at least two years on one battery set.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-009",
  "original_text": "The dashboard should be simple enough for farmers with little computer experience.",
  "normalized_text": "The system should provide a dashboard that is simple enough for farmers with little computer experience.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "IrrigationSystem",
 "description": "IrrigationSystem is a zoned, sensor-driven irrigation controller. Wireless soil moisture sensor nodes report moisture per zone to an IrrigationController, which opens a zone's ZoneValve when moisture falls below a configured threshold, skips scheduled irrigation when the WeatherForecastProvider predicts more than 5 mm of rain within 24 hours, and runs the PumpUnit only while at least one valve is open. A FlowMeter measures delivered flow, which the WaterUsageLogger records as volume per zone per day and which the IrrigationController also uses to detect a burst pipe, in which case it stops the pump and raises an alarm on the AlarmIndicator. A FarmerDashboard presents moisture levels, water consumption and alarms to the farmer through a simple web interface.",
 "boundary": [
  "Inside: IrrigationController, SoilMoistureSensorNode, ZoneValve, PumpUnit, FlowMeter, WaterUsageLogger, AlarmIndicator, FarmerDashboard",
  "Outside: Farmer (user of the dashboard), WeatherForecastProvider (external forecast service), water source, field plumbing and crops, electrical mains supply"
 ],
 "components": [
  {
   "name": "IrrigationController",
   "usage_name": "irrigationController",
   "description": "Central control logic: evaluates moisture thresholds, applies the forecast-based skip rule, opens and closes zone valves, commands the pump, detects burst pipes from flow data and forwards volume and status data.",
   "ports": [
    {
     "name": "moistureIn",
     "port_type": "MoistureReadingPort",
     "direction": "in",
     "items": [
      "MoistureReading"
     ]
    },
    {
     "name": "flowIn",
     "port_type": "FlowReadingPort",
     "direction": "in",
     "items": [
      "FlowReading"
     ]
    },
    {
     "name": "forecastIn",
     "port_type": "ForecastPort",
     "direction": "in",
     "items": [
      "RainForecast"
     ]
    },
    {
     "name": "valveOut",
     "port_type": "ValveCommandPort",
     "direction": "out",
     "items": [
      "ValveCommand"
     ]
    },
    {
     "name": "pumpOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "volumeOut",
     "port_type": "VolumeRecordPort",
     "direction": "out",
     "items": [
      "WaterVolumeRecord"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "AlarmSignal"
     ]
    },
    {
     "name": "dashboardOut",
     "port_type": "DashboardDataPort",
     "direction": "out",
     "items": [
      "MoistureReading",
      "AlarmSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "moistureThreshold",
     "type": "Real",
     "unit": "%",
     "source_requirement": "R-002"
    },
    {
     "name": "rainForecastLimit",
     "type": "Real",
     "value": "5",
     "unit": "mm",
     "source_requirement": "R-003"
    },
    {
     "name": "forecastLookAhead",
     "type": "DurationValue",
     "value": "24",
     "unit": "hours",
     "source_requirement": "R-003"
    }
   ],
   "external": false
  },
  {
   "name": "SoilMoistureSensorNode",
   "usage_name": "soilMoistureSensorNode",
   "description": "Battery-powered wireless node that measures soil moisture in one zone and reports readings to the IrrigationController.",
   "ports": [
    {
     "name": "moistureOut",
     "port_type": "MoistureReadingPort",
     "direction": "out",
     "items": [
      "MoistureReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "batteryLifetime",
     "type": "DurationValue",
     "value": "2",
     "unit": "years",
     "source_requirement": "R-008"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "ZoneValve",
   "usage_name": "zoneValve",
   "description": "Motorised valve that controls water supply to one irrigation zone.",
   "ports": [
    {
     "name": "valveIn",
     "port_type": "ValveCommandPort",
     "direction": "in",
     "items": [
      "ValveCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "PumpUnit",
   "usage_name": "pumpUnit",
   "description": "Pump that supplies water to the zone valves; runs only when commanded by the IrrigationController and is stopped on burst detection.",
   "ports": [
    {
     "name": "pumpIn",
     "port_type": "PumpCommandPort",
     "direction": "in",
     "items": [
      "PumpCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FlowMeter",
   "usage_name": "flowMeter",
   "description": "Inline flow sensor on the supply main that measures delivered water flow.",
   "ports": [
    {
     "name": "flowOut",
     "port_type": "FlowReadingPort",
     "direction": "out",
     "items": [
      "FlowReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WaterUsageLogger",
   "usage_name": "waterUsageLogger",
   "description": "Stores water volume per zone per day and provides consumption data to the dashboard.",
   "ports": [
    {
     "name": "volumeIn",
     "port_type": "VolumeRecordPort",
     "direction": "in",
     "items": [
      "WaterVolumeRecord"
     ]
    },
    {
     "name": "dashboardOut",
     "port_type": "DashboardDataPort",
     "direction": "out",
     "items": [
      "WaterVolumeRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AlarmIndicator",
   "usage_name": "alarmIndicator",
   "description": "Local audible and visual alarm that signals a burst-pipe condition.",
   "ports": [
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "AlarmSignal"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FarmerDashboard",
   "usage_name": "farmerDashboard",
   "description": "Web dashboard showing soil moisture, water consumption and alarms, designed for low computer experience.",
   "ports": [
    {
     "name": "controllerDataIn",
     "port_type": "DashboardDataPort",
     "direction": "in",
     "items": [
      "MoistureReading",
      "AlarmSignal"
     ]
    },
    {
     "name": "loggerDataIn",
     "port_type": "DashboardDataPort",
     "direction": "in",
     "items": [
      "WaterVolumeRecord"
     ]
    },
    {
     "name": "farmerPort",
     "port_type": "FarmerInteractionPort",
     "direction": "inout",
     "items": [
      "DashboardView"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Farmer",
   "usage_name": "farmer",
   "description": "External actor who views the dashboard.",
   "ports": [
    {
     "name": "dashboardPort",
     "port_type": "FarmerInteractionPort",
     "direction": "inout",
     "items": [
      "DashboardView"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "WeatherForecastProvider",
   "usage_name": "weatherForecastProvider",
   "description": "External weather forecast service supplying rainfall predictions.",
   "ports": [
    {
     "name": "forecastOut",
     "port_type": "ForecastPort",
     "direction": "out",
     "items": [
      "RainForecast"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "MoistureReadingPort",
  "FlowReadingPort",
  "ForecastPort",
  "ValveCommandPort",
  "PumpCommandPort",
  "VolumeRecordPort",
  "AlarmPort",
  "DashboardDataPort",
  "FarmerInteractionPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "moistureToController",
   "source": "soilMoistureSensorNode.moistureOut",
   "target": "irrigationController.moistureIn",
   "description": "Wireless moisture readings per zone."
  },
  {
   "name": "forecastToController",
   "source": "weatherForecastProvider.forecastOut",
   "target": "irrigationController.forecastIn",
   "description": "Rainfall forecast used for the skip rule."
  },
  {
   "name": "flowToController",
   "source": "flowMeter.flowOut",
   "target": "irrigationController.flowIn",
   "description": "Measured flow for volume accounting and burst detection."
  },
  {
   "name": "valveCommands",
   "source": "irrigationController.valveOut",
   "target": "zoneValve.valveIn",
   "description": "Open and close commands per zone."
  },
  {
   "name": "pumpCommands",
   "source": "irrigationController.pumpOut",
   "target": "pumpUnit.pumpIn",
   "description": "Run and stop commands for the pump."
  },
  {
   "name": "volumeToLogger",
   "source": "irrigationController.volumeOut",
   "target": "waterUsageLogger.volumeIn",
   "description": "Per-zone water volume records."
  },
  {
   "name": "alarmToIndicator",
   "source": "irrigationController.alarmOut",
   "target": "alarmIndicator.alarmIn",
   "description": "Burst-pipe alarm signal."
  },
  {
   "name": "controllerToDashboard",
   "source": "irrigationController.dashboardOut",
   "target": "farmerDashboard.controllerDataIn",
   "description": "Moisture levels and alarms for display."
  },
  {
   "name": "loggerToDashboard",
   "source": "waterUsageLogger.dashboardOut",
   "target": "farmerDashboard.loggerDataIn",
   "description": "Water consumption data for display."
  },
  {
   "name": "farmerToDashboard",
   "source": "farmer.dashboardPort",
   "target": "farmerDashboard.farmerPort",
   "description": "Farmer's interaction with the web dashboard."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "soilMoistureSensorNode"
   ],
   "rationale": "Sensor nodes perform the soil moisture measurement in each zone."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "irrigationController",
    "zoneValve"
   ],
   "rationale": "The controller decides on threshold breach and the zone valve executes the opening."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "irrigationController"
   ],
   "rationale": "The controller holds the forecast rule and gates scheduled irrigation."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "irrigationController",
    "pumpUnit"
   ],
   "rationale": "The controller issues pump commands only while a valve is open; the pump runs on those commands."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "waterUsageLogger",
    "flowMeter"
   ],
   "rationale": "The flow meter measures flow and the logger accumulates volume per zone per day."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "farmerDashboard"
   ],
   "rationale": "The web dashboard provides the farmer's view of moisture and consumption."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "irrigationController",
    "flowMeter",
    "pumpUnit",
    "alarmIndicator"
   ],
   "rationale": "The flow meter supplies the measurement, the controller detects the burst, the pump is stopped and the alarm is raised."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "soilMoistureSensorNode"
   ],
   "rationale": "Battery life is a property of the sensor node power design."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "farmerDashboard"
   ],
   "rationale": "Dashboard usability is a property of the dashboard user interface."
  }
 ],
 "verifications": [
  {
   "name": "moistureMeasurementTest",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Compare node readings against calibrated reference soil samples in each zone."
  },
  {
   "name": "valveOpenThresholdTest",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Hardware-in-the-loop test: drop simulated moisture below threshold and confirm the correct zone valve opens."
  },
  {
   "name": "forecastSkipTest",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Inject forecasts of 4 mm and 6 mm within 24 hours and confirm scheduled irrigation is skipped only for the 6 mm case."
  },
  {
   "name": "pumpInterlockTest",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Verify the pump is never energised while all zone valves are closed, across all command sequences."
  },
  {
   "name": "waterVolumeLoggingTest",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Run known flow profiles across zones and days and compare logged volumes to the reference volume."
  },
  {
   "name": "dashboardViewDemo",
   "requirement_ids": [
    "R-006"
   ],
   "method": "demonstration",
   "description": "Show moisture levels and water consumption on the web dashboard against live system data."
  },
  {
   "name": "burstPipeResponseTest",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Simulate a burst-pipe flow profile and confirm the pump stops and the alarm is raised within the specified time."
  },
  {
   "name": "batteryLifeAnalysis",
   "requirement_ids": [
    "R-008"
   ],
   "method": "analysis",
   "description": "Estimate battery consumption from the node duty cycle and radio and sensor current profiles, and confirm at least two years of operation."
  },
  {
   "name": "dashboardUsabilityDemo",
   "requirement_ids": [
    "R-009"
   ],
   "method": "demonstration",
   "description": "Have farmers with little computer experience complete core tasks on the dashboard unaided and record success and time."
  }
 ],
 "assumptions": [
  "Soil moisture is expressed as volumetric percent; the moisture threshold is configured per zone, and its value is not given in the source.",
  "Scheduled irrigation is driven by a schedule held in the IrrigationController; scheduling itself is not a stated requirement.",
  "The WeatherForecastProvider is an external service reached over the internet; forecast retrieval is assumed to be done by the controller.",
  "Sensor nodes communicate with the IrrigationController over a wireless link; the protocol is not specified.",
  "Zone valves are normally closed and the pump is a single shared pump supplying all zones.",
  "The FlowMeter sits on the common supply main, so per-zone volume is attributed by the controller from the open valve state.",
  "A burst pipe is detected from a flow reading that exceeds an expected limit; the limit value is not given in the source and is assumed to be configured.",
  "Alarms are delivered both locally by the AlarmIndicator and on the FarmerDashboard.",
  "The 24-hour look-ahead and 5 mm rain limit are taken directly from R-003 and are configured parameters.",
  "Battery life of two years (R-008) is taken from the requirement text; the constraint is marked as not verified in the source and should be confirmed.",
  "Multiplicity 1..* for SoilMoistureSensorNode and ZoneValve means one instance per irrigation zone, with the number of zones not fixed by the requirements.",
  "The IrrigationController and WaterUsageLogger are assumed to run on mains power, so battery constraints apply only to the sensor nodes.",
  "The WaterUsageLogger keeps data locally so consumption history is available to the dashboard; retention period is not specified."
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

