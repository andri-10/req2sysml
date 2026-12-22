```json
{
  "system_name": "AdaptiveCruiseControl",
  "description": "The AdaptiveCruiseControl system provides longitudinal speed control for the ego vehicle. It lets the driver activate the function and set a target speed between 30 and 180 km/h, and select one of three time gaps (1.0 s, 1.5 s or 2.0 s). Without a preceding vehicle, it holds the set speed. With a preceding vehicle detected in the same lane up to 150 m ahead, it adjusts speed to maintain the selected time gap. It deactivates on brake pedal input, limits commanded deceleration to 3.5 m/s², warns the driver when the required deceleration exceeds the ACC braking limit, and reacts to cut-in vehicles within 300 ms of detection. The logical architecture separates the human-machine interface, forward target detection and the longitudinal control logic, and treats the brake system, brake pedal sensing and vehicle bus as external interfaces.",
  "boundary": [
    "Inside: AccController (longitudinal control logic, deactivation, deceleration limiting, cut-in reaction)",
    "Inside: ForwardTargetDetector (same-lane preceding and cut-in vehicle detection up to 150 m)",
    "Inside: AccHmi (driver activation, set speed, time gap selection, acoustic and visual warnings)",
    "Outside: Driver (human actor who operates the HMI and supervises the function)",
    "Outside: VehicleBrakeSystem (executes the commanded deceleration)",
    "Outside: BrakePedalSensor (provides the brake pedal state)",
    "Outside: VehicleBus (provides ego vehicle speed and related state)",
    "Outside: Powertrain and engine control, steering, and the perception hardware implementation details beyond the target data interface"
  ],
  "components": [
    {
      "name": "AccController",
      "usage_name": "accController",
      "description": "Core longitudinal controller. Computes the speed and deceleration commands to hold the set speed or the selected time gap, applies the 3.5 m/s² deceleration limit, deactivates on brake pedal input, detects when the required deceleration exceeds the ACC braking limit, and reacts to cut-in vehicles.",
      "parent": null,
      "ports": [
        {"name": "driverCmdIn", "port_type": "DriverCommandPort", "direction": "in", "items": ["DriverCommand"]},
        {"name": "targetIn", "port_type": "TargetDataPort", "direction": "in", "items": ["TargetVehicleData"]},
        {"name": "egoStateIn", "port_type": "EgoStatePort", "direction": "in", "items": ["EgoVehicleState"]},
        {"name": "brakePedalIn", "port_type": "BrakePedalPort", "direction": "in", "items": ["BrakePedalState"]},
        {"name": "decelCmdOut", "port_type": "DecelerationCommandPort", "direction": "out", "items": ["DecelerationCommand"]},
        {"name": "warningOut", "port_type": "WarningPort", "direction": "out", "items": ["WarningMessage"]}
      ],
      "attributes": [
        {"name": "maxCommandedDeceleration", "type": "Real", "value": 3.5, "unit": "m/s²", "source_requirement": "ACC-08"},
        {"name": "cutInReactionTimeLimit", "type": "DurationValue", "value": 300, "unit": "ms", "source_requirement": "ACC-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ForwardTargetDetector",
      "usage_name": "forwardTargetDetector",
      "description": "Detects vehicles in the ego lane ahead, including cut-in vehicles, and provides their relative range and speed to the controller. Detection range is limited to 150 m.",
      "parent": null,
      "ports": [
        {"name": "targetOut", "port_type": "TargetDataPort", "direction": "out", "items": ["TargetVehicleData"]}
      ],
      "attributes": [
        {"name": "detectionRangeMax", "type": "Real", "value": 150, "unit": "m", "source_requirement": "ACC-03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AccHmi",
      "usage_name": "accHmi",
      "description": "Driver interface. Accepts activation, set speed in the 30 to 180 km/h range, and time gap selection among 1.0, 1.5 and 2.0 s. Presents acoustic and visual warnings from the controller.",
      "parent": null,
      "ports": [
        {"name": "driverCmdOut", "port_type": "DriverCommandPort", "direction": "out", "items": ["DriverCommand"]},
        {"name": "warningIn", "port_type": "WarningPort", "direction": "in", "items": ["WarningMessage"]}
      ],
      "attributes": [
        {"name": "setSpeedMin", "type": "Real", "value": 30, "unit": "km/h", "source_requirement": "ACC-01"},
        {"name": "setSpeedMax", "type": "Real", "value": 180, "unit": "km/h", "source_requirement": "ACC-01"},
        {"name": "selectableTimeGaps", "type": "String", "value": "1.0, 1.5, 2.0", "unit": "s", "source_requirement": "ACC-05"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Driver",
      "usage_name": "driver",
      "description": "Vehicle driver who activates the ACC, sets the target speed and time gap, responds to warnings, and can override the function with the brake pedal.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "VehicleBrakeSystem",
      "usage_name": "vehicleBrakeSystem",
      "description": "External brake actuation system that executes the deceleration commanded by the ACC controller.",
      "parent": null,
      "ports": [
        {"name": "decelCmdIn", "port_type": "DecelerationCommandPort", "direction": "in", "items": ["DecelerationCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "BrakePedalSensor",
      "usage_name": "brakePedalSensor",
      "description": "External sensor that reports brake pedal application to the ACC controller.",
      "parent": null,
      "ports": [
        {"name": "brakePedalOut", "port_type": "BrakePedalPort", "direction": "out", "items": ["BrakePedalState"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "VehicleBus",
      "usage_name": "vehicleBus",
      "description": "External in-vehicle network providing ego vehicle speed and related state.",
      "parent": null,
      "ports": [
        {"name": "egoStateOut", "port_type": "EgoStatePort", "direction": "out", "items": ["EgoVehicleState"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "DriverCommandPort",
    "TargetDataPort",
    "EgoStatePort",
    "BrakePedalPort",
    "DecelerationCommandPort",
    "WarningPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "driverCommand",
      "source": "accHmi.driverCmdOut",
      "target": "accController.driverCmdIn",
      "interface": null,
      "description": "Driver activation, set speed and time gap selection sent to the controller."
    },
    {
      "name": "warningToHmi",
      "source": "accController.warningOut",
      "target": "accHmi.warningIn",
      "interface": null,
      "description": "Deceleration-limit warning request presented as acoustic and visual warning."
    },
    {
      "name": "targetData",
      "source": "forwardTargetDetector.targetOut",
      "target": "accController.targetIn",
      "interface": null,
      "description": "Same-lane preceding and cut-in vehicle data for gap control and cut-in reaction."
    },
    {
      "name": "egoState",
      "source": "vehicleBus.egoStateOut",
      "target": "accController.egoStateIn",
      "interface": null,
      "description": "Ego vehicle speed used for set speed and time gap control."
    },
    {
      "name": "brakePedalState",
      "source": "brakePedalSensor.brakePedalOut",
      "target": "accController.brakePedalIn",
      "interface": null,
      "description": "Brake pedal state used to deactivate the ACC."
    },
    {
      "name": "decelCommand",
      "source": "accController.decelCmdOut",
      "target": "vehicleBrakeSystem.decelCmdIn",
      "interface": null,
      "description": "Deceleration command limited to 3.5 m/s² sent to the brake system."
    }
  ],
  "allocations": [
    {
      "requirement_id": "ACC-01",
      "components": ["accHmi"],
      "rationale": "The driver activates the ACC and sets the target speed through the HMI, which enforces the 30 to 180 km/h range."
    },
    {
      "requirement_id": "ACC-02",
      "components": ["accController"],
      "rationale": "Speed hold without a preceding vehicle is a longitudinal control function of the controller."
    },
    {
      "requirement_id": "ACC-03",
      "components": ["forwardTargetDetector"],
      "rationale": "Same-lane preceding vehicle detection up to 150 m is performed by the forward target detector."
    },
    {
      "requirement_id": "ACC-04",
      "components": ["accController"],
      "rationale": "Time gap control computes the speed adjustment that maintains the selected gap to the preceding vehicle."
    },
    {
      "requirement_id": "ACC-05",
      "components": ["accHmi"],
      "rationale": "Time gap selection among 1.0, 1.5 and 2.0 s is a driver input realised by the HMI."
    },
    {
      "requirement_id": "ACC-06",
      "components": ["accController"],
      "rationale": "Deactivation on brake pedal press is decided by the controller from the brake pedal state."
    },
    {
      "requirement_id": "ACC-07",
      "components": ["accHmi"],
      "rationale": "Acoustic and visual driver warnings are output by the HMI on request from the controller."
    },
    {
      "requirement_id": "ACC-08",
      "components": ["accController"],
      "rationale": "The controller computes the deceleration command and enforces the 3.5 m/s² upper bound before output."
    },
    {
      "requirement_id": "ACC-09",
      "components": ["accController"],
      "rationale": "The ISO 26262 ASIL B development applies to the function realised by the controller, the safety-relevant control element."
    },
    {
      "requirement_id": "ACC-10",
      "components": ["accController"],
      "rationale": "Cut-in reaction logic in the controller must respond within 300 ms of detection from the target data."
    }
  ],
  "verifications": [
    {
      "name": "activationAndSetSpeedTest",
      "requirement_ids": ["ACC-01"],
      "method": "test",
      "description": "Verify activation and set speed selection at the lower limit (30 km/h), upper limit (180 km/h) and values outside the range on the HMI."
    },
    {
      "name": "speedHoldTest",
      "requirement_ids": ["ACC-02"],
      "method": "test",
      "description": "On a clear road with no preceding vehicle, verify the ego speed converges to and holds the set speed."
    },
    {
      "name": "detectionRangeTest",
      "requirement_ids": ["ACC-03"],
      "method": "test",
      "description": "Place a same-lane target at known distances up to 150 m and verify detection; confirm no detection of targets in other lanes."
    },
    {
      "name": "timeGapControlTest",
      "requirement_ids": ["ACC-04"],
      "method": "test",
      "description": "Follow a preceding vehicle with each selected time gap and verify the achieved gap matches the selection within tolerance."
    },
    {
      "name": "timeGapSelectionInspection",
      "requirement_ids": ["ACC-05"],
      "method": "inspection",
      "description": "Inspect the HMI design and software to confirm exactly three time gap options (1.0, 1.5, 2.0 s) are selectable."
    },
    {
      "name": "brakeDeactivationTest",
      "requirement_ids": ["ACC-06"],
      "method": "test",
      "description": "With ACC active, apply the brake pedal and verify the ACC deactivates."
    },
    {
      "name": "decelerationWarningTest",
      "requirement_ids": ["ACC-07"],
      "method": "test",
      "description": "Simulate a required deceleration above the ACC braking limit and verify the acoustic and visual warnings are issued."
    },
    {
      "name": "decelerationLimitAnalysis",
      "requirement_ids": ["ACC-08"],
      "method": "analysis",
      "description": "Analyse the controller deceleration command path and verify by bench and simulation tests that the commanded deceleration never exceeds 3.5 m/s²."
    },
    {
      "name": "iso26262ComplianceInspection",
      "requirement_ids": ["ACC-09"],
      "method": "inspection",
      "description": "Audit the safety plan, ASIL B work products and safety case against ISO 26262 for the ACC function."
    },
    {
      "name": "cutInReactionTimingTest",
      "requirement_ids": ["ACC-10"],
      "method": "test",
      "description": "Inject a cut-in target scenario and measure the time from detection to controller reaction; verify it is 300 ms or less."
    }
  ],
  "assumptions": [
    "Ego vehicle speed is provided by the VehicleBus; the ACC does not measure wheel speed itself.",
    "Brake pedal state is provided by an existing sensor; the ACC does not own the pedal sensing hardware.",
    "The VehicleBrakeSystem accepts a deceleration request and executes it; the ACC does not model brake hydraulics.",
    "The ACC does not command acceleration above the driver set speed, and acceleration limits are not specified in the requirements.",
    "Forward target detection is a single sensor-fusion element; the sensor technology (radar, camera or both) is not specified.",
    "Cut-in detection is derived from the same target data stream used for preceding vehicle tracking.",
    "The ACC braking limit used for the ACC-07 warning equals the 3.5 m/s² bound from ACC-08.",
    "Set speed and time gap selections are retained by the HMI or controller across ignition cycles only if the implementation chooses to do so; this is not specified.",
    "Driver override by accelerator pedal or steering is not specified and is not modelled.",
    "The ISO 26262 ASIL B decomposition across components is not specified; the controller is assumed to be the primary safety element.",
    "Multiple simultaneous targets are handled by the detector and controller; the requirement set does not state a target selection policy.",
    "Sensor and controller timing budgets are assumed to be allocated so the 300 ms cut-in reaction includes detection-to-command latency."
  ]
}
```