```json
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
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "complianceStandard", "type": "String", "value": "EN 12675", "unit": null, "source_requirement": "TS-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ControllerCabinet",
      "usage_name": "controllerCabinet",
      "description": "Enclosure and electronics housing for the controller equipment, rated for the specified ambient temperature range.",
      "parent": "adaptiveSignalController",
      "ports": [],
      "attributes": [
        {"name": "minOperatingTemperature", "type": "Real", "value": -25, "unit": "°C", "source_requirement": "TS-09"},
        {"name": "maxOperatingTemperature", "type": "Real", "value": 60, "unit": "°C", "source_requirement": "TS-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DetectorInterface",
      "usage_name": "detectorInterface",
      "description": "Acquires raw detector data, aggregates vehicle counts per approach, extracts tram approach requests, and monitors detector health so the supervisor can detect total detector failure.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "detectorIn", "port_type": "DetectorInputPort", "direction": "in", "items": ["DetectorCount", "DetectorStatus"]},
        {"name": "vehicleCounts", "port_type": "VehicleCountPort", "direction": "out", "items": ["VehicleCount"]},
        {"name": "detectorHealth", "port_type": "DetectorHealthPort", "direction": "out", "items": ["DetectorStatus"]},
        {"name": "tramRequest", "port_type": "TramPriorityPort", "direction": "out", "items": ["TramRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AdaptivePlanner",
      "usage_name": "adaptivePlanner",
      "description": "Computes the adaptive signal plan by adjusting green times to measured traffic volumes, incorporating pedestrian green requests and tram priority adjustments.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "vehicleCounts", "port_type": "VehicleCountPort", "direction": "in", "items": ["VehicleCount"]},
        {"name": "pedestrianRequest", "port_type": "PedestrianCallPort", "direction": "in", "items": ["PedestrianCall"]},
        {"name": "tramPriority", "port_type": "TramPriorityPort", "direction": "in", "items": ["TramRequest"]},
        {"name": "signalPlan", "port_type": "SignalPlanPort", "direction": "out", "items": ["SignalPlan"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PedestrianPhaseManager",
      "usage_name": "pedestrianPhaseManager",
      "description": "Latches pedestrian push-button calls, serves them in the next signal cycle, and computes pedestrian green times from crossing distance and the design walking speed.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "callIn", "port_type": "PedestrianCallPort", "direction": "in", "items": ["PedestrianCall"]},
        {"name": "pedestrianRequest", "port_type": "PedestrianCallPort", "direction": "out", "items": ["PedestrianCall"]}
      ],
      "attributes": [
        {"name": "pedestrianWalkingSpeed", "type": "Real", "value": 1.2, "unit": "m/s", "source_requirement": "TS-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TramPriorityManager",
      "usage_name": "tramPriorityManager",
      "description": "Evaluates approaching tram requests and produces green extension or advance requests for the adaptive planner.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "tramIn", "port_type": "TramPriorityPort", "direction": "in", "items": ["TramRequest"]},
        {"name": "tramPriority", "port_type": "TramPriorityPort", "direction": "out", "items": ["TramRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OperatingModeSupervisor",
      "usage_name": "operatingModeSupervisor",
      "description": "Selects the active plan source: the adaptive plan in normal operation, or the stored predefined fixed-time plan when commanded remotely by the TMC or when all vehicle detectors have failed.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "detectorHealth", "port_type": "DetectorHealthPort", "direction": "in", "items": ["DetectorStatus"]},
        {"name": "modeCommandIn", "port_type": "ModeCommandPort", "direction": "in", "items": ["OperatingMode"]},
        {"name": "adaptivePlanIn", "port_type": "SignalPlanPort", "direction": "in", "items": ["SignalPlan"]},
        {"name": "activePlan", "port_type": "SignalPlanPort", "direction": "out", "items": ["SignalPlan"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ConflictMonitor",
      "usage_name": "conflictMonitor",
      "description": "Independently monitors signal lamp states and detects conflicting green indications, raising a conflict alarm.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "lampFeedbackIn", "port_type": "LampCommandPort", "direction": "in", "items": ["LampState"]},
        {"name": "alarmOut", "port_type": "ConflictAlarmPort", "direction": "out", "items": ["ConflictAlarm"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SignalOutputDriver",
      "usage_name": "signalOutputDriver",
      "description": "Converts the active signal plan into lamp commands and switches all signals to flashing amber upon a conflict alarm.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "planIn", "port_type": "SignalPlanPort", "direction": "in", "items": ["SignalPlan"]},
        {"name": "alarmIn", "port_type": "ConflictAlarmPort", "direction": "in", "items": ["ConflictAlarm"]},
        {"name": "lampOut", "port_type": "LampCommandPort", "direction": "out", "items": ["LampState"]}
      ],
      "attributes": [
        {"name": "flashingAmberSwitchTime", "type": "DurationValue", "value": 300, "unit": "ms", "source_requirement": "TS-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TmcGateway",
      "usage_name": "tmcGateway",
      "description": "Sends plan status and detector counts to the TMC every minute and receives remote commands, including switching to the fixed-time plan.",
      "parent": "adaptiveSignalController",
      "ports": [
        {"name": "tmcLink", "port_type": "TmcLinkPort", "direction": "inout", "items": ["StatusReport", "RemoteCommand"]},
        {"name": "vehicleCounts", "port_type": "VehicleCountPort", "direction": "in", "items": ["VehicleCount"]},
        {"name": "modeCommand", "port_type": "ModeCommandPort", "direction": "out", "items": ["OperatingMode"]}
      ],
      "attributes": [
        {"name": "reportingInterval", "type": "DurationValue", "value": 1, "unit": "min", "source_requirement": "TS-04"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VehicleDetectors",
      "usage_name": "vehicleDetectors",
      "description": "External vehicle detector array providing vehicle counts, tram approach detection, and detector status.",
      "parent": null,
      "ports": [
        {"name": "detectorOut", "port_type": "DetectorInputPort", "direction": "out", "items": ["DetectorCount", "DetectorStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PedestrianPushButton",
      "usage_name": "pedestrianPushButton",
      "description": "External pedestrian push button providing crossing calls.",
      "parent": null,
      "ports": [
        {"name": "callOut", "port_type": "PedestrianCallPort", "direction": "out", "items": ["PedestrianCall"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "SignalHeads",
      "usage_name": "signalHeads",
      "description": "External signal heads and lamps driven by the controller and reporting lamp state feedback.",
      "parent": null,
      "ports": [
        {"name": "lampIn", "port_type": "LampCommandPort", "direction": "in", "items": ["LampState"]},
        {"name": "lampFeedback", "port_type": "LampCommandPort", "direction": "out", "items": ["LampState"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "TrafficManagementCentre",
      "usage_name": "trafficManagementCentre",
      "description": "External traffic management centre that receives status and counts and issues remote commands.",
      "parent": null,
      "ports": [
        {"name": "tmcLink", "port_type": "TmcLinkPort", "direction": "inout", "items": ["StatusReport", "RemoteCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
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
    {"name": "detectorFeed", "source": "vehicleDetectors.detectorOut", "target": "detectorInterface.detectorIn", "interface": null, "description": "Raw detector counts and status from the vehicle detector array to the detector interface."},
    {"name": "vehicleCountFeed", "source": "detectorInterface.vehicleCounts", "target": "adaptivePlanner.vehicleCounts", "interface": null, "description": "Aggregated vehicle volumes used for adaptive green time calculation."},
    {"name": "countsToTmc", "source": "detectorInterface.vehicleCounts", "target": "tmcGateway.vehicleCounts", "interface": null, "description": "Detector counts forwarded to the TMC gateway for periodic reporting."},
    {"name": "detectorHealthFeed", "source": "detectorInterface.detectorHealth", "target": "operatingModeSupervisor.detectorHealth", "interface": null, "description": "Detector health status used to detect total detector failure."},
    {"name": "tramRequestFeed", "source": "detectorInterface.tramRequest", "target": "tramPriorityManager.tramIn", "interface": null, "description": "Approaching tram detections forwarded for priority evaluation."},
    {"name": "tramPriorityFeed", "source": "tramPriorityManager.tramPriority", "target": "adaptivePlanner.tramPriority", "interface": null, "description": "Tram green extension or advance requests applied in plan generation."},
    {"name": "pedestrianCallFeed", "source": "pedestrianPushButton.callOut", "target": "pedestrianPhaseManager.callIn", "interface": null, "description": "Pedestrian push-button call signal."},
    {"name": "pedestrianRequestFeed", "source": "pedestrianPhaseManager.pedestrianRequest", "target": "adaptivePlanner.pedestrianRequest", "interface": null, "description": "Latched pedestrian calls with computed pedestrian green times for the next cycle."},
    {"name": "adaptivePlanFeed", "source": "adaptivePlanner.signalPlan", "target": "operatingModeSupervisor.adaptivePlanIn", "interface": null, "description": "Adaptive signal plan offered to the mode supervisor."},
    {"name": "activePlanFeed", "source": "operatingModeSupervisor.activePlan", "target": "signalOutputDriver.planIn", "interface": null, "description": "Active plan (adaptive or fixed-time) passed to the signal output driver."},
    {"name": "lampCommandFeed", "source": "signalOutputDriver.lampOut", "target": "signalHeads.lampIn", "interface": null, "description": "Lamp commands sent to the signal heads."},
    {"name": "lampFeedbackFeed", "source": "signalHeads.lampFeedback", "target": "conflictMonitor.lampFeedbackIn", "interface": null, "description": "Lamp state feedback observed by the conflict monitor."},
    {"name": "conflictAlarmFeed", "source": "conflictMonitor.alarmOut", "target": "signalOutputDriver.alarmIn", "interface": null, "description": "Conflict alarm that triggers switching to flashing amber."},
    {"name": "tmcLinkFeed", "source": "tmcGateway.tmcLink", "target": "trafficManagementCentre.tmcLink", "interface": null, "description": "Bidirectional link for status reports and remote commands with the TMC."},
    {"name": "remoteModeFeed", "source": "tmcGateway.modeCommand", "target": "operatingModeSupervisor.modeCommandIn", "interface": null, "description": "Remote TMC command to switch to the fixed-time plan, forwarded to the mode supervisor."}
  ],
  "allocations": [
    {"requirement_id": "TS-01", "components": ["adaptivePlanner"], "rationale": "Green time computation from measured volumes is the core function of the adaptive planner."},
    {"requirement_id": "TS-02", "components": ["pedestrianPhaseManager"], "rationale": "Pedestrian call latching and next-cycle service are handled by the pedestrian phase manager."},
    {"requirement_id": "TS-03", "components": ["tramPriorityManager"], "rationale": "Tram detection evaluation and green extension or advance requests are handled by the tram priority manager."},
    {"requirement_id": "TS-04", "components": ["tmcGateway"], "rationale": "Periodic one-minute reporting of plan status and detector counts is the responsibility of the TMC gateway."},
    {"requirement_id": "TS-05", "components": ["tmcGateway", "operatingModeSupervisor"], "rationale": "The gateway receives the remote switch command and the mode supervisor executes the switch to the fixed-time plan; both are genuinely involved."},
    {"requirement_id": "TS-06", "components": ["conflictMonitor", "signalOutputDriver"], "rationale": "The conflict monitor detects conflicting greens and the signal output driver performs the switch to flashing amber within 300 ms."},
    {"requirement_id": "TS-07", "components": ["pedestrianPhaseManager"], "rationale": "Pedestrian green time computation based on the 1.2 m/s design walking speed is handled by the pedestrian phase manager."},
    {"requirement_id": "TS-08", "components": ["operatingModeSupervisor"], "rationale": "The mode supervisor monitors detector health and selects the fixed-time plan when all detectors fail."},
    {"requirement_id": "TS-09", "components": ["controllerCabinet"], "rationale": "The environmental operating range is a property of the enclosure and its equipment."},
    {"requirement_id": "TS-10", "components": ["adaptiveSignalController"], "rationale": "EN 12675 compliance is a system-wide property of the controller and is allocated to the root."}
  ],
  "verifications": [
    {"name": "verifyAdaptiveGreenAdaptation", "requirement_ids": ["TS-01"], "method": "test", "description": "Simulate varying approach volumes on the detector inputs and verify that green splits change in the expected direction and magnitude."},
    {"name": "verifyPedestrianNextCycleService", "requirement_ids": ["TS-02"], "method": "test", "description": "Press the pedestrian button at varying points within a cycle and verify the pedestrian green is served in the immediately following cycle."},
    {"name": "verifyTramPriorityResponse", "requirement_ids": ["TS-03"], "method": "demonstration", "description": "Present approaching tram detections in a test rig and verify that the tram phase is extended or advanced as required."},
    {"name": "verifyTmcOneMinuteReporting", "requirement_ids": ["TS-04"], "method": "test", "description": "Monitor the TMC link over an extended period and verify that status and detector count reports arrive at one-minute intervals with plan status and counts included."},
    {"name": "verifyRemoteFixedTimeSwitch", "requirement_ids": ["TS-05"], "method": "test", "description": "Issue a remote fixed-time plan command from a TMC simulator and verify the controller switches to and runs the predefined plan."},
    {"name": "verifyFlashingAmberSwitchTime", "requirement_ids": ["TS-06"], "method": "test", "description": "Inject conflicting green indications on a hardware-in-the-loop rig and measure the time to flashing amber, verifying it is 300 ms or less."},
    {"name": "verifyPedestrianGreenTimeBasis", "requirement_ids": ["TS-07"], "method": "analysis", "description": "Verify by calculation that each configured pedestrian green is at least the crossing length divided by 1.2 m/s, plus any required clearance, for every crossing."},
    {"name": "verifyDetectorFailureFallback", "requirement_ids": ["TS-08"], "method": "test", "description": "Disconnect or fail all vehicle detector inputs and verify the controller falls back to the predefined fixed-time plan."},
    {"name": "verifyEnvironmentalOperatingRange", "requirement_ids": ["TS-09"], "method": "test", "description": "Operate the controller in an environmental chamber at -25 °C and 60 °C and verify correct functional operation at both limits."},
    {"name": "verifyEn12675Compliance", "requirement_ids": ["TS-10"], "method": "inspection", "description": "Review the functional safety documentation, hazard analysis, and certification evidence against the EN 12675 requirements."}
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
    "The root component carries no ports; all external interactions occur at the sub-component level through the external actor components."
  ]
}
```