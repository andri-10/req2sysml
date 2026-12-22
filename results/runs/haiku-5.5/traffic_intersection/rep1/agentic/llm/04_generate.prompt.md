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
  "id": "TS-01",
  "original_text": "The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
  "normalized_text": "The adaptive signal controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-02",
  "original_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
  "normalized_text": "The adaptive signal controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-03",
  "original_text": "Approaching trams shall receive priority by extending or advancing their green phase.",
  "normalized_text": "The adaptive signal controller shall give priority to approaching trams by extending or advancing their green phase.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-04",
  "original_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
  "normalized_text": "The adaptive signal controller shall send its signal plan status and detector counts to the traffic management centre (TMC) every minute.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-05",
  "original_text": "The TMC shall be able to switch the controller to a predefined fixed-time plan remotely.",
  "normalized_text": "The adaptive signal controller shall allow the external TMC to switch the controller to a predefined fixed-time plan remotely.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-06",
  "original_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
  "normalized_text": "The system shall switch all signals to flashing amber within 300 ms when conflicting green signals are detected.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "switch time to flashing amber",
    "operator": "<=",
    "value": "300",
    "unit": "ms",
    "source_quote": "within 300 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-07",
  "original_text": "Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s.",
  "normalized_text": "The adaptive signal controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "pedestrian walking speed (design basis)",
    "operator": "=",
    "value": "1.2",
    "unit": "m/s",
    "source_quote": "at a walking speed of 1.2 m/s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-08",
  "original_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
  "normalized_text": "If all vehicle detectors fail, the adaptive signal controller shall fall back to the fixed-time plan.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-09",
  "original_text": "The equipment shall operate between -25 \u00b0C and 60 \u00b0C.",
  "normalized_text": "The equipment shall operate at ambient temperatures between -25 \u00b0C and 60 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "operating temperature",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "between -25 \u00b0C and 60 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "operating temperature",
    "operator": "<=",
    "value": "60",
    "unit": "\u00b0C",
    "source_quote": "between -25 \u00b0C and 60 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-10",
  "original_text": "The controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
  "normalized_text": "The adaptive signal controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "AdaptiveSignalController",
 "description": "The AdaptiveSignalController is a roadside traffic signal controller that adapts green times to measured vehicle volumes, gives priority to approaching trams, and serves pedestrian calls with crossing-time-based green intervals. It reports plan status and detector counts to the traffic management centre (TMC) every minute, accepts remote switching to a predefined fixed-time plan, falls back to that plan when all vehicle detectors fail, and forces flashing amber within 300 ms when conflicting greens are detected. The logical architecture separates plan generation, pedestrian and tram request handling, operating-mode supervision, conflict monitoring with signal output, and TMC communication, all housed in a single environmentally rated controller cabinet.",
 "boundary": [
  "INSIDE: adaptiveSignalController root and its sub-components (detectorInterface, adaptivePlanner, pedestrianPhaseManager, tramPriorityManager, operatingModeSupervisor, conflictMonitor, signalOutputDriver, tmcGateway, controllerCabinet)",
  "OUTSIDE: vehicle detectors (including tram approach detection), pedestrian push buttons, signal heads and lamps, traffic management centre, pedestrians, tram and vehicle traffic"
 ],
 "components": [
  {
   "name": "AdaptiveSignalController",
   "usage_name": "adaptiveSignalController",
   "description": "Root logical part of the traffic signal controller system of interest. Carries system-wide compliance with EN 12675 functional safety for traffic signal controllers.",
   "ports": [],
   "attributes": [
    {
     "name": "complianceStandard",
     "type": "String",
     "value": "EN 12675",
     "source_requirement": "TS-10"
    }
   ],
   "external": false
  },
  {
   "name": "ControllerCabinet",
   "usage_name": "controllerCabinet",
   "description": "Enclosure and electronics housing for the controller equipment, rated for the specified ambient temperature range.",
   "parent": "adaptiveSignalController",
   "ports": [],
   "attributes": [
    {
     "name": "minOperatingTemperature",
     "type": "Real",
     "value": "-25",
     "unit": "°C",
     "source_requirement": "TS-09"
    },
    {
     "name": "maxOperatingTemperature",
     "type": "Real",
     "value": "60",
     "unit": "°C",
     "source_requirement": "TS-09"
    }
   ],
   "external": false
  },
  {
   "name": "DetectorInterface",
   "usage_name": "detectorInterface",
   "description": "Acquires raw detector data, aggregates vehicle counts per approach, extracts tram approach requests, and monitors detector health so the supervisor can detect total detector failure.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "detectorIn",
     "port_type": "DetectorInputPort",
     "direction": "in",
     "items": [
      "DetectorCount",
      "DetectorStatus"
     ]
    },
    {
     "name": "vehicleCounts",
     "port_type": "VehicleCountPort",
     "direction": "out",
     "items": [
      "VehicleCount"
     ]
    },
    {
     "name": "detectorHealth",
     "port_type": "DetectorHealthPort",
     "direction": "out",
     "items": [
      "DetectorStatus"
     ]
    },
    {
     "name": "tramRequest",
     "port_type": "TramPriorityPort",
     "direction": "out",
     "items": [
      "TramRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AdaptivePlanner",
   "usage_name": "adaptivePlanner",
   "description": "Computes the adaptive signal plan by adjusting green times to measured traffic volumes, incorporating pedestrian green requests and tram priority adjustments.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "vehicleCounts",
     "port_type": "VehicleCountPort",
     "direction": "in",
     "items": [
      "VehicleCount"
     ]
    },
    {
     "name": "pedestrianRequest",
     "port_type": "PedestrianCallPort",
     "direction": "in",
     "items": [
      "PedestrianCall"
     ]
    },
    {
     "name": "tramPriority",
     "port_type": "TramPriorityPort",
     "direction": "in",
     "items": [
      "TramRequest"
     ]
    },
    {
     "name": "signalPlan",
     "port_type": "SignalPlanPort",
     "direction": "out",
     "items": [
      "SignalPlan"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PedestrianPhaseManager",
   "usage_name": "pedestrianPhaseManager",
   "description": "Latches pedestrian push-button calls, serves them in the next signal cycle, and computes pedestrian green times from crossing distance and the design walking speed.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "callIn",
     "port_type": "PedestrianCallPort",
     "direction": "in",
     "items": [
      "PedestrianCall"
     ]
    },
    {
     "name": "pedestrianRequest",
     "port_type": "PedestrianCallPort",
     "direction": "out",
     "items": [
      "PedestrianCall"
     ]
    }
   ],
   "attributes": [
    {
     "name": "pedestrianWalkingSpeed",
     "type": "Real",
     "value": "1.2",
     "unit": "m/s",
     "source_requirement": "TS-07"
    }
   ],
   "external": false
  },
  {
   "name": "TramPriorityManager",
   "usage_name": "tramPriorityManager",
   "description": "Evaluates approaching tram requests and produces green extension or advance requests for the adaptive planner.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "tramIn",
     "port_type": "TramPriorityPort",
     "direction": "in",
     "items": [
      "TramRequest"
     ]
    },
    {
     "name": "tramPriority",
     "port_type": "TramPriorityPort",
     "direction": "out",
     "items": [
      "TramRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "OperatingModeSupervisor",
   "usage_name": "operatingModeSupervisor",
   "description": "Selects the active plan source: the adaptive plan in normal operation, or the stored predefined fixed-time plan when commanded remotely by the TMC or when all vehicle detectors have failed.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "detectorHealth",
     "port_type": "DetectorHealthPort",
     "direction": "in",
     "items": [
      "DetectorStatus"
     ]
    },
    {
     "name": "modeCommandIn",
     "port_type": "ModeCommandPort",
     "direction": "in",
     "items": [
      "OperatingMode"
     ]
    },
    {
     "name": "adaptivePlanIn",
     "port_type": "SignalPlanPort",
     "direction": "in",
     "items": [
      "SignalPlan"
     ]
    },
    {
     "name": "activePlan",
     "port_type": "SignalPlanPort",
     "direction": "out",
     "items": [
      "SignalPlan"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ConflictMonitor",
   "usage_name": "conflictMonitor",
   "description": "Independently monitors signal lamp states and detects conflicting green indications, raising a conflict alarm.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "lampFeedbackIn",
     "port_type": "LampCommandPort",
     "direction": "in",
     "items": [
      "LampState"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "ConflictAlarmPort",
     "direction": "out",
     "items": [
      "ConflictAlarm"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SignalOutputDriver",
   "usage_name": "signalOutputDriver",
   "description": "Converts the active signal plan into lamp commands and switches all signals to flashing amber upon a conflict alarm.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "planIn",
     "port_type": "SignalPlanPort",
     "direction": "in",
     "items": [
      "SignalPlan"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "ConflictAlarmPort",
     "direction": "in",
     "items": [
      "ConflictAlarm"
     ]
    },
    {
     "name": "lampOut",
     "port_type": "LampCommandPort",
     "direction": "out",
     "items": [
      "LampState"
     ]
    }
   ],
   "attributes": [
    {
     "name": "flashingAmberSwitchTime",
     "type": "DurationValue",
     "value": "300",
     "unit": "ms",
     "source_requirement": "TS-06"
    }
   ],
   "external": false
  },
  {
   "name": "TmcGateway",
   "usage_name": "tmcGateway",
   "description": "Sends plan status and detector counts to the TMC every minute and receives remote commands, including switching to the fixed-time plan.",
   "parent": "adaptiveSignalController",
   "ports": [
    {
     "name": "tmcLink",
     "port_type": "TmcLinkPort",
     "direction": "inout",
     "items": [
      "StatusReport",
      "RemoteCommand"
     ]
    },
    {
     "name": "vehicleCounts",
     "port_type": "VehicleCountPort",
     "direction": "in",
     "items": [
      "VehicleCount"
     ]
    },
    {
     "name": "modeCommand",
     "port_type": "ModeCommandPort",
     "direction": "out",
     "items": [
      "OperatingMode"
     ]
    }
   ],
   "attributes": [
    {
     "name": "reportingInterval",
     "type": "DurationValue",
     "value": "1",
     "unit": "min",
     "source_requirement": "TS-04"
    }
   ],
   "external": false
  },
  {
   "name": "VehicleDetectors",
   "usage_name": "vehicleDetectors",
   "description": "External vehicle detector array providing vehicle counts, tram approach detection, and detector status.",
   "ports": [
    {
     "name": "detectorOut",
     "port_type": "DetectorInputPort",
     "direction": "out",
     "items": [
      "DetectorCount",
      "DetectorStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PedestrianPushButton",
   "usage_name": "pedestrianPushButton",
   "description": "External pedestrian push button providing crossing calls.",
   "ports": [
    {
     "name": "callOut",
     "port_type": "PedestrianCallPort",
     "direction": "out",
     "items": [
      "PedestrianCall"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SignalHeads",
   "usage_name": "signalHeads",
   "description": "External signal heads and lamps driven by the controller and reporting lamp state feedback.",
   "ports": [
    {
     "name": "lampIn",
     "port_type": "LampCommandPort",
     "direction": "in",
     "items": [
      "LampState"
     ]
    },
    {
     "name": "lampFeedback",
     "port_type": "LampCommandPort",
     "direction": "out",
     "items": [
      "LampState"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "TrafficManagementCentre",
   "usage_name": "trafficManagementCentre",
   "description": "External traffic management centre that receives status and counts and issues remote commands.",
   "ports": [
    {
     "name": "tmcLink",
     "port_type": "TmcLinkPort",
     "direction": "inout",
     "items": [
      "StatusReport",
      "RemoteCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "DetectorInputPort",
  "VehicleCountPort",
  "DetectorHealthPort",
  "TramPriorityPort",
  "PedestrianCallPort",
  "SignalPlanPort",
  "LampCommandPort",
  "ConflictAlarmPort",
  "TmcLinkPort",
  "ModeCommandPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "detectorFeed",
   "source": "vehicleDetectors.detectorOut",
   "target": "detectorInterface.detectorIn",
   "description": "Raw detector counts and status from the vehicle detector array to the detector interface."
  },
  {
   "name": "vehicleCountFeed",
   "source": "detectorInterface.vehicleCounts",
   "target": "adaptivePlanner.vehicleCounts",
   "description": "Aggregated vehicle volumes used for adaptive green time calculation."
  },
  {
   "name": "countsToTmc",
   "source": "detectorInterface.vehicleCounts",
   "target": "tmcGateway.vehicleCounts",
   "description": "Detector counts forwarded to the TMC gateway for periodic reporting."
  },
  {
   "name": "detectorHealthFeed",
   "source": "detectorInterface.detectorHealth",
   "target": "operatingModeSupervisor.detectorHealth",
   "description": "Detector health status used to detect total detector failure."
  },
  {
   "name": "tramRequestFeed",
   "source": "detectorInterface.tramRequest",
   "target": "tramPriorityManager.tramIn",
   "description": "Approaching tram detections forwarded for priority evaluation."
  },
  {
   "name": "tramPriorityFeed",
   "source": "tramPriorityManager.tramPriority",
   "target": "adaptivePlanner.tramPriority",
   "description": "Tram green extension or advance requests applied in plan generation."
  },
  {
   "name": "pedestrianCallFeed",
   "source": "pedestrianPushButton.callOut",
   "target": "pedestrianPhaseManager.callIn",
   "description": "Pedestrian push-button call signal."
  },
  {
   "name": "pedestrianRequestFeed",
   "source": "pedestrianPhaseManager.pedestrianRequest",
   "target": "adaptivePlanner.pedestrianRequest",
   "description": "Latched pedestrian calls with computed pedestrian green times for the next cycle."
  },
  {
   "name": "adaptivePlanFeed",
   "source": "adaptivePlanner.signalPlan",
   "target": "operatingModeSupervisor.adaptivePlanIn",
   "description": "Adaptive signal plan offered to the mode supervisor."
  },
  {
   "name": "activePlanFeed",
   "source": "operatingModeSupervisor.activePlan",
   "target": "signalOutputDriver.planIn",
   "description": "Active plan (adaptive or fixed-time) passed to the signal output driver."
  },
  {
   "name": "lampCommandFeed",
   "source": "signalOutputDriver.lampOut",
   "target": "signalHeads.lampIn",
   "description": "Lamp commands sent to the signal heads."
  },
  {
   "name": "lampFeedbackFeed",
   "source": "signalHeads.lampFeedback",
   "target": "conflictMonitor.lampFeedbackIn",
   "description": "Lamp state feedback observed by the conflict monitor."
  },
  {
   "name": "conflictAlarmFeed",
   "source": "conflictMonitor.alarmOut",
   "target": "signalOutputDriver.alarmIn",
   "description": "Conflict alarm that triggers switching to flashing amber."
  },
  {
   "name": "tmcLinkFeed",
   "source": "tmcGateway.tmcLink",
   "target": "trafficManagementCentre.tmcLink",
   "description": "Bidirectional link for status reports and remote commands with the TMC."
  },
  {
   "name": "remoteModeFeed",
   "source": "tmcGateway.modeCommand",
   "target": "operatingModeSupervisor.modeCommandIn",
   "description": "Remote TMC command to switch to the fixed-time plan, forwarded to the mode supervisor."
  }
 ],
 "allocations": [
  {
   "requirement_id": "TS-01",
   "components": [
    "adaptivePlanner"
   ],
   "rationale": "Green time computation from measured volumes is the core function of the adaptive planner."
  },
  {
   "requirement_id": "TS-02",
   "components": [
    "pedestrianPhaseManager"
   ],
   "rationale": "Pedestrian call latching and next-cycle service are handled by the pedestrian phase manager."
  },
  {
   "requirement_id": "TS-03",
   "components": [
    "tramPriorityManager"
   ],
   "rationale": "Tram detection evaluation and green extension or advance requests are handled by the tram priority manager."
  },
  {
   "requirement_id": "TS-04",
   "components": [
    "tmcGateway"
   ],
   "rationale": "Periodic one-minute reporting of plan status and detector counts is the responsibility of the TMC gateway."
  },
  {
   "requirement_id": "TS-05",
   "components": [
    "tmcGateway",
    "operatingModeSupervisor"
   ],
   "rationale": "The gateway receives the remote switch command and the mode supervisor executes the switch to the fixed-time plan; both are genuinely involved."
  },
  {
   "requirement_id": "TS-06",
   "components": [
    "conflictMonitor",
    "signalOutputDriver"
   ],
   "rationale": "The conflict monitor detects conflicting greens and the signal output driver performs the switch to flashing amber within 300 ms."
  },
  {
   "requirement_id": "TS-07",
   "components": [
    "pedestrianPhaseManager"
   ],
   "rationale": "Pedestrian green time computation based on the 1.2 m/s design walking speed is handled by the pedestrian phase manager."
  },
  {
   "requirement_id": "TS-08",
   "components": [
    "operatingModeSupervisor"
   ],
   "rationale": "The mode supervisor monitors detector health and selects the fixed-time plan when all detectors fail."
  },
  {
   "requirement_id": "TS-09",
   "components": [
    "controllerCabinet"
   ],
   "rationale": "The environmental operating range is a property of the enclosure and its equipment."
  },
  {
   "requirement_id": "TS-10",
   "components": [
    "adaptiveSignalController"
   ],
   "rationale": "EN 12675 compliance is a system-wide property of the controller and is allocated to the root."
  }
 ],
 "verifications": [
  {
   "name": "verifyAdaptiveGreenAdaptation",
   "requirement_ids": [
    "TS-01"
   ],
   "method": "test",
   "description": "Simulate varying approach volumes on the detector inputs and verify that green splits change in the expected direction and magnitude."
  },
  {
   "name": "verifyPedestrianNextCycleService",
   "requirement_ids": [
    "TS-02"
   ],
   "method": "test",
   "description": "Press the pedestrian button at varying points within a cycle and verify the pedestrian green is served in the immediately following cycle."
  },
  {
   "name": "verifyTramPriorityResponse",
   "requirement_ids": [
    "TS-03"
   ],
   "method": "demonstration",
   "description": "Present approaching tram detections in a test rig and verify that the tram phase is extended or advanced as required."
  },
  {
   "name": "verifyTmcOneMinuteReporting",
   "requirement_ids": [
    "TS-04"
   ],
   "method": "test",
   "description": "Monitor the TMC link over an extended period and verify that status and detector count reports arrive at one-minute intervals with plan status and counts included."
  },
  {
   "name": "verifyRemoteFixedTimeSwitch",
   "requirement_ids": [
    "TS-05"
   ],
   "method": "test",
   "description": "Issue a remote fixed-time plan command from a TMC simulator and verify the controller switches to and runs the predefined plan."
  },
  {
   "name": "verifyFlashingAmberSwitchTime",
   "requirement_ids": [
    "TS-06"
   ],
   "method": "test",
   "description": "Inject conflicting green indications on a hardware-in-the-loop rig and measure the time to flashing amber, verifying it is 300 ms or less."
  },
  {
   "name": "verifyPedestrianGreenTimeBasis",
   "requirement_ids": [
    "TS-07"
   ],
   "method": "analysis",
   "description": "Verify by calculation that each configured pedestrian green is at least the crossing length divided by 1.2 m/s, plus any required clearance, for every crossing."
  },
  {
   "name": "verifyDetectorFailureFallback",
   "requirement_ids": [
    "TS-08"
   ],
   "method": "test",
   "description": "Disconnect or fail all vehicle detector inputs and verify the controller falls back to the predefined fixed-time plan."
  },
  {
   "name": "verifyEnvironmentalOperatingRange",
   "requirement_ids": [
    "TS-09"
   ],
   "method": "test",
   "description": "Operate the controller in an environmental chamber at -25 °C and 60 °C and verify correct functional operation at both limits."
  },
  {
   "name": "verifyEn12675Compliance",
   "requirement_ids": [
    "TS-10"
   ],
   "method": "inspection",
   "description": "Review the functional safety documentation, hazard analysis, and certification evidence against the EN 12675 requirements."
  }
 ],
 "assumptions": [
  "The controller is a single roadside unit; all logical components are co-located in one controller cabinet, and external actors (detectors, push buttons, signal heads, TMC) are outside the boundary.",
  "Tram approach detection is provided by the vehicle detector array and is interpreted by the detector interface; no separate tram detector or radio link is assumed.",
  "The adaptive planner is the single generator of the adaptive plan; pedestrian and tram requests are inputs to it rather than separate plan sources.",
  "The operating mode supervisor is the single selector of the active plan, and the predefined fixed-time plan is stored within its configuration.",
  "All-detector failure is interpreted as no valid detector data over a configurable timeout, which is not specified in the requirements.",
  "Pedestrian crossing lengths and any clearance times are site configuration inputs not given in the requirements.",
  "Pedestrian calls are latched when pressed and cleared when served, so that service occurs in the next cycle.",
  "The conflict monitor is assumed to be independent of the adaptive planner so that a planner fault cannot suppress the flashing amber response.",
  "The 300 ms flashing amber switch time is assumed to be measured from detection of the conflict at the monitor to the lamp output change at the signal heads.",
  "The 1-minute reporting interval is assumed to be a nominal period and not a hard real-time deadline on each individual report.",
  "The remote switch to the fixed-time plan is assumed to take effect at the next cycle boundary, which the requirements do not specify.",
  "The -25 °C to 60 °C operating range is assumed to apply to the controller cabinet and its internal electronics.",
  "EN 12675 compliance is treated as a system-level property allocated to the root component rather than to any single sub-component.",
  "The root component carries no ports; all external interactions occur at the sub-component level through the external actor components.",
  "[consistency] component detectorInterface satisfies no requirement (possibly unnecessary)"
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

