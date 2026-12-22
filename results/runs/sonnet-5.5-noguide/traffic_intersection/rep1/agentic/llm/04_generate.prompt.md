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
    "parameter": "switch-over time to flashing amber",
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
  "normalized_text": "Pedestrian green times shall be long enough to allow crossing at a walking speed of 1.2 m/s.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "pedestrian walking speed",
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
  "type": "functional",
  "subtype": null,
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
 "system_name": "TrafficSignalController",
 "description": "A roadside traffic signal controller for a signalised junction with vehicle traffic, pedestrian crossings and trams. A phase controller adapts green times to detector counts, or runs a predefined fixed-time plan. Pedestrian requests and tram priority requests are conditioned by two small services and fed into it. An operating mode supervisor selects adaptive or fixed-time operation, based on TMC commands and detector health. A TMC gateway reports status and counts every minute and relays mode commands. An independent conflict monitor watches the signal outputs and forces all signals to flashing amber within 300 ms when conflicting greens occur. A signal output stage drives the signal heads, and a cabinet provides the environmental envelope.",
 "boundary": [
  "Inside: controller logic (phase control, pedestrian service, tram priority, operating mode supervision), TMC gateway, conflict monitor, signal output stage and the equipment cabinet.",
  "Outside (external): vehicle detectors, pedestrian push buttons, tram detection, the Traffic Management Centre (TMC) and the signal heads (lamps).",
  "Outside: the communication network to the TMC beyond the controller's interface, and the power supply."
 ],
 "components": [
  {
   "name": "PhaseController",
   "usage_name": "phaseController",
   "description": "Core signal control logic. In adaptive mode it adapts green times to measured traffic volumes. In fixed-time mode it executes the predefined fixed-time plan. It integrates pedestrian demand and tram priority requests (green extension or advancement) into the phase sequence, serves pedestrian requests in the next cycle, and reports plan status and detector counts.",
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
     "name": "pedDemandIn",
     "port_type": "PedestrianDemandPort",
     "direction": "in",
     "items": [
      "PedestrianDemand"
     ]
    },
    {
     "name": "priorityIn",
     "port_type": "TramPriorityPort",
     "direction": "in",
     "items": [
      "TramPriorityRequest"
     ]
    },
    {
     "name": "modeIn",
     "port_type": "OperatingModePort",
     "direction": "in",
     "items": [
      "OperatingMode"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "SignalCommandPort",
     "direction": "out",
     "items": [
      "SignalGroupCommand"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "PlanStatusPort",
     "direction": "out",
     "items": [
      "SignalPlanStatus",
      "DetectorCounts"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PedestrianService",
   "usage_name": "pedestrianService",
   "description": "Registers push button requests and issues pedestrian demand for the next signal cycle, with a minimum pedestrian green time derived from the design walking speed.",
   "ports": [
    {
     "name": "requestIn",
     "port_type": "PedestrianRequestPort",
     "direction": "in",
     "items": [
      "PedestrianRequest"
     ]
    },
    {
     "name": "demandOut",
     "port_type": "PedestrianDemandPort",
     "direction": "out",
     "items": [
      "PedestrianDemand"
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
   "name": "TramPriorityService",
   "usage_name": "tramPriorityService",
   "description": "Evaluates tram approach messages and issues priority requests (extend or advance the tram green phase) to the phase controller.",
   "ports": [
    {
     "name": "tramIn",
     "port_type": "TramApproachPort",
     "direction": "in",
     "items": [
      "TramApproachMessage"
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
   "name": "OperatingModeSupervisor",
   "usage_name": "operatingModeSupervisor",
   "description": "Selects the operating mode (adaptive or fixed-time). It switches to the fixed-time plan on a TMC command and falls back to it automatically when all detectors have failed. It holds the reference to the predefined fixed-time plan.",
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
     "name": "tmcCommandIn",
     "port_type": "ModeCommandPort",
     "direction": "in",
     "items": [
      "ModeCommand"
     ]
    },
    {
     "name": "modeOut",
     "port_type": "OperatingModePort",
     "direction": "out",
     "items": [
      "OperatingMode"
     ]
    }
   ],
   "attributes": [
    {
     "name": "fixedTimePlanId",
     "type": "String",
     "source_requirement": "TS-05"
    }
   ],
   "external": false
  },
  {
   "name": "TmcGateway",
   "usage_name": "tmcGateway",
   "description": "Communication interface to the TMC. It sends signal plan status and detector counts periodically and relays remote mode commands to the supervisor.",
   "ports": [
    {
     "name": "statusIn",
     "port_type": "PlanStatusPort",
     "direction": "in",
     "items": [
      "SignalPlanStatus",
      "DetectorCounts"
     ]
    },
    {
     "name": "tmcLink",
     "port_type": "TmcLinkPort",
     "direction": "inout",
     "items": [
      "StatusReport",
      "ModeCommand"
     ]
    },
    {
     "name": "modeCommandOut",
     "port_type": "ModeCommandPort",
     "direction": "out",
     "items": [
      "ModeCommand"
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
   "name": "ConflictMonitor",
   "usage_name": "conflictMonitor",
   "description": "Safety monitor, independent of the phase controller. It observes the actual signal group states, detects conflicting green signals and commands flashing amber on all signals.",
   "ports": [
    {
     "name": "stateIn",
     "port_type": "SignalStatePort",
     "direction": "in",
     "items": [
      "SignalState"
     ]
    },
    {
     "name": "flashOut",
     "port_type": "FlashCommandPort",
     "direction": "out",
     "items": [
      "FlashingAmberCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxSwitchOverTime",
     "type": "DurationValue",
     "value": "300",
     "unit": "ms",
     "source_requirement": "TS-06"
    }
   ],
   "external": false
  },
  {
   "name": "SignalOutputStage",
   "usage_name": "signalOutputStage",
   "description": "Drives the signal heads from the phase controller commands. A flashing amber command from the conflict monitor overrides all other commands. It also provides the actual output states to the conflict monitor.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "SignalCommandPort",
     "direction": "in",
     "items": [
      "SignalGroupCommand"
     ]
    },
    {
     "name": "flashIn",
     "port_type": "FlashCommandPort",
     "direction": "in",
     "items": [
      "FlashingAmberCommand"
     ]
    },
    {
     "name": "driveOut",
     "port_type": "SignalDrivePort",
     "direction": "out",
     "items": [
      "LampDriveCommand"
     ]
    },
    {
     "name": "stateOut",
     "port_type": "SignalStatePort",
     "direction": "out",
     "items": [
      "SignalState"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ControllerCabinet",
   "usage_name": "controllerCabinet",
   "description": "Roadside equipment housing for the controller electronics. It defines the environmental operating envelope of the equipment.",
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
   "name": "VehicleDetector",
   "usage_name": "vehicleDetector",
   "description": "External vehicle detectors (e.g. inductive loops) measuring traffic volumes.",
   "ports": [
    {
     "name": "detectorOut",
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
   "usage_name": "pedestrianPushButton",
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
   "name": "TramDetector",
   "usage_name": "tramDetector",
   "description": "External tram detection that announces approaching trams.",
   "ports": [
    {
     "name": "tramOut",
     "port_type": "TramApproachPort",
     "direction": "out",
     "items": [
      "TramApproachMessage"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "TrafficManagementCentre",
   "usage_name": "trafficManagementCentre",
   "description": "External Traffic Management Centre (TMC) that receives status and detector counts and sends remote mode commands.",
   "ports": [
    {
     "name": "tmcLink",
     "port_type": "TmcLinkPort",
     "direction": "inout",
     "items": [
      "StatusReport",
      "ModeCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SignalHead",
   "usage_name": "signalHead",
   "description": "External vehicle, tram and pedestrian signal heads (lamps).",
   "ports": [
    {
     "name": "driveIn",
     "port_type": "SignalDrivePort",
     "direction": "in",
     "items": [
      "LampDriveCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  }
 ],
 "port_types": [
  "DetectorDataPort",
  "PedestrianRequestPort",
  "PedestrianDemandPort",
  "TramApproachPort",
  "TramPriorityPort",
  "OperatingModePort",
  "ModeCommandPort",
  "SignalCommandPort",
  "PlanStatusPort",
  "TmcLinkPort",
  "SignalStatePort",
  "FlashCommandPort",
  "SignalDrivePort"
 ],
 "interfaces": [
  "DetectorDataInterface",
  "PedestrianRequestInterface",
  "PedestrianDemandInterface",
  "TramApproachInterface",
  "TramPriorityInterface",
  "OperatingModeInterface",
  "ModeCommandInterface",
  "SignalCommandInterface",
  "PlanStatusInterface",
  "TmcLinkInterface",
  "SignalStateInterface",
  "FlashCommandInterface",
  "SignalDriveInterface"
 ],
 "connections": [
  {
   "name": "detectorToPhaseController",
   "source": "vehicleDetector.detectorOut",
   "target": "phaseController.detectorIn",
   "interface": "DetectorDataInterface",
   "description": "Vehicle counts for adaptive green time calculation."
  },
  {
   "name": "detectorToSupervisor",
   "source": "vehicleDetector.detectorOut",
   "target": "operatingModeSupervisor.detectorIn",
   "interface": "DetectorDataInterface",
   "description": "Detector data for detector health supervision (all-detectors-failed fallback)."
  },
  {
   "name": "buttonToPedestrianService",
   "source": "pedestrianPushButton.requestOut",
   "target": "pedestrianService.requestIn",
   "interface": "PedestrianRequestInterface",
   "description": "Push button requests."
  },
  {
   "name": "pedestrianServiceToPhaseController",
   "source": "pedestrianService.demandOut",
   "target": "phaseController.pedDemandIn",
   "interface": "PedestrianDemandInterface",
   "description": "Pedestrian demand with minimum green time."
  },
  {
   "name": "tramDetectorToTramService",
   "source": "tramDetector.tramOut",
   "target": "tramPriorityService.tramIn",
   "interface": "TramApproachInterface",
   "description": "Tram approach messages."
  },
  {
   "name": "tramServiceToPhaseController",
   "source": "tramPriorityService.priorityOut",
   "target": "phaseController.priorityIn",
   "interface": "TramPriorityInterface",
   "description": "Tram priority requests (extend or advance green)."
  },
  {
   "name": "supervisorToPhaseController",
   "source": "operatingModeSupervisor.modeOut",
   "target": "phaseController.modeIn",
   "interface": "OperatingModeInterface",
   "description": "Selected operating mode (adaptive or fixed-time)."
  },
  {
   "name": "tmcToGateway",
   "source": "trafficManagementCentre.tmcLink",
   "target": "tmcGateway.tmcLink",
   "interface": "TmcLinkInterface",
   "description": "Bidirectional TMC link: status reports to the TMC, mode commands from the TMC."
  },
  {
   "name": "gatewayToSupervisor",
   "source": "tmcGateway.modeCommandOut",
   "target": "operatingModeSupervisor.tmcCommandIn",
   "interface": "ModeCommandInterface",
   "description": "Remote mode commands from the TMC."
  },
  {
   "name": "phaseControllerToGateway",
   "source": "phaseController.statusOut",
   "target": "tmcGateway.statusIn",
   "interface": "PlanStatusInterface",
   "description": "Signal plan status and detector counts for reporting."
  },
  {
   "name": "phaseControllerToOutputStage",
   "source": "phaseController.commandOut",
   "target": "signalOutputStage.commandIn",
   "interface": "SignalCommandInterface",
   "description": "Signal group commands."
  },
  {
   "name": "outputStageToSignalHead",
   "source": "signalOutputStage.driveOut",
   "target": "signalHead.driveIn",
   "interface": "SignalDriveInterface",
   "description": "Lamp drive commands."
  },
  {
   "name": "outputStageToConflictMonitor",
   "source": "signalOutputStage.stateOut",
   "target": "conflictMonitor.stateIn",
   "interface": "SignalStateInterface",
   "description": "Actual signal states for conflict detection."
  },
  {
   "name": "conflictMonitorToOutputStage",
   "source": "conflictMonitor.flashOut",
   "target": "signalOutputStage.flashIn",
   "interface": "FlashCommandInterface",
   "description": "Flashing amber override command."
  }
 ],
 "allocations": [
  {
   "requirement_id": "TS-01",
   "components": [
    "phaseController"
   ],
   "rationale": "The phase controller computes green times from detector counts."
  },
  {
   "requirement_id": "TS-02",
   "components": [
    "pedestrianService",
    "phaseController"
   ],
   "rationale": "The pedestrian service registers the request. The phase controller schedules it in the next cycle."
  },
  {
   "requirement_id": "TS-03",
   "components": [
    "tramPriorityService",
    "phaseController"
   ],
   "rationale": "The tram priority service derives the requests. The phase controller extends or advances the tram green phase."
  },
  {
   "requirement_id": "TS-04",
   "components": [
    "tmcGateway"
   ],
   "rationale": "The gateway sends the periodic status report. The phase controller supplies the data through statusOut."
  },
  {
   "requirement_id": "TS-05",
   "components": [
    "tmcGateway",
    "operatingModeSupervisor"
   ],
   "rationale": "The gateway receives the remote command. The supervisor performs the switch to the fixed-time plan."
  },
  {
   "requirement_id": "TS-06",
   "components": [
    "conflictMonitor",
    "signalOutputStage"
   ],
   "rationale": "The monitor detects conflicts and commands flashing amber. The output stage applies the override within the time limit."
  },
  {
   "requirement_id": "TS-07",
   "components": [
    "pedestrianService"
   ],
   "rationale": "The pedestrian service derives the minimum pedestrian green time from the design walking speed."
  },
  {
   "requirement_id": "TS-08",
   "components": [
    "operatingModeSupervisor"
   ],
   "rationale": "The supervisor detects the failure of all detectors and selects the fixed-time mode."
  },
  {
   "requirement_id": "TS-09",
   "components": [
    "controllerCabinet"
   ],
   "rationale": "The cabinet and its equipment define the environmental envelope."
  },
  {
   "requirement_id": "TS-10",
   "components": [
    "conflictMonitor",
    "signalOutputStage"
   ],
   "rationale": "The safety-relevant functions (conflict monitoring and signal output) carry the EN 12675 compliance."
  }
 ],
 "verifications": [
  {
   "name": "verifyAdaptiveGreenTimes",
   "requirement_ids": [
    "TS-01"
   ],
   "method": "test",
   "description": "Replay varied detector volume profiles in a simulation or hardware-in-the-loop setup. Check that the green times adapt to the volumes."
  },
  {
   "name": "verifyPedestrianServedNextCycle",
   "requirement_ids": [
    "TS-02"
   ],
   "method": "test",
   "description": "Press the push button at different points of the cycle. Check that the pedestrian phase is served in the next cycle."
  },
  {
   "name": "verifyTramPriority",
   "requirement_ids": [
    "TS-03"
   ],
   "method": "test",
   "description": "Inject tram approach messages at different cycle positions. Check green extension or advancement."
  },
  {
   "name": "verifyTmcReporting",
   "requirement_ids": [
    "TS-04"
   ],
   "method": "test",
   "description": "Monitor the TMC link over several minutes. Check that status and detector counts arrive every minute."
  },
  {
   "name": "verifyRemoteFixedTimeSwitch",
   "requirement_ids": [
    "TS-05"
   ],
   "method": "demonstration",
   "description": "Send the fixed-time command from a TMC simulator. Demonstrate the switch to the predefined plan."
  },
  {
   "name": "verifyFlashingAmberTiming",
   "requirement_ids": [
    "TS-06"
   ],
   "method": "test",
   "description": "Inject conflicting greens at the output stage. Measure the time to flashing amber on all signals (at most 300 ms)."
  },
  {
   "name": "verifyPedestrianGreenDuration",
   "requirement_ids": [
    "TS-07"
   ],
   "method": "analysis",
   "description": "Calculate the minimum pedestrian green from the crossing length at 1.2 m/s. Compare it with the configured green times."
  },
  {
   "name": "verifyDetectorFailureFallback",
   "requirement_ids": [
    "TS-08"
   ],
   "method": "test",
   "description": "Disconnect or fail all detectors. Check the automatic fall back to the fixed-time plan."
  },
  {
   "name": "verifyTemperatureRange",
   "requirement_ids": [
    "TS-09"
   ],
   "method": "test",
   "description": "Run a climatic chamber test from -25 °C to 60 °C with functional checks."
  },
  {
   "name": "verifyEn12675Compliance",
   "requirement_ids": [
    "TS-10"
   ],
   "method": "inspection",
   "description": "Review the design and the safety documentation against EN 12675, including the independent monitoring concept."
  }
 ],
 "assumptions": [
  "The 'next signal cycle' in TS-02 is taken to mean the first cycle that starts after the request, with the pedestrian phase served within it.",
  "The reporting interval in TS-04 (1 minute) is not verified in the source and is taken as the nominal period.",
  "Tram approach is detected by separate external tram detection equipment. The requirements do not name it.",
  "Signal heads are external field equipment. The controller drives them through the signal output stage.",
  "The fixed-time plan is predefined and stored in the controller. The operating mode supervisor references it by identifier.",
  "The detector failure criterion for TS-08 (for example, no valid data within a timeout) is not specified. It is assumed to be supervised by the operating mode supervisor.",
  "The conflict monitor is independent of the phase controller and reads the actual output states. This independence is a design choice for safety and for the EN 12675 compliance concept.",
  "The 300 ms limit in TS-06 covers detection plus switch-over and is allocated jointly to the monitor and the output stage.",
  "Crossing lengths are configuration data. The pedestrian service computes the minimum pedestrian green time as crossing length divided by 1.2 m/s.",
  "TS-09 is realised by the equipment cabinet and the equipment it houses. The temperature range is expressed as attributes of the cabinet.",
  "The TMC link technology and protocol are not specified, so the gateway is modelled as a generic bidirectional link.",
  "Manual traffic police control, power supply and communication network components are not modelled because no requirement needs them."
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

