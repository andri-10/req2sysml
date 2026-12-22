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
  "id": "IP-01",
  "original_text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
  "normalized_text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "basal profile duration",
    "operator": "=",
    "value": "24",
    "unit": "hour",
    "source_quote": "24-hour profile",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-02",
  "original_text": "The patient shall be able to request a bolus dose between 0.05 and 25 units.",
  "normalized_text": "The pump shall allow the patient to request a bolus dose between 0.05 and 25 units.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "bolus dose",
    "operator": ">=",
    "value": "0.05",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   },
   {
    "parameter": "bolus dose",
    "operator": "<=",
    "value": "25",
    "unit": "units",
    "source_quote": "between 0.05 and 25 units",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-03",
  "original_text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
  "normalized_text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "glucose reading interval",
    "operator": "=",
    "value": "5",
    "unit": "minutes",
    "source_quote": "every 5 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-04",
  "original_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
  "normalized_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "CGM glucose value (suspend threshold)",
    "operator": "<",
    "value": "70",
    "unit": "mg/dL",
    "source_quote": "falls below 70 mg/dL",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-05",
  "original_text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
  "normalized_text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "IP-06",
  "original_text": "The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.",
  "normalized_text": "The pump shall detect an occlusion and raise an alarm before more than 1 unit of insulin is missed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "undelivered insulin before occlusion alarm",
    "operator": "<=",
    "value": "1",
    "unit": "unit",
    "source_quote": "before more than 1 unit of insulin is missed",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-07",
  "original_text": "A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount.",
  "normalized_text": "The pump shall not deliver more than 0.5 units of insulin above the programmed amount as a result of a single fault.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "over-delivery under single fault",
    "operator": "<=",
    "value": "0.5",
    "unit": "units",
    "source_quote": "more than 0.5 units of insulin above the programmed amount",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-08",
  "original_text": "Delivery accuracy shall be within \u00b15 % for bolus volumes of 1 unit or more.",
  "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with an accuracy within \u00b15 %.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "bolus delivery accuracy",
    "operator": "<=",
    "value": "\u00b15",
    "unit": "%",
    "source_quote": "within \u00b15 %",
    "verified_in_source": true
   },
   {
    "parameter": "bolus volume (applicability)",
    "operator": ">=",
    "value": "1",
    "unit": "unit",
    "source_quote": "bolus volumes of 1 unit or more",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-09",
  "original_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
  "normalized_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "warning lead time before depletion",
    "operator": ">=",
    "value": "4",
    "unit": "hours",
    "source_quote": "at least 4 hours",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "IP-10",
  "original_text": "Only paired devices shall be able to send commands to the pump.",
  "normalized_text": "The pump shall accept commands only from paired devices.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "IP-11",
  "original_text": "The pump software shall be developed according to IEC 62304 class C.",
  "normalized_text": "The pump software shall be developed according to IEC 62304 class C.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "InsulinPump",
 "description": "A wearable insulin infusion pump that delivers basal insulin per a programmable 24-hour profile and patient-requested boluses (0.05-25 units). It receives CGM glucose readings every 5 minutes and suspends basal delivery below 70 mg/dL. It displays reservoir, battery and last-bolus information, detects occlusions, warns before battery or reservoir depletion, limits over-delivery under a single fault through an independent monitor, and accepts commands only from paired devices. Software is developed per IEC 62304 class C.",
 "boundary": [
  "Inside: PumpController, DeliveryMechanism, DeliveryMonitor, OcclusionDetector, ReservoirMonitor, BatteryMonitor, UserInterface, WirelessInterface, PairingManager",
  "Outside (external): Patient, CGM (continuous glucose monitor), PairedDevice (e.g. remote controller or smartphone)",
  "Outside: infusion set and cannula, insulin cartridge consumable, clinician programming tools other than paired devices"
 ],
 "components": [
  {
   "name": "PumpController",
   "usage_name": "pumpController",
   "description": "Main control software. Holds the 24-hour basal profile, schedules basal delivery, validates and executes bolus requests, applies the CGM low-glucose suspend, and issues alarms and warnings. Developed to IEC 62304 class C.",
   "ports": [
    {
     "name": "deliveryCmdPort",
     "port_type": "DeliveryCommandPort",
     "direction": "out",
     "items": [
      "DeliveryCommand"
     ]
    },
    {
     "name": "uiPort",
     "port_type": "UiPort",
     "direction": "inout",
     "items": [
      "DisplayData",
      "BolusRequest",
      "AlarmSignal"
     ]
    },
    {
     "name": "glucosePort",
     "port_type": "GlucoseDataPort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "statusPort",
     "port_type": "StatusPort",
     "direction": "in",
     "items": [
      "ReservoirStatus",
      "BatteryStatus",
      "OcclusionEvent"
     ]
    },
    {
     "name": "monitorPort",
     "port_type": "MonitorPort",
     "direction": "inout",
     "items": [
      "DeliveryPlan",
      "DeliveryFaultEvent"
     ]
    },
    {
     "name": "commandPort",
     "port_type": "RemoteCommandPort",
     "direction": "in",
     "items": [
      "AuthenticatedCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "basalProfileDuration",
     "type": "DurationValue",
     "value": "24",
     "unit": "hour",
     "source_requirement": "IP-01"
    },
    {
     "name": "minBolus",
     "type": "Real",
     "value": "0.05",
     "unit": "units",
     "source_requirement": "IP-02"
    },
    {
     "name": "maxBolus",
     "type": "Real",
     "value": "25",
     "unit": "units",
     "source_requirement": "IP-02"
    },
    {
     "name": "suspendThreshold",
     "type": "Real",
     "value": "70",
     "unit": "mg/dL",
     "source_requirement": "IP-04"
    },
    {
     "name": "depletionWarningLeadTime",
     "type": "DurationValue",
     "value": "4",
     "unit": "hour",
     "source_requirement": "IP-09"
    }
   ],
   "external": false
  },
  {
   "name": "DeliveryMechanism",
   "usage_name": "deliveryMechanism",
   "description": "Motor, drive and plunger that physically deliver insulin from the reservoir in commanded increments.",
   "ports": [
    {
     "name": "deliveryCmdPort",
     "port_type": "DeliveryCommandPort",
     "direction": "in",
     "items": [
      "DeliveryCommand"
     ]
    },
    {
     "name": "motionPort",
     "port_type": "DeliveryFeedbackPort",
     "direction": "out",
     "items": [
      "DeliveryFeedback"
     ]
    }
   ],
   "attributes": [
    {
     "name": "bolusAccuracy",
     "type": "Real",
     "value": "5",
     "unit": "%",
     "source_requirement": "IP-08"
    },
    {
     "name": "accuracyMinBolus",
     "type": "Real",
     "value": "1",
     "unit": "unit",
     "source_requirement": "IP-08"
    }
   ],
   "external": false
  },
  {
   "name": "DeliveryMonitor",
   "usage_name": "deliveryMonitor",
   "description": "Independent safety monitor that cross-checks delivered volume (from drive feedback) against the plan and stops delivery on discrepancy, limiting single-fault over-delivery.",
   "ports": [
    {
     "name": "feedbackPort",
     "port_type": "DeliveryFeedbackPort",
     "direction": "in",
     "items": [
      "DeliveryFeedback"
     ]
    },
    {
     "name": "monitorPort",
     "port_type": "MonitorPort",
     "direction": "inout",
     "items": [
      "DeliveryPlan",
      "DeliveryFaultEvent"
     ]
    },
    {
     "name": "haltPort",
     "port_type": "HaltPort",
     "direction": "out",
     "items": [
      "HaltSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxOverDelivery",
     "type": "Real",
     "value": "0.5",
     "unit": "units",
     "source_requirement": "IP-07"
    }
   ],
   "external": false
  },
  {
   "name": "OcclusionDetector",
   "usage_name": "occlusionDetector",
   "description": "Detects blockage in the delivery path from drive/pressure sensing and reports an occlusion event.",
   "ports": [
    {
     "name": "occlusionOut",
     "port_type": "StatusPort",
     "direction": "out",
     "items": [
      "OcclusionEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxMissedInsulin",
     "type": "Real",
     "value": "1",
     "unit": "unit",
     "source_requirement": "IP-06"
    }
   ],
   "external": false
  },
  {
   "name": "ReservoirMonitor",
   "usage_name": "reservoirMonitor",
   "description": "Measures remaining insulin in the reservoir and reports it.",
   "ports": [
    {
     "name": "reservoirOut",
     "port_type": "StatusPort",
     "direction": "out",
     "items": [
      "ReservoirStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BatteryMonitor",
   "usage_name": "batteryMonitor",
   "description": "Measures battery state and estimated remaining runtime and reports it.",
   "ports": [
    {
     "name": "batteryOut",
     "port_type": "StatusPort",
     "direction": "out",
     "items": [
      "BatteryStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "UserInterface",
   "usage_name": "userInterface",
   "description": "Display, buttons and alarm annunciator (audible/vibration). Shows remaining insulin, battery status and last bolus, accepts bolus requests, and presents alarms and warnings.",
   "ports": [
    {
     "name": "uiPort",
     "port_type": "UiPort",
     "direction": "inout",
     "items": [
      "DisplayData",
      "BolusRequest",
      "AlarmSignal"
     ]
    },
    {
     "name": "patientPort",
     "port_type": "PatientInteractionPort",
     "direction": "inout",
     "items": [
      "PatientInput",
      "PatientOutput"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WirelessInterface",
   "usage_name": "wirelessInterface",
   "description": "Radio link to the CGM and to paired devices. Forwards CGM glucose readings and passes remote commands only after authentication by the PairingManager.",
   "ports": [
    {
     "name": "cgmLink",
     "port_type": "CgmLinkPort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "remoteLink",
     "port_type": "RemoteLinkPort",
     "direction": "inout",
     "items": [
      "RemoteCommandFrame"
     ]
    },
    {
     "name": "glucosePort",
     "port_type": "GlucoseDataPort",
     "direction": "out",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "authPort",
     "port_type": "AuthPort",
     "direction": "inout",
     "items": [
      "RemoteCommandFrame",
      "AuthenticatedCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "glucoseReadingInterval",
     "type": "DurationValue",
     "value": "5",
     "unit": "minute",
     "source_requirement": "IP-03"
    }
   ],
   "external": false
  },
  {
   "name": "PairingManager",
   "usage_name": "pairingManager",
   "description": "Stores pairing credentials and verifies that each incoming command originates from a paired device; rejects all others.",
   "ports": [
    {
     "name": "authPort",
     "port_type": "AuthPort",
     "direction": "inout",
     "items": [
      "RemoteCommandFrame",
      "AuthenticatedCommand"
     ]
    },
    {
     "name": "commandPort",
     "port_type": "RemoteCommandPort",
     "direction": "out",
     "items": [
      "AuthenticatedCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Patient",
   "usage_name": "patient",
   "description": "Person wearing the pump; requests boluses and reads the display and alarms.",
   "ports": [
    {
     "name": "patientPort",
     "port_type": "PatientInteractionPort",
     "direction": "inout",
     "items": [
      "PatientInput",
      "PatientOutput"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Cgm",
   "usage_name": "cgm",
   "description": "External continuous glucose monitor that transmits glucose readings.",
   "ports": [
    {
     "name": "cgmLink",
     "port_type": "CgmLinkPort",
     "direction": "out",
     "items": [
      "GlucoseReading"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PairedDevice",
   "usage_name": "pairedDevice",
   "description": "External paired device (e.g. remote controller or smartphone) that sends commands.",
   "ports": [
    {
     "name": "remoteLink",
     "port_type": "RemoteLinkPort",
     "direction": "inout",
     "items": [
      "RemoteCommandFrame"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "DeliveryCommandPort",
  "DeliveryFeedbackPort",
  "UiPort",
  "GlucoseDataPort",
  "StatusPort",
  "MonitorPort",
  "HaltPort",
  "RemoteCommandPort",
  "CgmLinkPort",
  "RemoteLinkPort",
  "AuthPort",
  "PatientInteractionPort"
 ],
 "interfaces": [
  "DeliveryCommandInterface",
  "DeliveryFeedbackInterface",
  "UiInterface",
  "GlucoseDataInterface",
  "StatusInterface",
  "MonitorInterface",
  "HaltInterface",
  "RemoteCommandInterface",
  "CgmLinkInterface",
  "RemoteLinkInterface",
  "AuthInterface",
  "PatientInteractionInterface"
 ],
 "connections": [
  {
   "name": "controllerToMechanism",
   "source": "pumpController.deliveryCmdPort",
   "target": "deliveryMechanism.deliveryCmdPort",
   "interface": "DeliveryCommandInterface",
   "description": "Basal and bolus delivery commands."
  },
  {
   "name": "mechanismToMonitor",
   "source": "deliveryMechanism.motionPort",
   "target": "deliveryMonitor.feedbackPort",
   "interface": "DeliveryFeedbackInterface",
   "description": "Drive position feedback for independent verification of delivered volume."
  },
  {
   "name": "controllerMonitorLink",
   "source": "pumpController.monitorPort",
   "target": "deliveryMonitor.monitorPort",
   "interface": "MonitorInterface",
   "description": "Delivery plan to monitor, fault events back to controller."
  },
  {
   "name": "monitorHalt",
   "source": "deliveryMonitor.haltPort",
   "target": "deliveryMechanism.deliveryCmdPort",
   "interface": "HaltInterface",
   "description": "Independent halt path (assumed hardware-level cut-off) used on detected discrepancy."
  },
  {
   "name": "controllerUi",
   "source": "pumpController.uiPort",
   "target": "userInterface.uiPort",
   "interface": "UiInterface",
   "description": "Display data and alarms to UI; bolus requests to controller."
  },
  {
   "name": "wirelessToController",
   "source": "wirelessInterface.glucosePort",
   "target": "pumpController.glucosePort",
   "interface": "GlucoseDataInterface",
   "description": "CGM readings every 5 minutes."
  },
  {
   "name": "occlusionToController",
   "source": "occlusionDetector.occlusionOut",
   "target": "pumpController.statusPort",
   "interface": "StatusInterface",
   "description": "Occlusion events."
  },
  {
   "name": "reservoirToController",
   "source": "reservoirMonitor.reservoirOut",
   "target": "pumpController.statusPort",
   "interface": "StatusInterface",
   "description": "Remaining insulin."
  },
  {
   "name": "batteryToController",
   "source": "batteryMonitor.batteryOut",
   "target": "pumpController.statusPort",
   "interface": "StatusInterface",
   "description": "Battery status."
  },
  {
   "name": "wirelessToPairing",
   "source": "wirelessInterface.authPort",
   "target": "pairingManager.authPort",
   "interface": "AuthInterface",
   "description": "Incoming command frames for authentication; authenticated result returned."
  },
  {
   "name": "pairingToController",
   "source": "pairingManager.commandPort",
   "target": "pumpController.commandPort",
   "interface": "RemoteCommandInterface",
   "description": "Only commands from paired devices reach the controller."
  },
  {
   "name": "cgmToWireless",
   "source": "cgm.cgmLink",
   "target": "wirelessInterface.cgmLink",
   "interface": "CgmLinkInterface",
   "description": "Wireless CGM glucose data."
  },
  {
   "name": "pairedDeviceToWireless",
   "source": "pairedDevice.remoteLink",
   "target": "wirelessInterface.remoteLink",
   "interface": "RemoteLinkInterface",
   "description": "Wireless commands from external devices."
  },
  {
   "name": "patientToUi",
   "source": "patient.patientPort",
   "target": "userInterface.patientPort",
   "interface": "PatientInteractionInterface",
   "description": "Patient input and output via display, buttons and alarms."
  }
 ],
 "allocations": [
  {
   "requirement_id": "IP-01",
   "components": [
    "pumpController"
   ],
   "rationale": "The controller stores the 24-hour profile and schedules basal commands; the mechanism only executes commands."
  },
  {
   "requirement_id": "IP-02",
   "components": [
    "pumpController"
   ],
   "rationale": "The controller validates bolus requests against the 0.05-25 unit range and commands delivery."
  },
  {
   "requirement_id": "IP-03",
   "components": [
    "wirelessInterface"
   ],
   "rationale": "The wireless interface receives CGM readings at the 5-minute interval and forwards them."
  },
  {
   "requirement_id": "IP-04",
   "components": [
    "pumpController"
   ],
   "rationale": "The controller compares glucose with the 70 mg/dL threshold and suspends basal commands."
  },
  {
   "requirement_id": "IP-05",
   "components": [
    "userInterface"
   ],
   "rationale": "The UI presents remaining insulin, battery status and last bolus, based on data from the controller and monitors."
  },
  {
   "requirement_id": "IP-06",
   "components": [
    "occlusionDetector"
   ],
   "rationale": "The occlusion detector senses blockage and must raise the event early enough to limit missed insulin to 1 unit."
  },
  {
   "requirement_id": "IP-07",
   "components": [
    "deliveryMonitor"
   ],
   "rationale": "The independent monitor limits single-fault over-delivery to 0.5 units."
  },
  {
   "requirement_id": "IP-08",
   "components": [
    "deliveryMechanism"
   ],
   "rationale": "Delivery accuracy is determined by the drive mechanism."
  },
  {
   "requirement_id": "IP-09",
   "components": [
    "pumpController"
   ],
   "rationale": "The controller evaluates reservoir and battery status and predicts depletion to warn at least 4 hours ahead, using monitor data."
  },
  {
   "requirement_id": "IP-10",
   "components": [
    "pairingManager"
   ],
   "rationale": "The pairing manager authenticates the source of every command and rejects unpaired devices."
  },
  {
   "requirement_id": "IP-11",
   "components": [
    "pumpController",
    "deliveryMonitor",
    "pairingManager"
   ],
   "rationale": "Safety-critical software items are developed per IEC 62304 class C; this is a process requirement applying to all pump software, represented by the main software-bearing safety components."
  }
 ],
 "verifications": [
  {
   "name": "basalProfileTest",
   "requirement_ids": [
    "IP-01"
   ],
   "method": "test",
   "description": "Program a 24-hour profile and verify delivered rates across the full 24 hours."
  },
  {
   "name": "bolusRangeTest",
   "requirement_ids": [
    "IP-02"
   ],
   "method": "test",
   "description": "Request boluses at 0.05 and 25 units and just outside the range; verify acceptance and rejection."
  },
  {
   "name": "cgmReceptionTest",
   "requirement_ids": [
    "IP-03"
   ],
   "method": "test",
   "description": "Feed simulated CGM readings and verify reception every 5 minutes."
  },
  {
   "name": "lowGlucoseSuspendTest",
   "requirement_ids": [
    "IP-04"
   ],
   "method": "test",
   "description": "Inject glucose values around 70 mg/dL and verify basal suspension below the threshold."
  },
  {
   "name": "displayInspection",
   "requirement_ids": [
    "IP-05"
   ],
   "method": "demonstration",
   "description": "Demonstrate display of remaining insulin, battery status and last bolus."
  },
  {
   "name": "occlusionTest",
   "requirement_ids": [
    "IP-06"
   ],
   "method": "test",
   "description": "Create an occlusion at various rates and measure undelivered insulin at alarm time (<= 1 unit)."
  },
  {
   "name": "singleFaultOverdeliveryAnalysis",
   "requirement_ids": [
    "IP-07"
   ],
   "method": "analysis",
   "description": "FMEA/FTA plus fault injection testing to show over-delivery <= 0.5 units for any single fault."
  },
  {
   "name": "bolusAccuracyTest",
   "requirement_ids": [
    "IP-08"
   ],
   "method": "test",
   "description": "Gravimetric measurement of bolus volumes of 1 unit or more; verify within ±5 %."
  },
  {
   "name": "depletionWarningTest",
   "requirement_ids": [
    "IP-09"
   ],
   "method": "test",
   "description": "Simulate battery and reservoir drain and verify the warning is raised at least 4 hours before depletion."
  },
  {
   "name": "pairingSecurityTest",
   "requirement_ids": [
    "IP-10"
   ],
   "method": "test",
   "description": "Send commands from paired and unpaired devices; verify only paired ones are executed."
  },
  {
   "name": "softwareProcessAudit",
   "requirement_ids": [
    "IP-11"
   ],
   "method": "inspection",
   "description": "Audit lifecycle documentation, risk management and verification records against IEC 62304 class C."
  }
 ],
 "assumptions": [
  "The CGM transmits wirelessly and the pump receives the readings through the same radio subsystem used for paired devices.",
  "Paired devices (e.g. remote controller, smartphone) are external; pairing procedure details (e.g. cryptographic scheme) are not specified.",
  "Single-fault tolerance for over-delivery is achieved by an independent DeliveryMonitor with feedback from the drive and a hardware-level halt path.",
  "Occlusion detection is a separate sensing component reporting to the controller; the sensing technique (pressure or drive force) is not decided.",
  "Depletion warnings (IP-09) are computed in the PumpController from reservoir and battery status; the prediction algorithm is not specified.",
  "The last bolus information shown on the display is retained by the PumpController and sent to the UserInterface as DisplayData.",
  "Alarms (occlusion, depletion warnings) are annunciated through the UserInterface; the alarm modality is not specified.",
  "IEC 62304 class C is a process requirement allocated to the main software-bearing safety components; in practice it applies to all pump software.",
  "Bolus requests come from the on-pump UI; remote bolus requests from paired devices arrive as authenticated commands via the PairingManager.",
  "The mechanism needs motion feedback sensors (e.g. encoder) to enable independent delivery verification; the monitor halts delivery via an independent path to the mechanism.",
  "The CGM glucose reading is assumed valid; handling of lost or stale CGM data is not specified and is not modelled.",
  "The monitor halt connection targets the mechanism's command port for simplicity; a dedicated halt port on the mechanism may be introduced in detailed design.",
  "[consistency] component reservoirMonitor satisfies no requirement (possibly unnecessary)",
  "[consistency] component batteryMonitor satisfies no requirement (possibly unnecessary)"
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

