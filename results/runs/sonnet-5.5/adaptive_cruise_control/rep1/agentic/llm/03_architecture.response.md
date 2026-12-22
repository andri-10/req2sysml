```json
{
  "system_name": "AdaptiveCruiseControlSystem",
  "description": "Logical architecture of an Adaptive Cruise Control (ACC) system. A driver interface captures activation, target speed and time gap selections and brake pedal input. A forward object sensor and a target selection function detect the preceding vehicle in the same lane (up to 150 m) and cut-in vehicles. A speed and distance controller maintains the set speed when the lane ahead is free, or regulates speed to keep the selected time gap otherwise. A safety monitor limits commanded deceleration to 3.5 m/s2, detects when required deceleration exceeds this limit and requests warnings. Warnings are presented acoustically and visually by the driver interface. Longitudinal commands are sent to the external powertrain and brake actuation. The function is developed to ISO 26262 ASIL B.",
  "boundary": [
    "Inside: DriverInterface (HMI inputs and warning outputs), ForwardObjectSensor, TargetSelector, AccController, SafetyMonitor.",
    "Outside (external): Driver, PrecedingVehicle and cut-in vehicles (environment), VehicleStateSource (ego speed, brake pedal status), PowertrainAndBrakeActuation (executes acceleration/deceleration commands)."
  ],
  "components": [
    {
      "name": "DriverInterface",
      "usage_name": "driverInterface",
      "description": "Captures driver inputs (ACC activation, target speed, time gap selection) and presents acoustic and visual warnings.",
      "parent": null,
      "ports": [
        {"name": "driverIn", "port_type": "DriverInputPort", "direction": "in", "items": ["DriverInput"]},
        {"name": "driverOut", "port_type": "DriverWarningPort", "direction": "out", "items": ["WarningSignal"]},
        {"name": "settingsOut", "port_type": "AccSettingsPort", "direction": "out", "items": ["AccSettings"]},
        {"name": "warningIn", "port_type": "WarningRequestPort", "direction": "in", "items": ["WarningRequest"]}
      ],
      "attributes": [
        {"name": "minTargetSpeed", "type": "Real", "value": "30", "unit": "km/h", "source_requirement": "ACC-01"},
        {"name": "maxTargetSpeed", "type": "Real", "value": "180", "unit": "km/h", "source_requirement": "ACC-01"},
        {"name": "selectableTimeGap1", "type": "Real", "value": "1.0", "unit": "s", "source_requirement": "ACC-05"},
        {"name": "selectableTimeGap2", "type": "Real", "value": "1.5", "unit": "s", "source_requirement": "ACC-05"},
        {"name": "selectableTimeGap3", "type": "Real", "value": "2.0", "unit": "s", "source_requirement": "ACC-05"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ForwardObjectSensor",
      "usage_name": "forwardObjectSensor",
      "description": "Senses objects ahead and provides range and relative speed measurements.",
      "parent": null,
      "ports": [
        {"name": "environmentIn", "port_type": "EnvironmentPort", "direction": "in", "items": ["ReflectedSignal"]},
        {"name": "objectsOut", "port_type": "ObjectListPort", "direction": "out", "items": ["ObjectList"]}
      ],
      "attributes": [
        {"name": "maxDetectionRange", "type": "Real", "value": "150", "unit": "m", "source_requirement": "ACC-03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "TargetSelector",
      "usage_name": "targetSelector",
      "description": "Selects the preceding vehicle in the ego lane from the object list, and detects cut-in vehicles.",
      "parent": null,
      "ports": [
        {"name": "objectsIn", "port_type": "ObjectListPort", "direction": "in", "items": ["ObjectList"]},
        {"name": "vehicleStateIn", "port_type": "VehicleStatePort", "direction": "in", "items": ["VehicleState"]},
        {"name": "targetOut", "port_type": "TargetPort", "direction": "out", "items": ["TargetInfo"]}
      ],
      "attributes": [
        {"name": "maxCutInReactionTime", "type": "DurationValue", "value": "300", "unit": "ms", "source_requirement": "ACC-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AccController",
      "usage_name": "accController",
      "description": "Manages ACC activation state, deactivates on brake pedal, and computes the acceleration/deceleration demand for speed control or time-gap control.",
      "parent": null,
      "ports": [
        {"name": "settingsIn", "port_type": "AccSettingsPort", "direction": "in", "items": ["AccSettings"]},
        {"name": "targetIn", "port_type": "TargetPort", "direction": "in", "items": ["TargetInfo"]},
        {"name": "vehicleStateIn", "port_type": "VehicleStatePort", "direction": "in", "items": ["VehicleState"]},
        {"name": "demandOut", "port_type": "AccelerationDemandPort", "direction": "out", "items": ["AccelerationDemand"]},
        {"name": "statusOut", "port_type": "AccStatusPort", "direction": "out", "items": ["AccStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyMonitor",
      "usage_name": "safetyMonitor",
      "description": "Limits commanded deceleration, and requests a warning when the required deceleration exceeds the ACC braking limit. Implemented to ASIL B.",
      "parent": null,
      "ports": [
        {"name": "demandIn", "port_type": "AccelerationDemandPort", "direction": "in", "items": ["AccelerationDemand"]},
        {"name": "commandOut", "port_type": "ActuationCommandPort", "direction": "out", "items": ["ActuationCommand"]},
        {"name": "warningOut", "port_type": "WarningRequestPort", "direction": "out", "items": ["WarningRequest"]}
      ],
      "attributes": [
        {"name": "maxCommandedDeceleration", "type": "Real", "value": "3.5", "unit": "m/s2", "source_requirement": "ACC-08"},
        {"name": "asilLevel", "type": "String", "value": "ASIL_B", "unit": null, "source_requirement": "ACC-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Driver",
      "usage_name": "driver",
      "description": "Human driver operating the ACC.",
      "parent": null,
      "ports": [
        {"name": "inputOut", "port_type": "DriverInputPort", "direction": "out", "items": ["DriverInput"]},
        {"name": "warningIn", "port_type": "DriverWarningPort", "direction": "in", "items": ["WarningSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "TrafficEnvironment",
      "usage_name": "trafficEnvironment",
      "description": "Preceding and cut-in vehicles and the road scene perceived by the sensor.",
      "parent": null,
      "ports": [
        {"name": "sceneOut", "port_type": "EnvironmentPort", "direction": "out", "items": ["ReflectedSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "VehicleStateSource",
      "usage_name": "vehicleStateSource",
      "description": "Provides ego speed and brake pedal status.",
      "parent": null,
      "ports": [
        {"name": "stateOut", "port_type": "VehicleStatePort", "direction": "out", "items": ["VehicleState"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PowertrainAndBrakeActuation",
      "usage_name": "powertrainAndBrakeActuation",
      "description": "Executes acceleration and deceleration commands.",
      "parent": null,
      "ports": [
        {"name": "commandIn", "port_type": "ActuationCommandPort", "direction": "in", "items": ["ActuationCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "DriverInputPort",
    "DriverWarningPort",
    "AccSettingsPort",
    "WarningRequestPort",
    "EnvironmentPort",
    "ObjectListPort",
    "VehicleStatePort",
    "TargetPort",
    "AccelerationDemandPort",
    "AccStatusPort",
    "ActuationCommandPort"
  ],
  "interfaces": [
    "DriverInputInterface",
    "DriverWarningInterface",
    "AccSettingsInterface",
    "WarningRequestInterface",
    "EnvironmentInterface",
    "ObjectListInterface",
    "VehicleStateInterface",
    "TargetInterface",
    "AccelerationDemandInterface",
    "ActuationCommandInterface"
  ],
  "connections": [
    {"name": "driverToHmi", "source": "driver.inputOut", "target": "driverInterface.driverIn", "interface": "DriverInputInterface", "description": "Driver inputs: activation, target speed, time gap."},
    {"name": "hmiToDriver", "source": "driverInterface.driverOut", "target": "driver.warningIn", "interface": "DriverWarningInterface", "description": "Acoustic and visual warnings to driver."},
    {"name": "settingsToController", "source": "driverInterface.settingsOut", "target": "accController.settingsIn", "interface": "AccSettingsInterface", "description": "Activation, target speed and time gap settings."},
    {"name": "sceneToSensor", "source": "trafficEnvironment.sceneOut", "target": "forwardObjectSensor.environmentIn", "interface": "EnvironmentInterface", "description": "Reflected signals from vehicles ahead."},
    {"name": "objectsToSelector", "source": "forwardObjectSensor.objectsOut", "target": "targetSelector.objectsIn", "interface": "ObjectListInterface", "description": "Detected object list."},
    {"name": "stateToSelector", "source": "vehicleStateSource.stateOut", "target": "targetSelector.vehicleStateIn", "interface": "VehicleStateInterface", "description": "Ego state for lane/target selection."},
    {"name": "stateToController", "source": "vehicleStateSource.stateOut", "target": "accController.vehicleStateIn", "interface": "VehicleStateInterface", "description": "Ego speed and brake pedal status."},
    {"name": "targetToController", "source": "targetSelector.targetOut", "target": "accController.targetIn", "interface": "TargetInterface", "description": "Preceding/cut-in target data."},
    {"name": "demandToMonitor", "source": "accController.demandOut", "target": "safetyMonitor.demandIn", "interface": "AccelerationDemandInterface", "description": "Requested acceleration/deceleration."},
    {"name": "commandToActuation", "source": "safetyMonitor.commandOut", "target": "powertrainAndBrakeActuation.commandIn", "interface": "ActuationCommandInterface", "description": "Limited actuation command."},
    {"name": "warningRequestToHmi", "source": "safetyMonitor.warningOut", "target": "driverInterface.warningIn", "interface": "WarningRequestInterface", "description": "Warning request when required deceleration exceeds limit."}
  ],
  "allocations": [
    {"requirement_id": "ACC-01", "components": ["driverInterface"], "rationale": "HMI captures activation and target speed within 30-180 km/h."},
    {"requirement_id": "ACC-02", "components": ["accController"], "rationale": "Speed control mode when no target is present."},
    {"requirement_id": "ACC-03", "components": ["forwardObjectSensor", "targetSelector"], "rationale": "Sensor provides range up to 150 m; selector identifies same-lane preceding vehicle."},
    {"requirement_id": "ACC-04", "components": ["accController"], "rationale": "Gap control computes speed adjustment."},
    {"requirement_id": "ACC-05", "components": ["driverInterface"], "rationale": "Driver selects one of three time gaps."},
    {"requirement_id": "ACC-06", "components": ["accController"], "rationale": "Controller deactivates on brake pedal status."},
    {"requirement_id": "ACC-07", "components": ["safetyMonitor", "driverInterface"], "rationale": "Monitor detects limit exceedance; HMI outputs acoustic and visual warning."},
    {"requirement_id": "ACC-08", "components": ["safetyMonitor"], "rationale": "Saturates commanded deceleration at 3.5 m/s2."},
    {"requirement_id": "ACC-09", "components": ["safetyMonitor", "accController"], "rationale": "Safety-relevant control and monitoring elements developed to ASIL B."},
    {"requirement_id": "ACC-10", "components": ["targetSelector", "accController"], "rationale": "Cut-in detection and controller reaction share the 300 ms budget."}
  ],
  "verifications": [
    {"name": "targetSpeedRangeTest", "requirement_ids": ["ACC-01"], "method": "test", "description": "Activate ACC and set speeds at and beyond 30 and 180 km/h; verify acceptance only within range."},
    {"name": "freeRoadSpeedHoldTest", "requirement_ids": ["ACC-02"], "method": "test", "description": "Drive with no vehicle ahead; verify set speed is maintained."},
    {"name": "detectionRangeTest", "requirement_ids": ["ACC-03"], "method": "test", "description": "Approach a vehicle in the same lane; verify detection up to 150 m."},
    {"name": "timeGapControlTest", "requirement_ids": ["ACC-04", "ACC-05"], "method": "test", "description": "Select each of 1.0, 1.5 and 2.0 s and verify the gap to the preceding vehicle is kept."},
    {"name": "brakeDeactivationTest", "requirement_ids": ["ACC-06"], "method": "test", "description": "Press brake while ACC active; measure deactivation delay."},
    {"name": "decelerationWarningTest", "requirement_ids": ["ACC-07"], "method": "test", "description": "Create scenario where required deceleration exceeds limit; verify acoustic and visual warning."},
    {"name": "decelerationLimitAnalysis", "requirement_ids": ["ACC-08"], "method": "analysis", "description": "Analysis and test that commanded deceleration never exceeds 3.5 m/s2."},
    {"name": "asilBProcessInspection", "requirement_ids": ["ACC-09"], "method": "inspection", "description": "Inspect ISO 26262 ASIL B work products (HARA, safety concept, verification records)."},
    {"name": "cutInReactionTest", "requirement_ids": ["ACC-10"], "method": "test", "description": "Cut-in scenario; verify reaction within 300 ms of detection."}
  ],
  "assumptions": [
    "Ego speed and brake pedal status are supplied by an external vehicle bus source (VehicleStateSource) rather than a dedicated ACC sensor.",
    "Sensor technology (radar/camera) is not specified; a generic ForwardObjectSensor is used.",
    "Lane assignment of objects is performed in TargetSelector using ego vehicle state data.",
    "ACC-08 is interpreted as a limit on commanded deceleration enforced by an independent SafetyMonitor, which is also the ACC braking limit referenced by ACC-07.",
    "ACC-09 is allocated to SafetyMonitor and AccController as safety-relevant elements; process compliance applies to the whole function.",
    "The 300 ms cut-in reaction time is measured from detection in TargetSelector to the changed demand from AccController.",
    "Acoustic and visual warning output devices are part of DriverInterface.",
    "Driver brake deactivation is derived from brake pedal status in VehicleState; the brake pedal itself is outside the system.",
    "Activation state is managed in AccController; DriverInterface only forwards driver requests.",
    "Actuation of powertrain and brakes is external and receives limited acceleration/deceleration commands.",
    "The set of three time gaps is fixed and modelled as attributes of DriverInterface.",
    "Item definitions (e.g. DriverInput, AccSettings, ObjectList, TargetInfo, VehicleState, AccelerationDemand, ActuationCommand, WarningRequest, WarningSignal, ReflectedSignal, AccStatus) are assumed to be defined with the port types.",
    "AccStatus output from AccController is not connected to any consumer because no requirement needs it."
  ]
}
```