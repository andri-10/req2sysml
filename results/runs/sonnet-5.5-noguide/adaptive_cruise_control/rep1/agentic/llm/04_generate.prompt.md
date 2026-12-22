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
  "id": "ACC-01",
  "original_text": "The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.",
  "normalized_text": "The ACC shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "target speed (lower bound)",
    "operator": ">=",
    "value": "30",
    "unit": "km/h",
    "source_quote": "between 30 and 180 km/h",
    "verified_in_source": true
   },
   {
    "parameter": "target speed (upper bound)",
    "operator": "<=",
    "value": "180",
    "unit": "km/h",
    "source_quote": "between 30 and 180 km/h",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-02",
  "original_text": "ACC shall maintain the set speed when no vehicle is detected ahead.",
  "normalized_text": "The ACC shall maintain the set speed when no vehicle is detected ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-03",
  "original_text": "ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
  "normalized_text": "The ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "detection range",
    "operator": ">=",
    "value": "150",
    "unit": "m",
    "source_quote": "up to 150 m ahead",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-04",
  "original_text": "ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
  "normalized_text": "The ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-05",
  "original_text": "The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
  "normalized_text": "The ACC shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "1.0",
    "unit": "s",
    "source_quote": "1.0 s",
    "verified_in_source": true
   },
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "1.5",
    "unit": "s",
    "source_quote": "1.5 s",
    "verified_in_source": true
   },
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "2.0",
    "unit": "s",
    "source_quote": "2.0 s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-06",
  "original_text": "ACC shall deactivate immediately when the driver presses the brake pedal.",
  "normalized_text": "The ACC shall deactivate immediately when the driver presses the brake pedal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-07",
  "original_text": "ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "normalized_text": "The ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-08",
  "original_text": "The deceleration commanded by ACC shall not exceed 3.5 m/s\u00b2.",
  "normalized_text": "The ACC shall not command a deceleration exceeding 3.5 m/s\u00b2.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "commanded deceleration",
    "operator": "<=",
    "value": "3.5",
    "unit": "m/s\u00b2",
    "source_quote": "shall not exceed 3.5 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-09",
  "original_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "normalized_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "ACC-10",
  "original_text": "ACC shall react to a cut-in vehicle within 300 ms of its detection.",
  "normalized_text": "The ACC shall react to a cut-in vehicle within 300 ms of its detection.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "reaction time to cut-in vehicle",
    "operator": "<=",
    "value": "300",
    "unit": "ms",
    "source_quote": "within 300 ms of its detection",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "AdaptiveCruiseControlSystem",
 "description": "Logical architecture of an Adaptive Cruise Control (ACC) system developed to ISO 26262 ASIL B. A driver interface captures activation, target speed and time gap selection and presents visual and acoustic warnings. A forward sensor detects preceding and cut-in vehicles in the ego lane. A target selection function determines the relevant lead vehicle and its range and relative speed. A mode manager handles activation and deactivation, including brake-pedal override. A speed and gap controller computes the demanded acceleration to hold either the set speed or the selected time gap. A safety limiter bounds the commanded deceleration to 3.5 m/s2 and raises a warning request when the required deceleration exceeds the ACC braking limit. The resulting acceleration request is sent to the external powertrain and brake systems.",
 "boundary": [
  "Inside: DriverInterface, ForwardSensor, TargetSelector, AccModeManager, SpeedGapController, DecelerationLimiter.",
  "Outside: Driver, brake pedal, ego vehicle speed source (vehicle dynamics), powertrain and brake actuation systems.",
  "The external actuation systems execute the acceleration request; their internal behaviour is out of scope.",
  "Lane/ego-path information used to decide 'same lane' is derived inside the system from sensor data (see assumptions)."
 ],
 "components": [
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "External actor who activates ACC, sets target speed and time gap, brakes, and receives warnings.",
   "ports": [
    {
     "name": "commandOut",
     "port_type": "DriverCommandPort",
     "direction": "out",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "warningIn",
     "port_type": "WarningPort",
     "direction": "in",
     "items": [
      "WarningSignal"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "BrakePedal",
   "usage_name": "brakePedal",
   "description": "External brake pedal sensor signalling driver brake application.",
   "ports": [
    {
     "name": "pedalOut",
     "port_type": "BrakePedalPort",
     "direction": "out",
     "items": [
      "BrakePedalState"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "VehicleDynamicsSource",
   "usage_name": "vehicleDynamicsSource",
   "description": "External source of ego vehicle speed (and yaw rate for path prediction).",
   "ports": [
    {
     "name": "egoStateOut",
     "port_type": "EgoStatePort",
     "direction": "out",
     "items": [
      "EgoState"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PowertrainAndBrakeSystem",
   "usage_name": "powertrainAndBrake",
   "description": "External actuation systems that execute the acceleration/deceleration request.",
   "ports": [
    {
     "name": "accelRequestIn",
     "port_type": "AccelRequestPort",
     "direction": "in",
     "items": [
      "AccelerationRequest"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "DriverInterface",
   "usage_name": "driverInterface",
   "description": "Captures driver inputs (activate, target speed, time gap) and validates ranges; renders acoustic and visual warnings.",
   "ports": [
    {
     "name": "driverIn",
     "port_type": "DriverCommandPort",
     "direction": "in",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "warningOut",
     "port_type": "WarningPort",
     "direction": "out",
     "items": [
      "WarningSignal"
     ]
    },
    {
     "name": "settingsOut",
     "port_type": "AccSettingsPort",
     "direction": "out",
     "items": [
      "AccSettings"
     ]
    },
    {
     "name": "warningRequestIn",
     "port_type": "WarningRequestPort",
     "direction": "in",
     "items": [
      "WarningRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minTargetSpeed",
     "type": "Real",
     "value": "30",
     "unit": "km/h",
     "source_requirement": "ACC-01"
    },
    {
     "name": "maxTargetSpeed",
     "type": "Real",
     "value": "180",
     "unit": "km/h",
     "source_requirement": "ACC-01"
    },
    {
     "name": "selectableTimeGapShort",
     "type": "Real",
     "value": "1.0",
     "unit": "s",
     "source_requirement": "ACC-05"
    },
    {
     "name": "selectableTimeGapMedium",
     "type": "Real",
     "value": "1.5",
     "unit": "s",
     "source_requirement": "ACC-05"
    },
    {
     "name": "selectableTimeGapLong",
     "type": "Real",
     "value": "2.0",
     "unit": "s",
     "source_requirement": "ACC-05"
    }
   ],
   "external": false
  },
  {
   "name": "ForwardSensor",
   "usage_name": "forwardSensor",
   "description": "Detects objects ahead (range, relative speed, lateral position), including newly appearing cut-in vehicles.",
   "ports": [
    {
     "name": "objectsOut",
     "port_type": "ObjectListPort",
     "direction": "out",
     "items": [
      "ObjectList"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minDetectionRange",
     "type": "Real",
     "value": "150",
     "unit": "m",
     "source_requirement": "ACC-03"
    }
   ],
   "external": false
  },
  {
   "name": "TargetSelector",
   "usage_name": "targetSelector",
   "description": "Selects the preceding vehicle in the ego lane from the object list, provides range and relative speed, and flags cut-in events with minimal latency.",
   "ports": [
    {
     "name": "objectsIn",
     "port_type": "ObjectListPort",
     "direction": "in",
     "items": [
      "ObjectList"
     ]
    },
    {
     "name": "egoStateIn",
     "port_type": "EgoStatePort",
     "direction": "in",
     "items": [
      "EgoState"
     ]
    },
    {
     "name": "targetOut",
     "port_type": "TargetPort",
     "direction": "out",
     "items": [
      "LeadVehicleTarget"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCutInReactionTime",
     "type": "DurationValue",
     "value": "300",
     "unit": "ms",
     "source_requirement": "ACC-10"
    }
   ],
   "external": false
  },
  {
   "name": "AccModeManager",
   "usage_name": "accModeManager",
   "description": "Manages ACC states (off, standby, active); activates on valid driver request and deactivates immediately on brake pedal application.",
   "ports": [
    {
     "name": "settingsIn",
     "port_type": "AccSettingsPort",
     "direction": "in",
     "items": [
      "AccSettings"
     ]
    },
    {
     "name": "brakePedalIn",
     "port_type": "BrakePedalPort",
     "direction": "in",
     "items": [
      "BrakePedalState"
     ]
    },
    {
     "name": "modeOut",
     "port_type": "ModePort",
     "direction": "out",
     "items": [
      "AccModeStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SpeedGapController",
   "usage_name": "speedGapController",
   "description": "Computes demanded acceleration: speed control to the set speed when no lead vehicle exists, otherwise time-gap control to the selected gap; computes required deceleration and reacts to cut-in.",
   "ports": [
    {
     "name": "settingsIn",
     "port_type": "AccSettingsPort",
     "direction": "in",
     "items": [
      "AccSettings"
     ]
    },
    {
     "name": "modeIn",
     "port_type": "ModePort",
     "direction": "in",
     "items": [
      "AccModeStatus"
     ]
    },
    {
     "name": "targetIn",
     "port_type": "TargetPort",
     "direction": "in",
     "items": [
      "LeadVehicleTarget"
     ]
    },
    {
     "name": "egoStateIn",
     "port_type": "EgoStatePort",
     "direction": "in",
     "items": [
      "EgoState"
     ]
    },
    {
     "name": "demandOut",
     "port_type": "DemandPort",
     "direction": "out",
     "items": [
      "DemandedAcceleration"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DecelerationLimiter",
   "usage_name": "decelerationLimiter",
   "description": "Saturates the commanded deceleration at the ACC braking limit, forwards the acceleration request, and raises a warning request when the demanded deceleration exceeds the limit. Safety-relevant element (ASIL B).",
   "ports": [
    {
     "name": "demandIn",
     "port_type": "DemandPort",
     "direction": "in",
     "items": [
      "DemandedAcceleration"
     ]
    },
    {
     "name": "modeIn",
     "port_type": "ModePort",
     "direction": "in",
     "items": [
      "AccModeStatus"
     ]
    },
    {
     "name": "accelRequestOut",
     "port_type": "AccelRequestPort",
     "direction": "out",
     "items": [
      "AccelerationRequest"
     ]
    },
    {
     "name": "warningRequestOut",
     "port_type": "WarningRequestPort",
     "direction": "out",
     "items": [
      "WarningRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCommandedDeceleration",
     "type": "Real",
     "value": "3.5",
     "unit": "m/s^2",
     "source_requirement": "ACC-08"
    }
   ],
   "external": false
  }
 ],
 "port_types": [
  "DriverCommandPort",
  "WarningPort",
  "BrakePedalPort",
  "EgoStatePort",
  "AccelRequestPort",
  "AccSettingsPort",
  "WarningRequestPort",
  "ObjectListPort",
  "TargetPort",
  "ModePort",
  "DemandPort"
 ],
 "interfaces": [
  "DriverCommandInterface",
  "WarningInterface",
  "BrakePedalInterface",
  "EgoStateInterface",
  "AccelRequestInterface",
  "AccSettingsInterface",
  "WarningRequestInterface",
  "ObjectListInterface",
  "TargetInterface",
  "ModeInterface",
  "DemandInterface"
 ],
 "connections": [
  {
   "name": "driverToInterface",
   "source": "driver.commandOut",
   "target": "driverInterface.driverIn",
   "interface": "DriverCommandInterface",
   "description": "Driver activation, target speed and time gap inputs."
  },
  {
   "name": "interfaceToDriverWarning",
   "source": "driverInterface.warningOut",
   "target": "driver.warningIn",
   "interface": "WarningInterface",
   "description": "Acoustic and visual warning to the driver."
  },
  {
   "name": "settingsToModeManager",
   "source": "driverInterface.settingsOut",
   "target": "accModeManager.settingsIn",
   "interface": "AccSettingsInterface",
   "description": "Validated activation request, set speed, and time gap to the mode manager."
  },
  {
   "name": "settingsToController",
   "source": "driverInterface.settingsOut",
   "target": "speedGapController.settingsIn",
   "interface": "AccSettingsInterface",
   "description": "Validated set speed and time gap to the controller."
  },
  {
   "name": "brakePedalToModeManager",
   "source": "brakePedal.pedalOut",
   "target": "accModeManager.brakePedalIn",
   "interface": "BrakePedalInterface",
   "description": "Brake pedal state for immediate deactivation."
  },
  {
   "name": "objectsToSelector",
   "source": "forwardSensor.objectsOut",
   "target": "targetSelector.objectsIn",
   "interface": "ObjectListInterface",
   "description": "Detected objects."
  },
  {
   "name": "egoStateToSelector",
   "source": "vehicleDynamicsSource.egoStateOut",
   "target": "targetSelector.egoStateIn",
   "interface": "EgoStateInterface",
   "description": "Ego speed for lane/path assessment."
  },
  {
   "name": "egoStateToController",
   "source": "vehicleDynamicsSource.egoStateOut",
   "target": "speedGapController.egoStateIn",
   "interface": "EgoStateInterface",
   "description": "Ego speed for control."
  },
  {
   "name": "targetToController",
   "source": "targetSelector.targetOut",
   "target": "speedGapController.targetIn",
   "interface": "TargetInterface",
   "description": "Lead vehicle range, relative speed, cut-in flag."
  },
  {
   "name": "modeToController",
   "source": "accModeManager.modeOut",
   "target": "speedGapController.modeIn",
   "interface": "ModeInterface",
   "description": "ACC mode status."
  },
  {
   "name": "modeToLimiter",
   "source": "accModeManager.modeOut",
   "target": "decelerationLimiter.modeIn",
   "interface": "ModeInterface",
   "description": "ACC mode status to gate the output immediately on deactivation."
  },
  {
   "name": "demandToLimiter",
   "source": "speedGapController.demandOut",
   "target": "decelerationLimiter.demandIn",
   "interface": "DemandInterface",
   "description": "Demanded acceleration and required deceleration."
  },
  {
   "name": "limiterToActuation",
   "source": "decelerationLimiter.accelRequestOut",
   "target": "powertrainAndBrake.accelRequestIn",
   "interface": "AccelRequestInterface",
   "description": "Limited acceleration request."
  },
  {
   "name": "limiterWarningToInterface",
   "source": "decelerationLimiter.warningRequestOut",
   "target": "driverInterface.warningRequestIn",
   "interface": "WarningRequestInterface",
   "description": "Request to warn driver when braking limit is exceeded."
  }
 ],
 "allocations": [
  {
   "requirement_id": "ACC-01",
   "components": [
    "driverInterface"
   ],
   "rationale": "Driver interface captures activation and target speed and enforces the 30-180 km/h range."
  },
  {
   "requirement_id": "ACC-02",
   "components": [
    "speedGapController"
   ],
   "rationale": "Speed control mode of the controller holds the set speed when no target is present."
  },
  {
   "requirement_id": "ACC-03",
   "components": [
    "forwardSensor"
   ],
   "rationale": "Sensor provides detection range of at least 150 m; lane assignment is done by the TargetSelector, but the range property is the sensor's."
  },
  {
   "requirement_id": "ACC-04",
   "components": [
    "speedGapController"
   ],
   "rationale": "Time-gap control law adjusts speed to keep the selected gap."
  },
  {
   "requirement_id": "ACC-05",
   "components": [
    "driverInterface"
   ],
   "rationale": "Driver interface offers the three discrete time gaps."
  },
  {
   "requirement_id": "ACC-06",
   "components": [
    "accModeManager"
   ],
   "rationale": "Mode manager deactivates immediately on brake pedal input."
  },
  {
   "requirement_id": "ACC-07",
   "components": [
    "decelerationLimiter",
    "driverInterface"
   ],
   "rationale": "Limiter detects the required deceleration exceeding the limit; driver interface renders the acoustic and visual warning."
  },
  {
   "requirement_id": "ACC-08",
   "components": [
    "decelerationLimiter"
   ],
   "rationale": "Limiter saturates commanded deceleration at 3.5 m/s^2."
  },
  {
   "requirement_id": "ACC-09",
   "components": [
    "accModeManager",
    "speedGapController",
    "decelerationLimiter"
   ],
   "rationale": "ASIL B development applies to the safety-relevant control path: mode handling, control, and deceleration limiting."
  },
  {
   "requirement_id": "ACC-10",
   "components": [
    "targetSelector",
    "speedGapController"
   ],
   "rationale": "Cut-in is recognised by the target selector and answered by the controller within 300 ms of detection."
  }
 ],
 "verifications": [
  {
   "name": "verifyTargetSpeedAndActivation",
   "requirement_ids": [
    "ACC-01"
   ],
   "method": "test",
   "description": "Activate ACC and set speeds at 30, 180 and out-of-range values (below 30, above 180); confirm acceptance and rejection."
  },
  {
   "name": "verifySetSpeedHolding",
   "requirement_ids": [
    "ACC-02"
   ],
   "method": "test",
   "description": "Drive with no vehicle ahead and confirm the speed settles at and holds the set speed."
  },
  {
   "name": "verifyDetectionRange",
   "requirement_ids": [
    "ACC-03"
   ],
   "method": "test",
   "description": "Present a same-lane vehicle at distances up to 150 m and confirm detection and correct lane assignment."
  },
  {
   "name": "verifyTimeGapKeeping",
   "requirement_ids": [
    "ACC-04",
    "ACC-05"
   ],
   "method": "test",
   "description": "Follow a lead vehicle with each selectable time gap (1.0, 1.5, 2.0 s) and measure the achieved gap."
  },
  {
   "name": "verifyBrakeDeactivation",
   "requirement_ids": [
    "ACC-06"
   ],
   "method": "test",
   "description": "Press the brake pedal while ACC is active and measure the time to deactivation and release of the request."
  },
  {
   "name": "verifyWarning",
   "requirement_ids": [
    "ACC-07"
   ],
   "method": "test",
   "description": "Create a scenario where required deceleration exceeds the limit and confirm both acoustic and visual warnings."
  },
  {
   "name": "verifyDecelerationLimit",
   "requirement_ids": [
    "ACC-08"
   ],
   "method": "test",
   "description": "Stimulate the limiter with demands above 3.5 m/s^2 and confirm that the output never exceeds 3.5 m/s^2."
  },
  {
   "name": "verifySafetyProcess",
   "requirement_ids": [
    "ACC-09"
   ],
   "method": "inspection",
   "description": "Audit the ISO 26262 ASIL B work products: hazard analysis and risk assessment, safety concept, and verification evidence."
  },
  {
   "name": "verifyCutInReaction",
   "requirement_ids": [
    "ACC-10"
   ],
   "method": "test",
   "description": "Inject cut-in scenarios and measure latency between detection and the changed acceleration request (at most 300 ms)."
  }
 ],
 "assumptions": [
  "ACC-01 does not state an actuation means; the driver uses a generic HMI (e.g. steering wheel switches or stalk) abstracted as DriverCommand.",
  "The ACC 'braking limit' in ACC-07 is assumed to equal the 3.5 m/s^2 limit in ACC-08.",
  "Same-lane determination is derived from sensor object data and ego vehicle state (speed, and yaw rate if needed) inside TargetSelector; no separate lane camera or map is assumed.",
  "ForwardSensor is a single logical sensor (e.g. radar); sensor technology and redundancy are not decided at the logical level.",
  "Ego vehicle speed is provided by an external vehicle dynamics source.",
  "The acceleration request is sent to a combined external powertrain and brake system; the split between engine and brake actuation is out of scope.",
  "ACC-10 is interpreted as: the time from detection of the cut-in vehicle by the TargetSelector to the changed acceleration request at the limiter output is at most 300 ms.",
  "Deactivation on brake press (ACC-06) is made effective by AccModeManager mode status gating the output in DecelerationLimiter.",
  "The ASIL B target (ACC-09) is a process requirement and is allocated to the components in the safety-relevant control path; the ASIL allocation to individual components and any decomposition is not decided here.",
  "Allocation rule: each requirement appears in exactly one allocation entry; where several components are listed, they jointly realise the requirement.",
  "Behaviour when the target speed is outside 30-180 km/h is assumed to be rejection of the input, and the previous setting is retained.",
  "ACC-03 is read as a minimum detection range of 150 m, and 'detect' as covering both the sensor range and the lane assignment."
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

