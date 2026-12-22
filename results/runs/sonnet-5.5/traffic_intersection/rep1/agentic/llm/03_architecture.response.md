```json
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
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "minOperatingTemperature", "type": "Real", "value": "-25", "unit": "°C", "source_requirement": "TS-09"},
        {"name": "maxOperatingTemperature", "type": "Real", "value": "60", "unit": "°C", "source_requirement": "TS-09"},
        {"name": "complianceStandard", "type": "String", "value": "EN 12675", "unit": null, "source_requirement": "TS-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PhaseController",
      "usage_name": "phaseController",
      "description": "Computes signal phases and green times. It adapts green times to measured traffic volumes, serves pedestrian requests in the next cycle, sizes pedestrian green for the design walking speed, and applies tram priority by extending or advancing the tram green. It follows the plan selected by SignalPlanManager and reports status and counts.",
      "parent": "SignalController",
      "ports": [
        {"name": "detectorIn", "port_type": "DetectorDataPort", "direction": "in", "items": ["VehicleCount"]},
        {"name": "pedRequestIn", "port_type": "PedestrianRequestPort", "direction": "in", "items": ["PedestrianRequest"]},
        {"name": "tramPriorityIn", "port_type": "TramPriorityPort", "direction": "in", "items": ["TramPriorityRequest"]},
        {"name": "planIn", "port_type": "PlanSelectionPort", "direction": "in", "items": ["ActivePlanSelection"]},
        {"name": "signalOut", "port_type": "SignalCommandPort", "direction": "out", "items": ["SignalCommand"]},
        {"name": "statusOut", "port_type": "StatusReportPort", "direction": "out", "items": ["SignalPlanStatus", "DetectorCountSummary"]}
      ],
      "attributes": [
        {"name": "designWalkingSpeed", "type": "Real", "value": "1.2", "unit": "m/s", "source_requirement": "TS-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SignalPlanManager",
      "usage_name": "signalPlanManager",
      "description": "Selects the active control mode (adaptive or predefined fixed-time plan). It switches to fixed-time on a TMC command and falls back automatically when all detectors have failed.",
      "parent": "SignalController",
      "ports": [
        {"name": "detectorHealthIn", "port_type": "DetectorDataPort", "direction": "in", "items": ["VehicleCount"]},
        {"name": "tmcCommandIn", "port_type": "TmcCommandPort", "direction": "in", "items": ["PlanSwitchCommand"]},
        {"name": "planOut", "port_type": "PlanSelectionPort", "direction": "out", "items": ["ActivePlanSelection"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TramPriorityHandler",
      "usage_name": "tramPriorityHandler",
      "description": "Evaluates tram approach information and issues a request to extend or advance the tram green phase.",
      "parent": "SignalController",
      "ports": [
        {"name": "tramIn", "port_type": "TramDetectionPort", "direction": "in", "items": ["TramApproachEvent"]},
        {"name": "priorityOut", "port_type": "TramPriorityPort", "direction": "out", "items": ["TramPriorityRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ConflictMonitor",
      "usage_name": "conflictMonitor",
      "description": "Independent safety monitor. It observes the signal outputs and forces all signals to flashing amber within the time limit when conflicting greens are detected.",
      "parent": "SignalController",
      "ports": [
        {"name": "signalStateIn", "port_type": "SignalFeedbackPort", "direction": "in", "items": ["SignalState"]},
        {"name": "flashingOut", "port_type": "FlashingOverridePort", "direction": "out", "items": ["FlashingAmberCommand"]}
      ],
      "attributes": [
        {"name": "maxSwitchToFlashingAmberTime", "type": "DurationValue", "value": "300", "unit": "ms", "source_requirement": "TS-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TmcCommsUnit",
      "usage_name": "tmcCommsUnit",
      "description": "Communication gateway to the TMC. It sends signal plan status and detector counts periodically and forwards TMC plan-switch commands to SignalPlanManager.",
      "parent": "SignalController",
      "ports": [
        {"name": "statusIn", "port_type": "StatusReportPort", "direction": "in", "items": ["SignalPlanStatus", "DetectorCountSummary"]},
        {"name": "commandOut", "port_type": "TmcCommandPort", "direction": "out", "items": ["PlanSwitchCommand"]},
        {"name": "tmcLink", "port_type": "TmcLinkPort", "direction": "inout", "items": ["SignalPlanStatus", "DetectorCountSummary", "PlanSwitchCommand"]}
      ],
      "attributes": [
        {"name": "reportingInterval", "type": "DurationValue", "value": "1", "unit": "minute", "source_requirement": "TS-04"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VehicleDetector",
      "usage_name": "vehicleDetectors",
      "description": "External vehicle detectors that measure traffic volumes.",
      "parent": null,
      "ports": [
        {"name": "countOut", "port_type": "DetectorDataPort", "direction": "out", "items": ["VehicleCount"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    },
    {
      "name": "PedestrianPushButton",
      "usage_name": "pushButtons",
      "description": "External pedestrian push buttons.",
      "parent": null,
      "ports": [
        {"name": "requestOut", "port_type": "PedestrianRequestPort", "direction": "out", "items": ["PedestrianRequest"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    },
    {
      "name": "TramDetectionSource",
      "usage_name": "tramDetectionSource",
      "description": "External source of tram approach information.",
      "parent": null,
      "ports": [
        {"name": "approachOut", "port_type": "TramDetectionPort", "direction": "out", "items": ["TramApproachEvent"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "SignalHead",
      "usage_name": "signalHeads",
      "description": "External signal heads (vehicle, pedestrian and tram) with their lamp drivers.",
      "parent": null,
      "ports": [
        {"name": "commandIn", "port_type": "SignalCommandPort", "direction": "in", "items": ["SignalCommand"]},
        {"name": "stateOut", "port_type": "SignalFeedbackPort", "direction": "out", "items": ["SignalState"]},
        {"name": "overrideIn", "port_type": "FlashingOverridePort", "direction": "in", "items": ["FlashingAmberCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    },
    {
      "name": "TrafficManagementCentre",
      "usage_name": "tmc",
      "description": "External Traffic Management Centre that receives reports and can command plan switches.",
      "parent": null,
      "ports": [
        {"name": "controllerLink", "port_type": "TmcLinkPort", "direction": "inout", "items": ["SignalPlanStatus", "DetectorCountSummary", "PlanSwitchCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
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
    {"name": "detectorsToPhaseController", "source": "vehicleDetectors.countOut", "target": "phaseController.detectorIn", "interface": "DetectorDataInterface", "description": "Vehicle counts used for adaptive green-time calculation (TS-01) and for reporting (TS-04)."},
    {"name": "detectorsToPlanManager", "source": "vehicleDetectors.countOut", "target": "signalPlanManager.detectorHealthIn", "interface": "DetectorDataInterface", "description": "Detector data used to detect failure of all detectors (TS-08)."},
    {"name": "pushButtonsToPhaseController", "source": "pushButtons.requestOut", "target": "phaseController.pedRequestIn", "interface": "PedestrianRequestInterface", "description": "Pedestrian requests (TS-02)."},
    {"name": "tramSourceToPriorityHandler", "source": "tramDetectionSource.approachOut", "target": "tramPriorityHandler.tramIn", "interface": "TramDetectionInterface", "description": "Tram approach events (TS-03)."},
    {"name": "priorityHandlerToPhaseController", "source": "tramPriorityHandler.priorityOut", "target": "phaseController.tramPriorityIn", "interface": "TramPriorityInterface", "description": "Request to extend or advance the tram green (TS-03)."},
    {"name": "planManagerToPhaseController", "source": "signalPlanManager.planOut", "target": "phaseController.planIn", "interface": "PlanSelectionInterface", "description": "Active plan or mode: adaptive or fixed-time (TS-05, TS-08)."},
    {"name": "phaseControllerToSignalHeads", "source": "phaseController.signalOut", "target": "signalHeads.commandIn", "interface": "SignalCommandInterface", "description": "Signal commands to the signal heads."},
    {"name": "signalHeadsToConflictMonitor", "source": "signalHeads.stateOut", "target": "conflictMonitor.signalStateIn", "interface": "SignalFeedbackInterface", "description": "Actual signal states monitored for conflicting greens (TS-06)."},
    {"name": "conflictMonitorToSignalHeads", "source": "conflictMonitor.flashingOut", "target": "signalHeads.overrideIn", "interface": "FlashingOverrideInterface", "description": "Flashing-amber override of all signals (TS-06)."},
    {"name": "phaseControllerToComms", "source": "phaseController.statusOut", "target": "tmcCommsUnit.statusIn", "interface": "StatusReportInterface", "description": "Plan status and detector counts for reporting (TS-04)."},
    {"name": "commsToPlanManager", "source": "tmcCommsUnit.commandOut", "target": "signalPlanManager.tmcCommandIn", "interface": "TmcCommandInterface", "description": "TMC command to switch to the fixed-time plan (TS-05)."},
    {"name": "commsToTmc", "source": "tmcCommsUnit.tmcLink", "target": "tmc.controllerLink", "interface": "TmcLinkInterface", "description": "Bidirectional link: status reports to the TMC and commands from the TMC."}
  ],
  "allocations": [
    {"requirement_id": "TS-01", "components": ["phaseController"], "rationale": "Green-time adaptation to detector volumes is part of phase timing."},
    {"requirement_id": "TS-02", "components": ["phaseController"], "rationale": "Pedestrian requests are scheduled into the next cycle by the phase logic."},
    {"requirement_id": "TS-03", "components": ["tramPriorityHandler"], "rationale": "It detects tram approach and decides on extension or advancement. PhaseController only applies the request."},
    {"requirement_id": "TS-04", "components": ["tmcCommsUnit"], "rationale": "It owns the periodic reporting to the TMC."},
    {"requirement_id": "TS-05", "components": ["signalPlanManager"], "rationale": "It handles the TMC command and plan switching. TmcCommsUnit only relays the command."},
    {"requirement_id": "TS-06", "components": ["conflictMonitor"], "rationale": "An independent monitor with a direct override path meets the 300 ms limit and keeps the safety function separate from the control logic."},
    {"requirement_id": "TS-07", "components": ["phaseController"], "rationale": "Pedestrian green durations are computed there."},
    {"requirement_id": "TS-08", "components": ["signalPlanManager"], "rationale": "It monitors detector availability and selects the fixed-time plan on total failure."},
    {"requirement_id": "TS-09", "components": ["signalController"], "rationale": "The temperature range applies to the whole controller equipment."},
    {"requirement_id": "TS-10", "components": ["signalController"], "rationale": "Standard compliance applies to the controller as a whole."}
  ],
  "verifications": [
    {"name": "adaptiveGreenTimeTest", "requirement_ids": ["TS-01"], "method": "test", "description": "Simulate varying detector volumes and check that green times change accordingly."},
    {"name": "pedestrianServiceTest", "requirement_ids": ["TS-02"], "method": "test", "description": "Press the push button at different points in the cycle and check that the pedestrian phase is served in the next cycle."},
    {"name": "tramPriorityTest", "requirement_ids": ["TS-03"], "method": "test", "description": "Inject tram approach events at different phase positions and check green extension or advancement."},
    {"name": "tmcReportingTest", "requirement_ids": ["TS-04"], "method": "test", "description": "Observe the TMC link and check that status and detector counts arrive every minute."},
    {"name": "remoteFixedTimeSwitchTest", "requirement_ids": ["TS-05"], "method": "demonstration", "description": "Send a plan-switch command from a TMC simulator and show that the controller runs the fixed-time plan."},
    {"name": "conflictMonitorResponseTest", "requirement_ids": ["TS-06"], "method": "test", "description": "Inject conflicting greens and measure the time to flashing amber on all signals, which must be 300 ms or less."},
    {"name": "pedestrianClearanceAnalysis", "requirement_ids": ["TS-07"], "method": "analysis", "description": "Calculate pedestrian green durations from crossing lengths at 1.2 m/s and compare them with the configured values."},
    {"name": "detectorFailureFallbackTest", "requirement_ids": ["TS-08"], "method": "test", "description": "Disable all detectors and check that the controller falls back to the fixed-time plan."},
    {"name": "environmentalChamberTest", "requirement_ids": ["TS-09"], "method": "test", "description": "Run functional checks in a climate chamber from -25 °C to 60 °C."},
    {"name": "en12675ComplianceReview", "requirement_ids": ["TS-10"], "method": "inspection", "description": "Review the design and test evidence against EN 12675, preferably by a certification body."}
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
    "TmcCommsUnit uses a single bidirectional link to the TMC. The protocol and transport are not specified."
  ]
}
```