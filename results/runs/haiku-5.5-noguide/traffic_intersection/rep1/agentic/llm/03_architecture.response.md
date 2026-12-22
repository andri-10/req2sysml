```json
{
  "system_name": "AdaptiveTrafficSignalController",
  "description": "The AdaptiveTrafficSignalController is a roadside traffic signal controller cabinet that runs an adaptive signal plan from vehicle detector volumes, serves pedestrian calls in the next cycle, gives approaching trams priority, and sends status and detector counts to an external Traffic Management Centre (TMC) every minute. It accepts remote switching to a predefined fixed-time plan and falls back to that plan when all vehicle detectors fail. An independent conflict monitor forces flashing amber within 300 ms of detecting conflicting greens. The equipment operates between -25 °C and 60 °C and is designed to EN 12675 functional-safety requirements.",
  "boundary": [
    "Inside: the controller cabinet and its logical functions (vehicle detector interface, pedestrian call handling, tram priority handling, phase sequencing, control mode management, TMC communication gateway, conflict monitor).",
    "Outside: vehicle detectors, pedestrian push buttons, tram detectors, signal heads (lamps), and the external Traffic Management Centre.",
    "Outside: physical signal lamps, detector hardware internals, and the TMC's own software and operator functions.",
    "Boundary crossing: detector data, pedestrian calls, tram detections, lamp drive outputs, and the TMC link (status, counts, and fixed-time commands)."
  ],
  "components": [
    {
      "name": "TrafficSignalController",
      "usage_name": "trafficSignalController",
      "description": "Top-level controller equipment. Realises the equipment-wide environmental operating range.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "operatingTemperatureMin", "type": "Real", "value": -25, "unit": "°C", "source_requirement": "TS-09"},
        {"name": "operatingTemperatureMax", "type": "Real", "value": 60, "unit": "°C", "source_requirement": "TS-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VehicleDetectorInterface",
      "usage_name": "vehicleDetectorInterface",
      "description": "Receives raw detector counts, converts them to traffic volumes, forwards counts to the TMC gateway, and detects when all vehicle detectors have failed.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "detectorIn", "port_type": "VehicleDetectorPort", "direction": "in", "items": ["DetectorCount"]},
        {"name": "volumeOut", "port_type": "TrafficVolumePort", "direction": "out", "items": ["TrafficVolume"]},
        {"name": "countOut", "port_type": "VehicleDetectorPort", "direction": "out", "items": ["DetectorCount"]},
        {"name": "failureOut", "port_type": "DetectorFailurePort", "direction": "out", "items": ["DetectorFailureStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PedestrianCallHandler",
      "usage_name": "pedestrianCallHandler",
      "description": "Latches pedestrian push-button presses until they are served in the next signal cycle.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "buttonIn", "port_type": "PedestrianButtonPort", "direction": "in", "items": ["PedestrianCall"]},
        {"name": "callOut", "port_type": "PedestrianCallPort", "direction": "out", "items": ["PedestrianCall"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TramPriorityHandler",
      "usage_name": "tramPriorityHandler",
      "description": "Converts approaching-tram detections into priority requests for the phase sequencer.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "tramIn", "port_type": "TramDetectionPort", "direction": "in", "items": ["TramApproach"]},
        {"name": "priorityOut", "port_type": "PriorityRequestPort", "direction": "out", "items": ["PriorityRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PhaseSequencer",
      "usage_name": "phaseSequencer",
      "description": "Computes and outputs signal states. Adapts green times to traffic volumes, serves pedestrian calls, applies tram priority extensions or advances, sets pedestrian green times from the crossing walking speed, and reports plan status.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "volumeIn", "port_type": "TrafficVolumePort", "direction": "in", "items": ["TrafficVolume"]},
        {"name": "pedCallIn", "port_type": "PedestrianCallPort", "direction": "in", "items": ["PedestrianCall"]},
        {"name": "priorityIn", "port_type": "PriorityRequestPort", "direction": "in", "items": ["PriorityRequest"]},
        {"name": "planIn", "port_type": "ControlModePort", "direction": "in", "items": ["SignalPlan"]},
        {"name": "signalOut", "port_type": "SignalOutputPort", "direction": "out", "items": ["SignalState"]},
        {"name": "statusOut", "port_type": "SignalStatusPort", "direction": "out", "items": ["SignalPlanStatus"]}
      ],
      "attributes": [
        {"name": "pedestrianWalkingSpeed", "type": "Real", "value": 1.2, "unit": "m/s", "source_requirement": "TS-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ControlModeManager",
      "usage_name": "controlModeManager",
      "description": "Selects between adaptive control and the predefined fixed-time plan. Switches on a remote TMC command and on total vehicle detector failure.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "tmcCommandIn", "port_type": "FixedTimePlanPort", "direction": "in", "items": ["FixedTimePlanCommand"]},
        {"name": "failureIn", "port_type": "DetectorFailurePort", "direction": "in", "items": ["DetectorFailureStatus"]},
        {"name": "planOut", "port_type": "ControlModePort", "direction": "out", "items": ["SignalPlan"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TmcCommunicationGateway",
      "usage_name": "tmcCommunicationGateway",
      "description": "Sends signal plan status and detector counts to the TMC every minute and receives remote fixed-time plan commands.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "tmcLink", "port_type": "TmcLinkPort", "direction": "inout", "items": ["SignalPlanStatus", "FixedTimePlanCommand", "DetectorCount"]},
        {"name": "statusIn", "port_type": "SignalStatusPort", "direction": "in", "items": ["SignalPlanStatus"]},
        {"name": "countIn", "port_type": "VehicleDetectorPort", "direction": "in", "items": ["DetectorCount"]},
        {"name": "commandOut", "port_type": "FixedTimePlanPort", "direction": "out", "items": ["FixedTimePlanCommand"]}
      ],
      "attributes": [
        {"name": "reportingInterval", "type": "DurationValue", "value": 1, "unit": "minute", "source_requirement": "TS-04"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ConflictMonitor",
      "usage_name": "conflictMonitor",
      "description": "Independent safety monitor. Checks the output signal states for conflicting greens and forces all signals to flashing amber within 300 ms. Realises the EN 12675 functional-safety function.",
      "parent": "trafficSignalController",
      "ports": [
        {"name": "signalIn", "port_type": "SignalOutputPort", "direction": "in", "items": ["SignalState"]},
        {"name": "lampOut", "port_type": "SignalHeadPort", "direction": "out", "items": ["SignalState", "FlashingAmberCommand"]}
      ],
      "attributes": [
        {"name": "conflictResponseTime", "type": "DurationValue", "value": 300, "unit": "ms", "source_requirement": "TS-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TrafficManagementCentre",
      "usage_name": "trafficManagementCentre",
      "description": "External TMC that receives status and counts and can remotely command fixed-time plans.",
      "parent": null,
      "ports": [
        {"name": "tmcLink", "port_type": "TmcLinkPort", "direction": "inout", "items": ["SignalPlanStatus", "FixedTimePlanCommand", "DetectorCount"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "VehicleDetectors",
      "usage_name": "vehicleDetectors",
      "description": "External vehicle detectors that provide raw counts.",
      "parent": null,
      "ports": [
        {"name": "detectorOut", "port_type": "VehicleDetectorPort", "direction": "out", "items": ["DetectorCount"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PedestrianPushButton",
      "usage_name": "pedestrianPushButton",
      "description": "External pedestrian push button that signals a crossing request.",
      "parent": null,
      "ports": [
        {"name": "buttonOut", "port_type": "PedestrianButtonPort", "direction": "out", "items": ["PedestrianCall"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "TramDetector",
      "usage_name": "tramDetector",
      "description": "External tram detection that indicates an approaching tram.",
      "parent": null,
      "ports": [
        {"name": "tramOut", "port_type": "TramDetectionPort", "direction": "out", "items": ["TramApproach"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "SignalHeads",
      "usage_name": "signalHeads",
      "description": "External signal lamps driven by the controller.",
      "parent": null,
      "ports": [
        {"name": "lampIn", "port_type": "SignalHeadPort", "direction": "in", "items": ["SignalState", "FlashingAmberCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "VehicleDetectorPort",
    "TrafficVolumePort",
    "DetectorFailurePort",
    "PedestrianButtonPort",
    "PedestrianCallPort",
    "TramDetectionPort",
    "PriorityRequestPort",
    "ControlModePort",
    "SignalStatusPort",
    "SignalOutputPort",
    "SignalHeadPort",
    "TmcLinkPort",
    "FixedTimePlanPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "detectorFeed", "source": "vehicleDetectors.detectorOut", "target": "vehicleDetectorInterface.detectorIn", "interface": null, "description": "Raw detector counts into the controller."},
    {"name": "trafficVolumeFeed", "source": "vehicleDetectorInterface.volumeOut", "target": "phaseSequencer.volumeIn", "interface": null, "description": "Traffic volumes used to adapt green times."},
    {"name": "detectorCountReport", "source": "vehicleDetectorInterface.countOut", "target": "tmcCommunicationGateway.countIn", "interface": null, "description": "Detector counts reported to the TMC."},
    {"name": "detectorFailureFeed", "source": "vehicleDetectorInterface.failureOut", "target": "controlModeManager.failureIn", "interface": null, "description": "Total detector failure status for fallback."},
    {"name": "pedestrianButtonFeed", "source": "pedestrianPushButton.buttonOut", "target": "pedestrianCallHandler.buttonIn", "interface": null, "description": "Pedestrian push-button presses."},
    {"name": "pedestrianCallFeed", "source": "pedestrianCallHandler.callOut", "target": "phaseSequencer.pedCallIn", "interface": null, "description": "Latched pedestrian calls for the next cycle."},
    {"name": "tramDetectionFeed", "source": "tramDetector.tramOut", "target": "tramPriorityHandler.tramIn", "interface": null, "description": "Approaching tram detections."},
    {"name": "priorityRequestFeed", "source": "tramPriorityHandler.priorityOut", "target": "phaseSequencer.priorityIn", "interface": null, "description": "Tram priority requests for green extension or advance."},
    {"name": "controlPlanFeed", "source": "controlModeManager.planOut", "target": "phaseSequencer.planIn", "interface": null, "description": "Active control plan (adaptive or fixed-time)."},
    {"name": "signalStatusReport", "source": "phaseSequencer.statusOut", "target": "tmcCommunicationGateway.statusIn", "interface": null, "description": "Signal plan status reported to the TMC."},
    {"name": "signalOutputFeed", "source": "phaseSequencer.signalOut", "target": "conflictMonitor.signalIn", "interface": null, "description": "Computed signal states passed to the conflict monitor."},
    {"name": "lampDrive", "source": "conflictMonitor.lampOut", "target": "signalHeads.lampIn", "interface": null, "description": "Monitored signal states or forced flashing amber to lamps."},
    {"name": "tmcLinkConnection", "source": "trafficManagementCentre.tmcLink", "target": "tmcCommunicationGateway.tmcLink", "interface": null, "description": "Bidirectional TMC communication link."},
    {"name": "fixedTimeCommand", "source": "tmcCommunicationGateway.commandOut", "target": "controlModeManager.tmcCommandIn", "interface": null, "description": "Remote fixed-time plan switch command from the TMC."}
  ],
  "allocations": [
    {"requirement_id": "TS-01", "components": ["phaseSequencer"], "rationale": "Green-time adaptation is a sequencing function that consumes traffic volumes; the detector interface only supplies the data."},
    {"requirement_id": "TS-02", "components": ["pedestrianCallHandler", "phaseSequencer"], "rationale": "Shared: the call handler latches the press and the phase sequencer serves it in the next cycle."},
    {"requirement_id": "TS-03", "components": ["tramPriorityHandler", "phaseSequencer"], "rationale": "Shared: the tram handler produces priority requests and the phase sequencer applies the green extension or advance."},
    {"requirement_id": "TS-04", "components": ["tmcCommunicationGateway"], "rationale": "The gateway owns the TMC link and the one-minute reporting interval."},
    {"requirement_id": "TS-05", "components": ["tmcCommunicationGateway", "controlModeManager"], "rationale": "Shared: the gateway receives the remote command and the control mode manager switches to the fixed-time plan."},
    {"requirement_id": "TS-06", "components": ["conflictMonitor"], "rationale": "The independent conflict monitor detects conflicting greens and forces flashing amber within 300 ms."},
    {"requirement_id": "TS-07", "components": ["phaseSequencer"], "rationale": "Pedestrian green duration is computed by the phase sequencer from the 1.2 m/s walking speed."},
    {"requirement_id": "TS-08", "components": ["vehicleDetectorInterface", "controlModeManager"], "rationale": "Shared: the detector interface detects total detector failure and the control mode manager falls back to the fixed-time plan."},
    {"requirement_id": "TS-09", "components": ["trafficSignalController"], "rationale": "The environmental operating range applies to the whole equipment."},
    {"requirement_id": "TS-10", "components": ["conflictMonitor"], "rationale": "The conflict monitor is the safety function that EN 12675 compliance is realised through."}
  ],
  "verifications": [
    {"name": "verifyAdaptiveGreenTimes", "requirement_ids": ["TS-01"], "method": "test", "description": "Simulate varying detector volumes and check that green times change in response."},
    {"name": "verifyPedestrianNextCycle", "requirement_ids": ["TS-02"], "method": "test", "description": "Press the pedestrian button in a cycle and confirm the pedestrian phase is served in the next cycle."},
    {"name": "verifyTramPriority", "requirement_ids": ["TS-03"], "method": "test", "description": "Inject a tram approach and check that the green is extended or advanced for the tram phase."},
    {"name": "verifyTmcReportingInterval", "requirement_ids": ["TS-04"], "method": "test", "description": "Monitor the TMC link over a long run and check that status and detector counts arrive every 1 minute."},
    {"name": "verifyRemoteFixedTimeSwitch", "requirement_ids": ["TS-05"], "method": "demonstration", "description": "Send a fixed-time plan command from a TMC test client and confirm the controller switches plans."},
    {"name": "verifyFlashingAmberResponse", "requirement_ids": ["TS-06"], "method": "test", "description": "Inject conflicting green signals and measure the time to flashing amber; it must be 300 ms or less."},
    {"name": "verifyPedestrianGreenDuration", "requirement_ids": ["TS-07"], "method": "analysis", "description": "Check that pedestrian green = crossing distance / 1.2 m/s for all crossings, including the minimum green setting."},
    {"name": "verifyDetectorFailureFallback", "requirement_ids": ["TS-08"], "method": "test", "description": "Fail all vehicle detector inputs and confirm the controller falls back to the fixed-time plan."},
    {"name": "verifyEnvironmentalRange", "requirement_ids": ["TS-09"], "method": "test", "description": "Operate the equipment in a climatic chamber at -25 °C and 60 °C and confirm correct function."},
    {"name": "verifyEn12675Compliance", "requirement_ids": ["TS-10"], "method": "inspection", "description": "Audit the functional-safety evidence (hazard analysis, safety function design, and test records) against EN 12675."}
  ],
  "assumptions": [
    "Signal heads (lamps) and their drivers are external to the system; the conflict monitor drives them through a single lamp output.",
    "Tram detection is performed by an external tram detector; the detection technology is not specified.",
    "Pedestrian push buttons are external; button debounce and hardware are not modelled.",
    "The fixed-time plan content is predefined and stored in the control mode manager; the plan data structure is not specified.",
    "Total vehicle detector failure is detected by the vehicle detector interface; partial detector failure handling is not specified and is assumed to remain adaptive.",
    "Conflicting green detection is performed by the conflict monitor on the outgoing signal states; the detection algorithm is not specified.",
    "Flashing amber is forced through the same lamp output path as normal signal states, and the conflict monitor is independent of the phase sequencer.",
    "The TMC link is a single bidirectional communication channel; protocol, security, and redundancy are not specified.",
    "Status and detector counts are reported as periodic snapshots every minute.",
    "The 300 ms response time is measured from conflict detection to the flashing-amber output at the lamp drivers.",
    "The crossing distance used for pedestrian green computation is provided by the site configuration and is not specified in the requirements.",
    "The 'next signal cycle' is interpreted as the first cycle that begins after the pedestrian call is latched.",
    "EN 12675 compliance is modelled as a logical allocation to the conflict monitor; the required safety integrity level, redundancy architecture, and hardware design are not defined.",
    "The temperature range applies to the complete controller equipment including the cabinet.",
    "No persistent data storage, clock synchronisation, or user interface is required by the requirements and is therefore not modelled."
  ]
}
```