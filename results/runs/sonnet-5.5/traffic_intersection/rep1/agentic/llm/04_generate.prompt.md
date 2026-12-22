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
  "normalized_text": "The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-02",
  "original_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
  "normalized_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-03",
  "original_text": "Approaching trams shall receive priority by extending or advancing their green phase.",
  "normalized_text": "The controller shall give approaching trams priority by extending or advancing their green phase.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-04",
  "original_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
  "normalized_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-05",
  "original_text": "The TMC shall be able to switch the controller to a predefined fixed-time plan remotely.",
  "normalized_text": "The controller shall allow the TMC to switch it remotely to a predefined fixed-time plan.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "TS-06",
  "original_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
  "normalized_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "switch-to-flashing-amber time",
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
  "normalized_text": "The controller shall set pedestrian green times long enough to cross at a walking speed of 1.2 m/s.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "walking speed",
    "operator": "=",
    "value": "1.2",
    "unit": "m/s",
    "source_quote": "walking speed of 1.2 m/s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "TS-08",
  "original_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
  "normalized_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "TS-09",
  "original_text": "The equipment shall operate between -25 \u00b0C and 60 \u00b0C.",
  "normalized_text": "The equipment shall operate between -25 \u00b0C and 60 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "minimum operating temperature",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "between -25 \u00b0C and 60 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "maximum operating temperature",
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
  "normalized_text": "The controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "TrafficSignalControlSystem",
 "description": "Logical architecture of an adaptive intersection traffic signal controller. A SignalController composite contains a PhaseController, which does adaptive green-time calculation and pedestrian service and applies tram priority. A SignalPlanManager selects between the adaptive and fixed-time plans, including the fallback when detectors fail and the TMC-commanded switch. A TramPriorityHandler turns tram detections into priority requests. An independent ConflictMonitor forces all signals to flashing amber on conflicting greens. A TmcCommsUnit exchanges status and commands with the Traffic Management Centre. Vehicle detectors, pedestrian push buttons, a tram detection source, the signal heads and the TMC are external.",
 "boundary": [
  "Inside: SignalController and its parts PhaseController, SignalPlanManager, TramPriorityHandler, ConflictMonitor, TmcCommsUnit",
  "Inside: the controller equipment as a whole, which must meet the temperature range (TS-09) and EN 12675 (TS-10)",
  "Outside: vehicle detectors (sensors and their raw measurement)",
  "Outside: pedestrian push buttons",
  "Outside: tram detection or tram-to-infrastructure source",
  "Outside: signal heads (lamps and load switches)",
  "Outside: Traffic Management Centre (TMC) and the communication network to it"
 ],
 "components": [
  {
   "name": "SignalController",
   "usage_name": "signalController",
   "description": "Composite controller equipment that contains all logical controller functions. It carries the environmental and compliance requirements that apply to the equipment as a whole.",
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
    },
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
   "name": "PhaseController",
   "usage_name": "phaseController",
   "description": "Computes signal phases and green times. It adapts green times to measured traffic volumes, serves pedestrian requests in the next cycle, sizes pedestrian green for the design walking speed, and applies tram priority by extending or advancing the tram green. It follows the plan selected by SignalPlanManager and reports status and counts.",
   "parent": "SignalController",
   "ports": [
    {
     "name": "detectorIn",
     "port_type": "DetectorDataPort",
     "direction": "in",
     "items": [
      "VehicleCount"
     ]
    },
    {
     "name": "pedRequestIn",
     "port_type": "PedestrianRequestPort",
     "direction": "in",
     "items": [
      "PedestrianRequest"
     ]
    },
    {
     "name": "tramPriorityIn",
     "port_type": "TramPriorityPort",
     "direction": "in",
     "items": [
      "TramPriorityRequest"
     ]
    },
    {
     "name": "planIn",
     "port_type": "PlanSelectionPort",
     "direction": "in",
     "items": [
      "ActivePlanSelection"
     ]
    },
    {
     "name": "signalOut",
     "port_type": "SignalCommandPort",
     "direction": "out",
     "items": [
      "SignalCommand"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "StatusReportPort",
     "direction": "out",
     "items": [
      "SignalPlanStatus",
      "DetectorCountSummary"
     ]
    }
   ],
   "attributes": [
    {
     "name": "designWalkingSpeed",
     "type": "Real",
     "value": "1.2",
     "unit": "m/s",
     "source_requirement": "TS-07"
    }
   ],
   "external": false
  },
  {
   "name": "SignalPlanManager",
   "usage_name": "signalPlanManager",
   "description": "Selects the active control mode (adaptive or predefined fixed-time plan). It switches to fixed-time on a TMC command and falls back automatically when all detectors have failed.",
   "parent": "SignalController",
   "ports": [
    {
     "name": "detectorHealthIn",
     "port_type": "DetectorDataPort",
     "direction": "in",
     "items": [
      "VehicleCount"
     ]
    },
    {
     "name": "tmcCommandIn",
     "port_type": "TmcCommandPort",
     "direction": "in",
     "items": [
      "PlanSwitchCommand"
     ]
    },
    {
     "name": "planOut",
     "port_type": "PlanSelectionPort",
     "direction": "out",
     "items": [
      "ActivePlanSelection"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TramPriorityHandler",
   "usage_name": "tramPriorityHandler",
   "description": "Evaluates tram approach information and issues a request to extend or advance the tram green phase.",
   "parent": "SignalController",
   "ports": [
    {
     "name": "tramIn",
     "port_type": "TramDetectionPort",
     "direction": "in",
     "items": [
      "TramApproachEvent"
     ]
    },
    {
     "name": "priorityOut",
     "port_type": "TramPriorityPort",
     "direction": "out",
     "items": [
      "TramPriorityRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ConflictMonitor",
   "usage_name": "conflictMonitor",
   "description": "Independent safety monitor. It observes the signal outputs and forces all signals to flashing amber within the time limit when conflicting greens are detected.",
   "parent": "SignalController",
   "ports": [
    {
     "name": "signalStateIn",
     "port_type": "SignalFeedbackPort",
     "direction": "in",
     "items": [
      "SignalState"
     ]
    },
    {
     "name": "flashingOut",
     "port_type": "FlashingOverridePort",
     "direction": "out",
     "items": [
      "FlashingAmberCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxSwitchToFlashingAmberTime",
     "type": "DurationValue",
     "value": "300",
     "unit": "ms",
     "source_requirement": "TS-06"
    }
   ],
   "external": false
  },
  {
   "name": "TmcCommsUnit",
   "usage_name": "tmcCommsUnit",
   "description": "Communication gateway to the TMC. It sends signal plan status and detector counts periodically and forwards TMC plan-switch commands to SignalPlanManager.",
   "parent": "SignalController",
   "ports": [
    {
     "name": "statusIn",
     "port_type": "StatusReportPort",
     "direction": "in",
     "items": [
      "SignalPlanStatus",
      "DetectorCountSummary"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "TmcCommandPort",
     "direction": "out",
     "items": [
      "PlanSwitchCommand"
     ]
    },
    {
     "name": "tmcLink",
     "port_type": "TmcLinkPort",
     "direction": "inout",
     "items": [
      "SignalPlanStatus",
      "DetectorCountSummary",
      "PlanSwitchCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "reportingInterval",
     "type": "DurationValue",
     "value": "1",
     "unit": "minute",
     "source_requirement": "TS-04"
    }
   ],
   "external": false
  },
  {
   "name": "VehicleDetector",
   "usage_name": "vehicleDetectors",
   "description": "External vehicle detectors that measure traffic volumes.",
   "ports": [
    {
     "name": "countOut",
     "port_type": "DetectorDataPort",
     "direction": "out",
     "items": [
      "VehicleCount"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "PedestrianPushButton",
   "usage_name": "pushButtons",
   "description": "External pedestrian push buttons.",
   "ports": [
    {
     "name": "requestOut",
     "port_type": "PedestrianRequestPort",
     "direction": "out",
     "items": [
      "PedestrianRequest"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "TramDetectionSource",
   "usage_name": "tramDetectionSource",
   "description": "External source of tram approach information.",
   "ports": [
    {
     "name": "approachOut",
     "port_type": "TramDetectionPort",
     "direction": "out",
     "items": [
      "TramApproachEvent"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SignalHead",
   "usage_name": "signalHeads",
   "description": "External signal heads (vehicle, pedestrian and tram) with their lamp drivers.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "SignalCommandPort",
     "direction": "in",
     "items": [
      "SignalCommand"
     ]
    },
    {
     "name": "stateOut",
     "port_type": "SignalFeedbackPort",
     "direction": "out",
     "items": [
      "SignalState"
     ]
    },
    {
     "name": "overrideIn",
     "port_type": "FlashingOverridePort",
     "direction": "in",
     "items": [
      "FlashingAmberCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "TrafficManagementCentre",
   "usage_name": "tmc",
   "description": "External Traffic Management Centre that receives reports and can command plan switches.",
   "ports": [
    {
     "name": "controllerLink",
     "port_type": "TmcLinkPort",
     "direction": "inout",
     "items": [
      "SignalPlanStatus",
      "DetectorCountSummary",
      "PlanSwitchCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "DetectorDataPort",
  "PedestrianRequestPort",
  "TramDetectionPort",
  "TramPriorityPort",
  "PlanSelectionPort",
  "SignalCommandPort",
  "SignalFeedbackPort",
  "FlashingOverridePort",
  "StatusReportPort",
  "TmcCommandPort",
  "TmcLinkPort"
 ],
 "interfaces": [
  "DetectorDataInterface",
  "PedestrianRequestInterface",
  "TramDetectionInterface",
  "TramPriorityInterface",
  "PlanSelectionInterface",
  "SignalCommandInterface",
  "SignalFeedbackInterface",
  "FlashingOverrideInterface",
  "StatusReportInterface",
  "TmcCommandInterface",
  "TmcLinkInterface"
 ],
 "connections": [
  {
   "name": "detectorsToPhaseController",
   "source": "vehicleDetectors.countOut",
   "target": "phaseController.detectorIn",
   "interface": "DetectorDataInterface",
   "description": "Vehicle counts used for adaptive green-time calculation (TS-01) and for reporting (TS-04)."
  },
  {
   "name": "detectorsToPlanManager",
   "source": "vehicleDetectors.countOut",
   "target": "signalPlanManager.detectorHealthIn",
   "interface": "DetectorDataInterface",
   "description": "Detector data used to detect failure of all detectors (TS-08)."
  },
  {
   "name": "pushButtonsToPhaseController",
   "source": "pushButtons.requestOut",
   "target": "phaseController.pedRequestIn",
   "interface": "PedestrianRequestInterface",
   "description": "Pedestrian requests (TS-02)."
  },
  {
   "name": "tramSourceToPriorityHandler",
   "source": "tramDetectionSource.approachOut",
   "target": "tramPriorityHandler.tramIn",
   "interface": "TramDetectionInterface",
   "description": "Tram approach events (TS-03)."
  },
  {
   "name": "priorityHandlerToPhaseController",
   "source": "tramPriorityHandler.priorityOut",
   "target": "phaseController.tramPriorityIn",
   "interface": "TramPriorityInterface",
   "description": "Request to extend or advance the tram green (TS-03)."
  },
  {
   "name": "planManagerToPhaseController",
   "source": "signalPlanManager.planOut",
   "target": "phaseController.planIn",
   "interface": "PlanSelectionInterface",
   "description": "Active plan or mode: adaptive or fixed-time (TS-05, TS-08)."
  },
  {
   "name": "phaseControllerToSignalHeads",
   "source": "phaseController.signalOut",
   "target": "signalHeads.commandIn",
   "interface": "SignalCommandInterface",
   "description": "Signal commands to the signal heads."
  },
  {
   "name": "signalHeadsToConflictMonitor",
   "source": "signalHeads.stateOut",
   "target": "conflictMonitor.signalStateIn",
   "interface": "SignalFeedbackInterface",
   "description": "Actual signal states monitored for conflicting greens (TS-06)."
  },
  {
   "name": "conflictMonitorToSignalHeads",
   "source": "conflictMonitor.flashingOut",
   "target": "signalHeads.overrideIn",
   "interface": "FlashingOverrideInterface",
   "description": "Flashing-amber override of all signals (TS-06)."
  },
  {
   "name": "phaseControllerToComms",
   "source": "phaseController.statusOut",
   "target": "tmcCommsUnit.statusIn",
   "interface": "StatusReportInterface",
   "description": "Plan status and detector counts for reporting (TS-04)."
  },
  {
   "name": "commsToPlanManager",
   "source": "tmcCommsUnit.commandOut",
   "target": "signalPlanManager.tmcCommandIn",
   "interface": "TmcCommandInterface",
   "description": "TMC command to switch to the fixed-time plan (TS-05)."
  },
  {
   "name": "commsToTmc",
   "source": "tmcCommsUnit.tmcLink",
   "target": "tmc.controllerLink",
   "interface": "TmcLinkInterface",
   "description": "Bidirectional link: status reports to the TMC and commands from the TMC."
  }
 ],
 "allocations": [
  {
   "requirement_id": "TS-01",
   "components": [
    "phaseController"
   ],
   "rationale": "Green-time adaptation to detector volumes is part of phase timing."
  },
  {
   "requirement_id": "TS-02",
   "components": [
    "phaseController"
   ],
   "rationale": "Pedestrian requests are scheduled into the next cycle by the phase logic."
  },
  {
   "requirement_id": "TS-03",
   "components": [
    "tramPriorityHandler"
   ],
   "rationale": "It detects tram approach and decides on extension or advancement. PhaseController only applies the request."
  },
  {
   "requirement_id": "TS-04",
   "components": [
    "tmcCommsUnit"
   ],
   "rationale": "It owns the periodic reporting to the TMC."
  },
  {
   "requirement_id": "TS-05",
   "components": [
    "signalPlanManager"
   ],
   "rationale": "It handles the TMC command and plan switching. TmcCommsUnit only relays the command."
  },
  {
   "requirement_id": "TS-06",
   "components": [
    "conflictMonitor"
   ],
   "rationale": "An independent monitor with a direct override path meets the 300 ms limit and keeps the safety function separate from the control logic."
  },
  {
   "requirement_id": "TS-07",
   "components": [
    "phaseController"
   ],
   "rationale": "Pedestrian green durations are computed there."
  },
  {
   "requirement_id": "TS-08",
   "components": [
    "signalPlanManager"
   ],
   "rationale": "It monitors detector availability and selects the fixed-time plan on total failure."
  },
  {
   "requirement_id": "TS-09",
   "components": [
    "signalController"
   ],
   "rationale": "The temperature range applies to the whole controller equipment."
  },
  {
   "requirement_id": "TS-10",
   "components": [
    "signalController"
   ],
   "rationale": "Standard compliance applies to the controller as a whole."
  }
 ],
 "verifications": [
  {
   "name": "adaptiveGreenTimeTest",
   "requirement_ids": [
    "TS-01"
   ],
   "method": "test",
   "description": "Simulate varying detector volumes and check that green times change accordingly."
  },
  {
   "name": "pedestrianServiceTest",
   "requirement_ids": [
    "TS-02"
   ],
   "method": "test",
   "description": "Press the push button at different points in the cycle and check that the pedestrian phase is served in the next cycle."
  },
  {
   "name": "tramPriorityTest",
   "requirement_ids": [
    "TS-03"
   ],
   "method": "test",
   "description": "Inject tram approach events at different phase positions and check green extension or advancement."
  },
  {
   "name": "tmcReportingTest",
   "requirement_ids": [
    "TS-04"
   ],
   "method": "test",
   "description": "Observe the TMC link and check that status and detector counts arrive every minute."
  },
  {
   "name": "remoteFixedTimeSwitchTest",
   "requirement_ids": [
    "TS-05"
   ],
   "method": "demonstration",
   "description": "Send a plan-switch command from a TMC simulator and show that the controller runs the fixed-time plan."
  },
  {
   "name": "conflictMonitorResponseTest",
   "requirement_ids": [
    "TS-06"
   ],
   "method": "test",
   "description": "Inject conflicting greens and measure the time to flashing amber on all signals, which must be 300 ms or less."
  },
  {
   "name": "pedestrianClearanceAnalysis",
   "requirement_ids": [
    "TS-07"
   ],
   "method": "analysis",
   "description": "Calculate pedestrian green durations from crossing lengths at 1.2 m/s and compare them with the configured values."
  },
  {
   "name": "detectorFailureFallbackTest",
   "requirement_ids": [
    "TS-08"
   ],
   "method": "test",
   "description": "Disable all detectors and check that the controller falls back to the fixed-time plan."
  },
  {
   "name": "environmentalChamberTest",
   "requirement_ids": [
    "TS-09"
   ],
   "method": "test",
   "description": "Run functional checks in a climate chamber from -25 °C to 60 °C."
  },
  {
   "name": "en12675ComplianceReview",
   "requirement_ids": [
    "TS-10"
   ],
   "method": "inspection",
   "description": "Review the design and test evidence against EN 12675, preferably by a certification body."
  }
 ],
 "assumptions": [
  "The 'controller' and 'system' in the requirements are treated as the same system of interest, SignalController, in TrafficSignalControlSystem.",
  "Vehicle detectors, push buttons, tram detection, signal heads and the TMC are external actors. Their physical sensing and actuation are out of scope.",
  "Tram approach information is supplied by an external tram detection source, because TS-03 does not say how trams are detected.",
  "The signal heads allow a flashing-amber override that acts independently of the normal signal commands. ConflictMonitor reads the actual signal states and uses this override path so that the 300 ms limit does not depend on PhaseController.",
  "ConflictMonitor is functionally independent of PhaseController, as is usual for safety functions. The independence level, SIL or equivalent, is not stated and is left to EN 12675.",
  "'Next signal cycle' (TS-02) is taken to mean the first cycle that starts after the button press, using the current cycle length of the active plan.",
  "Priority in TS-03 is bounded by safety minimum times, such as pedestrian clearance (TS-07), which PhaseController keeps. The requirements do not define precedence between tram priority and the other functions.",
  "The reporting interval of 1 minute (TS-04) is not verified in the source text. It is kept as a nominal attribute and should be confirmed with the stakeholder. Jitter tolerance is not specified.",
  "'All detectors fail' (TS-08) is detected by SignalPlanManager from missing or invalid detector data. The detection timeout is not specified.",
  "A TMC command to switch to the fixed-time plan (TS-05) is taken to apply until the TMC cancels it. A return-to-adaptive command is not required, so it is not modelled.",
  "The fixed-time plan is predefined and stored in the controller. Its content is outside this architecture.",
  "Pedestrian green durations are computed from crossing length configuration data at 1.2 m/s. Crossing lengths are site configuration and are not modelled as attributes.",
  "EN 12675 (TS-10) and the temperature range (TS-09) are allocated to the whole SignalController. Hardware, enclosure and power supply are not modelled as logical components because no requirement needs them.",
  "TmcCommsUnit uses a single bidirectional link to the TMC. The protocol and transport are not specified.",
  "[consistency] component phaseController has unknown parent SignalController",
  "[consistency] component signalPlanManager has unknown parent SignalController",
  "[consistency] component tramPriorityHandler has unknown parent SignalController",
  "[consistency] component conflictMonitor has unknown parent SignalController",
  "[consistency] component tmcCommsUnit has unknown parent SignalController"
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

