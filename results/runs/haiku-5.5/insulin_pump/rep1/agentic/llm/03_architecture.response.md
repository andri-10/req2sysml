```json
{
  "system_name": "InsulinPumpSystem",
  "description": "The InsulinPumpSystem is a wearable insulin pump that delivers basal insulin from a programmable 24-hour profile and patient-requested boluses, receives CGM glucose readings every 5 minutes, suspends basal delivery when glucose falls below 70 mg/dL, and detects occlusions. Its logical architecture separates delivery functions (basal scheduling, bolus management, delivery mechanism), safety functions (glucose safety guard, delivery over-delivery monitor, occlusion detector), status and alerting (status monitor, user interface), and command security (pairing manager), all coordinated under a single pump controller that carries the IEC 62304 class C software development obligation. External actors are the patient, the CGM sensor and paired devices.",
  "boundary": [
    "Inside: basal scheduler, bolus manager, delivery mechanism, CGM interface, glucose safety guard, delivery safety monitor, occlusion detector, status monitor, user interface, pairing manager, pump controller",
    "Outside: patient (user), CGM sensor, paired remote devices, insulin reservoir and battery as physical sources observed through the status monitor"
  ],
  "components": [
    {
      "name": "PumpController",
      "usage_name": "insulinPumpController",
      "description": "Top-level pump software that coordinates all pump functions and is the unit developed under the IEC 62304 class C process.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "developmentStandard", "type": "String", "value": "IEC 62304 class C", "unit": null, "source_requirement": "IP-11"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BasalScheduler",
      "usage_name": "basalScheduler",
      "description": "Executes the programmable 24-hour basal profile and honours a suspend command from the glucose safety guard.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "profileOut", "port_type": "InsulinDeliveryPort", "direction": "out", "items": ["InsulinDose"]},
        {"name": "suspendIn", "port_type": "ControlPort", "direction": "in", "items": ["ControlCommand"]}
      ],
      "attributes": [
        {"name": "profileDuration", "type": "DurationValue", "value": 24, "unit": "hour", "source_requirement": "IP-01"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BolusManager",
      "usage_name": "bolusManager",
      "description": "Validates patient bolus requests against the allowed dose range and produces bolus dose commands.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "requestIn", "port_type": "PatientCommandPort", "direction": "in", "items": ["BolusRequest"]},
        {"name": "doseOut", "port_type": "InsulinDeliveryPort", "direction": "out", "items": ["InsulinDose"]}
      ],
      "attributes": [
        {"name": "minBolusDose", "type": "Real", "value": 0.05, "unit": "unit", "source_requirement": "IP-02"},
        {"name": "maxBolusDose", "type": "Real", "value": 25, "unit": "unit", "source_requirement": "IP-02"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DeliveryMechanism",
      "usage_name": "deliveryMechanism",
      "description": "Drives the reservoir pump to physically deliver basal and bolus insulin and reports delivered volumes.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "doseIn", "port_type": "InsulinDeliveryPort", "direction": "in", "items": ["InsulinDose"]},
        {"name": "feedbackOut", "port_type": "DeliveryFeedbackPort", "direction": "out", "items": ["DeliveryReport"]}
      ],
      "attributes": [
        {"name": "deliveryAccuracyTolerance", "type": "Real", "value": 5, "unit": "%", "source_requirement": "IP-08"},
        {"name": "minAccuracyBolusVolume", "type": "Real", "value": 1, "unit": "unit", "source_requirement": "IP-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DeliverySafetyMonitor",
      "usage_name": "deliverySafetyMonitor",
      "description": "Independently monitors delivery reports and raises an alarm if a single fault would cause over-delivery beyond the limit.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "feedbackIn", "port_type": "DeliveryFeedbackPort", "direction": "in", "items": ["DeliveryReport"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["Alarm"]}
      ],
      "attributes": [
        {"name": "maxOverDeliveryPerFault", "type": "Real", "value": 0.5, "unit": "units", "source_requirement": "IP-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CgmInterface",
      "usage_name": "cgmInterface",
      "description": "Receives glucose readings from the CGM sensor at the 5-minute reading interval and forwards them internally.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "sensorIn", "port_type": "CgmDataPort", "direction": "in", "items": ["GlucoseReading"]},
        {"name": "glucoseOut", "port_type": "CgmDataPort", "direction": "out", "items": ["GlucoseReading"]}
      ],
      "attributes": [
        {"name": "readingInterval", "type": "Real", "value": 5, "unit": "minutes", "source_requirement": "IP-03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GlucoseSafetyGuard",
      "usage_name": "glucoseSafetyGuard",
      "description": "Compares CGM glucose values with the hypoglycaemia threshold and commands basal suspension when the value falls below it.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "glucoseIn", "port_type": "CgmDataPort", "direction": "in", "items": ["GlucoseReading"]},
        {"name": "suspendOut", "port_type": "ControlPort", "direction": "out", "items": ["ControlCommand"]}
      ],
      "attributes": [
        {"name": "suspendThreshold", "type": "Real", "value": 70, "unit": "mg/dL", "source_requirement": "IP-04"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OcclusionDetector",
      "usage_name": "occlusionDetector",
      "description": "Detects an occlusion in the insulin delivery path and alarms before more than the allowed volume is missed.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "feedbackIn", "port_type": "DeliveryFeedbackPort", "direction": "in", "items": ["DeliveryReport"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["Alarm"]}
      ],
      "attributes": [
        {"name": "maxMissedVolumeBeforeAlarm", "type": "Real", "value": 1, "unit": "unit", "source_requirement": "IP-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "StatusMonitor",
      "usage_name": "statusMonitor",
      "description": "Tracks remaining insulin, battery state and last bolus, and raises depletion warnings at least 4 hours ahead.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "feedbackIn", "port_type": "DeliveryFeedbackPort", "direction": "in", "items": ["DeliveryReport"]},
        {"name": "statusOut", "port_type": "StatusDataPort", "direction": "out", "items": ["StatusData"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["Alarm"]}
      ],
      "attributes": [
        {"name": "warningLeadTime", "type": "Real", "value": 4, "unit": "hours", "source_requirement": "IP-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "UserInterface",
      "usage_name": "userInterface",
      "description": "Presents remaining insulin, battery status, last bolus and alarms to the patient and captures patient interactions.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "patientIn", "port_type": "PatientCommandPort", "direction": "in", "items": ["Command", "BolusRequest"]},
        {"name": "commandOut", "port_type": "PatientCommandPort", "direction": "out", "items": ["Command", "BolusRequest"]},
        {"name": "statusIn", "port_type": "StatusDataPort", "direction": "in", "items": ["StatusData"]},
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["Alarm"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PairingManager",
      "usage_name": "pairingManager",
      "description": "Accepts commands only from paired devices and forwards verified commands to the bolus manager.",
      "parent": "insulinPumpController",
      "ports": [
        {"name": "localIn", "port_type": "PatientCommandPort", "direction": "in", "items": ["Command", "BolusRequest"]},
        {"name": "remoteIn", "port_type": "PatientCommandPort", "direction": "in", "items": ["Command", "BolusRequest"]},
        {"name": "verifiedOut", "port_type": "PatientCommandPort", "direction": "out", "items": ["Command", "BolusRequest"]}
      ],
      "attributes": [
        {"name": "pairedDevicesOnly", "type": "Boolean", "value": true, "unit": null, "source_requirement": "IP-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Patient",
      "usage_name": "patientUser",
      "description": "The person wearing the pump who requests boluses and reads the display.",
      "parent": null,
      "ports": [
        {"name": "interactionOut", "port_type": "PatientCommandPort", "direction": "out", "items": ["BolusRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "CgmSensor",
      "usage_name": "cgmSensor",
      "description": "External continuous glucose monitor providing glucose readings every 5 minutes.",
      "parent": null,
      "ports": [
        {"name": "readingOut", "port_type": "CgmDataPort", "direction": "out", "items": ["GlucoseReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PairedDevice",
      "usage_name": "pairedDevice",
      "description": "External paired remote device that may send commands to the pump.",
      "parent": null,
      "ports": [
        {"name": "commandOut", "port_type": "PatientCommandPort", "direction": "out", "items": ["Command", "BolusRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "PatientCommandPort",
    "CgmDataPort",
    "InsulinDeliveryPort",
    "DeliveryFeedbackPort",
    "StatusDataPort",
    "AlarmPort",
    "ControlPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "patientRequest", "source": "patientUser.interactionOut", "target": "userInterface.patientIn", "interface": null, "description": "Patient bolus request entered at the pump."},
    {"name": "localCommand", "source": "userInterface.commandOut", "target": "pairingManager.localIn", "interface": null, "description": "Local pump commands routed for pairing check."},
    {"name": "remoteCommand", "source": "pairedDevice.commandOut", "target": "pairingManager.remoteIn", "interface": null, "description": "Remote command from a paired device."},
    {"name": "verifiedBolusRequest", "source": "pairingManager.verifiedOut", "target": "bolusManager.requestIn", "interface": null, "description": "Command accepted after pairing check."},
    {"name": "glucoseReadingIn", "source": "cgmSensor.readingOut", "target": "cgmInterface.sensorIn", "interface": null, "description": "CGM readings every 5 minutes."},
    {"name": "glucoseReadingForward", "source": "cgmInterface.glucoseOut", "target": "glucoseSafetyGuard.glucoseIn", "interface": null, "description": "Glucose values checked against 70 mg/dL threshold."},
    {"name": "basalSuspend", "source": "glucoseSafetyGuard.suspendOut", "target": "basalScheduler.suspendIn", "interface": null, "description": "Suspend command halting basal delivery."},
    {"name": "basalDose", "source": "basalScheduler.profileOut", "target": "deliveryMechanism.doseIn", "interface": null, "description": "Basal insulin doses per 24-hour profile."},
    {"name": "bolusDose", "source": "bolusManager.doseOut", "target": "deliveryMechanism.doseIn", "interface": null, "description": "Validated bolus doses."},
    {"name": "deliveryReportToSafety", "source": "deliveryMechanism.feedbackOut", "target": "deliverySafetyMonitor.feedbackIn", "interface": null, "description": "Delivered volumes for over-delivery monitoring."},
    {"name": "deliveryReportToOcclusion", "source": "deliveryMechanism.feedbackOut", "target": "occlusionDetector.feedbackIn", "interface": null, "description": "Delivery progress for occlusion detection."},
    {"name": "deliveryReportToStatus", "source": "deliveryMechanism.feedbackOut", "target": "statusMonitor.feedbackIn", "interface": null, "description": "Delivered volumes for reservoir and last bolus tracking."},
    {"name": "statusData", "source": "statusMonitor.statusOut", "target": "userInterface.statusIn", "interface": null, "description": "Remaining insulin, battery and last bolus for display."},
    {"name": "overDeliveryAlarm", "source": "deliverySafetyMonitor.alarmOut", "target": "userInterface.alarmIn", "interface": null, "description": "Over-delivery alarm presented to patient."},
    {"name": "occlusionAlarm", "source": "occlusionDetector.alarmOut", "target": "userInterface.alarmIn", "interface": null, "description": "Occlusion alarm presented to patient."},
    {"name": "depletionWarning", "source": "statusMonitor.alarmOut", "target": "userInterface.alarmIn", "interface": null, "description": "Battery or reservoir depletion warning presented to patient."}
  ],
  "allocations": [
    {"requirement_id": "IP-01", "components": ["basalScheduler"], "rationale": "Basal profile scheduling is owned by the basal scheduler."},
    {"requirement_id": "IP-02", "components": ["bolusManager"], "rationale": "Bolus request range validation is owned by the bolus manager."},
    {"requirement_id": "IP-03", "components": ["cgmInterface"], "rationale": "CGM reception at the 5-minute interval is owned by the CGM interface."},
    {"requirement_id": "IP-04", "components": ["glucoseSafetyGuard"], "rationale": "Low-glucose basal suspension decision is owned by the glucose safety guard."},
    {"requirement_id": "IP-05", "components": ["userInterface"], "rationale": "Display of remaining insulin, battery and last bolus is a user interface function, using data from the status monitor."},
    {"requirement_id": "IP-06", "components": ["occlusionDetector"], "rationale": "Occlusion detection and alarm timing are owned by the occlusion detector."},
    {"requirement_id": "IP-07", "components": ["deliverySafetyMonitor"], "rationale": "Independent monitoring that limits single-fault over-delivery is owned by the delivery safety monitor."},
    {"requirement_id": "IP-08", "components": ["deliveryMechanism"], "rationale": "Physical delivery accuracy is a property of the delivery mechanism."},
    {"requirement_id": "IP-09", "components": ["statusMonitor"], "rationale": "Depletion prediction and early warning are owned by the status monitor."},
    {"requirement_id": "IP-10", "components": ["pairingManager"], "rationale": "Pairing-based command acceptance is enforced by the pairing manager."},
    {"requirement_id": "IP-11", "components": ["insulinPumpController"], "rationale": "The development standard applies to the pump software as a whole, owned by the pump controller."}
  ],
  "verifications": [
    {"name": "verifyBasalProfile", "requirement_ids": ["IP-01"], "method": "test", "description": "Load a 24-hour basal profile and confirm delivered basal matches the programmed profile over 24 hours."},
    {"name": "verifyBolusRequestRange", "requirement_ids": ["IP-02"], "method": "test", "description": "Request boluses at 0.04, 0.05, 25 and 25.01 units and confirm acceptance only within 0.05 to 25 units."},
    {"name": "verifyCgmReadingInterval", "requirement_ids": ["IP-03"], "method": "test", "description": "Simulate a CGM sensor over several hours and confirm readings are received every 5 minutes."},
    {"name": "verifyLowGlucoseSuspend", "requirement_ids": ["IP-04"], "method": "test", "description": "Inject glucose values at 69, 70 and 71 mg/dL and confirm basal suspends only below 70 mg/dL."},
    {"name": "verifyStatusDisplay", "requirement_ids": ["IP-05"], "method": "demonstration", "description": "Operate the pump and confirm remaining insulin, battery status and last bolus are shown on the display."},
    {"name": "verifyOcclusionAlarm", "requirement_ids": ["IP-06"], "method": "analysis", "description": "Analyse occlusion detection timing and volume missed at alarm; supplement with a test that injects an occlusion and measures missed volume at alarm."},
    {"name": "verifyOverDeliveryLimit", "requirement_ids": ["IP-07"], "method": "analysis", "description": "Perform a fault tree analysis of single faults in delivery and confirm over-delivery is at most 0.5 units; supplement with fault injection tests."},
    {"name": "verifyBolusAccuracy", "requirement_ids": ["IP-08"], "method": "test", "description": "Deliver boluses of 1 unit or more and measure delivered volume against programmed volume, confirming error within plus or minus 5 percent."},
    {"name": "verifyDepletionWarning", "requirement_ids": ["IP-09"], "method": "test", "description": "Simulate battery and reservoir depletion and confirm the warning appears at least 4 hours before depletion."},
    {"name": "verifyPairedCommandsOnly", "requirement_ids": ["IP-10"], "method": "test", "description": "Send commands from paired and unpaired devices and confirm only paired-device commands are accepted."},
    {"name": "verifyIec62304Process", "requirement_ids": ["IP-11"], "method": "inspection", "description": "Audit the software development records against IEC 62304 class C process requirements."}
  ],
  "assumptions": [
    "Basal profile segment rates and bolus delivery mechanics are not specified; they are treated as design details of the basal scheduler and delivery mechanism.",
    "Occlusion detection method (for example pressure sensing or delivery-time monitoring) is not specified; the occlusion detector consumes delivery reports as its sensing input.",
    "The 1-unit missed-volume limit for occlusion alarms and the 0.5-unit single-fault limit are treated as design targets for the respective monitors.",
    "The 4-hour depletion warning is assumed to be based on remaining reservoir or battery life at the current delivery rate, computed by the status monitor.",
    "Battery and reservoir levels are assumed to be sensed internally and not provided by external systems.",
    "The local pump user interface is routed through the pairing manager so that all command sources are checked against the paired-device rule of IP-10.",
    "Glucose values are assumed to be expressed in mg/dL as in IP-04; no unit conversion is modelled.",
    "The requirement does not state when basal delivery resumes after a low-glucose suspension; resumption logic is left to the glucose safety guard and basal scheduler design.",
    "Bolus accuracy (IP-08) is interpreted as applying to the delivery mechanism; the 1-unit minimum for accuracy is treated as the bolus volume threshold above which the tolerance applies.",
    "The IEC 62304 class C requirement (IP-11) is allocated to the pump controller as the software-level owner; it is verified by process inspection rather than product test.",
    "Multiple sources are assumed to be permitted into a single input port (for example deliveryMechanism.doseIn and userInterface.alarmIn), representing shared signal paths.",
    "Patient, CGM sensor and paired device are modelled as external actors with interaction ports; their internal behaviour is out of scope."
  ]
}
```