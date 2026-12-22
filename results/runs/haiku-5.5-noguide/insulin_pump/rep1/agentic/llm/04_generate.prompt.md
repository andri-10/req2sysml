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
    "source_quote": "programmable 24-hour profile",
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
  "type": "non-functional",
  "subtype": "performance",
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
  "normalized_text": "The pump shall suspend basal delivery when the CGM glucose value is below 70 mg/dL.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "CGM glucose value (suspension trigger)",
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
    "parameter": "missed insulin volume (at time of alarm)",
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
  "normalized_text": "The pump shall ensure that a single fault does not result in delivery of more than 0.5 units of insulin above the programmed amount.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "over-delivery above programmed amount due to a single fault",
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
  "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with delivery accuracy within \u00b15 %.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "delivery accuracy",
    "operator": "\u00b1",
    "value": "5",
    "unit": "%",
    "source_quote": "within \u00b15 %",
    "verified_in_source": true
   },
   {
    "parameter": "bolus volume",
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
    "source_quote": "at least 4 hours before",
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
  "normalized_text": "The pump software shall be developed in accordance with IEC 62304 class C.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "InsulinPump",
 "description": "A wearable insulin pump that delivers basal insulin from a programmable 24-hour profile and patient-requested boluses, suspends basal delivery when CGM glucose falls below 70 mg/dL, and monitors itself for occlusion, over-delivery, and resource depletion. Software controllers command an insulin delivery driver, while an independent safety monitor checks delivered against programmed insulin and can interlock the driver. The pump receives CGM readings and accepts commands only from paired devices. The architecture is minimal and requirement-driven: each component realises one or two requirements.",
 "boundary": [
  "Inside: InsulinPump and its internal components (BasalDeliveryController, BolusController, InsulinDeliveryDriver, OcclusionMonitor, SafetyMonitor, CgmInterface, ResourceMonitor, PumpUserInterface, CommandGateway)",
  "Outside: Patient (provides bolus requests and reads display), CgmSensor (produces glucose readings), PairedDevice (sends commands to the pump)",
  "Outside: the insulin reservoir, infusion set and patient body, which are physical elements acted on by the driver but not modelled as components",
  "Outside: the IEC 62304 development process and organisation, which constrain how the software is built but are not architectural elements"
 ],
 "components": [
  {
   "name": "InsulinPump",
   "usage_name": "insulinPump",
   "description": "Root logical system of interest. Owns the pump software and the process obligation to develop it to IEC 62304 class C.",
   "ports": [],
   "attributes": [
    {
     "name": "softwareSafetyClass",
     "type": "String",
     "value": "IEC 62304 class C",
     "source_requirement": "IP-11"
    }
   ],
   "external": false
  },
  {
   "name": "BasalDeliveryController",
   "usage_name": "basalDeliveryController",
   "description": "Computes the basal dose rate from the programmed 24-hour profile and suspends basal delivery when the CGM glucose value is below threshold.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "glucoseIn",
     "port_type": "GlucosePort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "doseOut",
     "port_type": "DosePort",
     "direction": "out",
     "items": [
      "DoseCommand"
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
     "name": "suspendGlucoseThreshold",
     "type": "Real",
     "value": "70",
     "unit": "mg/dL",
     "source_requirement": "IP-04"
    }
   ],
   "external": false
  },
  {
   "name": "BolusController",
   "usage_name": "bolusController",
   "description": "Validates patient bolus requests and paired-device bolus commands against the permitted range, issues bolus dose commands, and keeps the last bolus record for display.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "userIn",
     "port_type": "PatientInterfacePort",
     "direction": "in",
     "items": [
      "PatientInput"
     ]
    },
    {
     "name": "commandIn",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "doseOut",
     "port_type": "DosePort",
     "direction": "out",
     "items": [
      "DoseCommand"
     ]
    },
    {
     "name": "displayOut",
     "port_type": "PatientInterfacePort",
     "direction": "out",
     "items": [
      "DisplayData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minBolusDose",
     "type": "Real",
     "value": "0.05",
     "unit": "unit",
     "source_requirement": "IP-02"
    },
    {
     "name": "maxBolusDose",
     "type": "Real",
     "value": "25",
     "unit": "unit",
     "source_requirement": "IP-02"
    }
   ],
   "external": false
  },
  {
   "name": "InsulinDeliveryDriver",
   "usage_name": "insulinDeliveryDriver",
   "description": "Drives the plunger or pump mechanism to deliver commanded basal and bolus doses. Reports delivered and programmed amounts, pressure, and reservoir and battery levels, and stops when interlocked.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "basalIn",
     "port_type": "DosePort",
     "direction": "in",
     "items": [
      "DoseCommand"
     ]
    },
    {
     "name": "bolusIn",
     "port_type": "DosePort",
     "direction": "in",
     "items": [
      "DoseCommand"
     ]
    },
    {
     "name": "interlockIn",
     "port_type": "InterlockPort",
     "direction": "in",
     "items": [
      "SafetyInterlock"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "DeliveryStatusPort",
     "direction": "out",
     "items": [
      "DeliveryStatus"
     ]
    },
    {
     "name": "resourceOut",
     "port_type": "ResourceLevelPort",
     "direction": "out",
     "items": [
      "ResourceLevel"
     ]
    }
   ],
   "attributes": [
    {
     "name": "deliveryAccuracyTolerance",
     "type": "Real",
     "value": "5",
     "unit": "%",
     "source_requirement": "IP-08"
    },
    {
     "name": "minAccurateBolusVolume",
     "type": "Real",
     "value": "1",
     "unit": "unit",
     "source_requirement": "IP-08"
    }
   ],
   "external": false
  },
  {
   "name": "OcclusionMonitor",
   "usage_name": "occlusionMonitor",
   "description": "Detects occlusion from the delivery pressure reported by the driver and raises an alarm before more than 1 unit of insulin is missed.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "statusIn",
     "port_type": "DeliveryStatusPort",
     "direction": "in",
     "items": [
      "DeliveryStatus"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlertPort",
     "direction": "out",
     "items": [
      "Alert"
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
   "name": "SafetyMonitor",
   "usage_name": "safetyMonitor",
   "description": "Independent monitor that compares delivered insulin with programmed insulin from driver status. It interlocks the driver if a single fault would cause over-delivery above the limit.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "statusIn",
     "port_type": "DeliveryStatusPort",
     "direction": "in",
     "items": [
      "DeliveryStatus"
     ]
    },
    {
     "name": "interlockOut",
     "port_type": "InterlockPort",
     "direction": "out",
     "items": [
      "SafetyInterlock"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxSingleFaultOverDelivery",
     "type": "Real",
     "value": "0.5",
     "unit": "unit",
     "source_requirement": "IP-07"
    }
   ],
   "external": false
  },
  {
   "name": "CgmInterface",
   "usage_name": "cgmInterface",
   "description": "Receives glucose readings from the CgmSensor at the 5-minute sampling interval and forwards them to the basal controller.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "cgmIn",
     "port_type": "GlucosePort",
     "direction": "in",
     "items": [
      "GlucoseReading"
     ]
    },
    {
     "name": "glucoseOut",
     "port_type": "GlucosePort",
     "direction": "out",
     "items": [
      "GlucoseReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "glucoseSamplePeriod",
     "type": "DurationValue",
     "value": "5",
     "unit": "minutes",
     "source_requirement": "IP-03"
    }
   ],
   "external": false
  },
  {
   "name": "ResourceMonitor",
   "usage_name": "resourceMonitor",
   "description": "Watches battery and reservoir levels and raises a warning at least 4 hours before either is depleted.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "levelIn",
     "port_type": "ResourceLevelPort",
     "direction": "in",
     "items": [
      "ResourceLevel"
     ]
    },
    {
     "name": "alertOut",
     "port_type": "AlertPort",
     "direction": "out",
     "items": [
      "Alert"
     ]
    }
   ],
   "attributes": [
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
   "name": "PumpUserInterface",
   "usage_name": "pumpUserInterface",
   "description": "Presents remaining insulin, battery status, last bolus and alarms to the patient, and relays bolus requests from the patient.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "patientIn",
     "port_type": "PatientInterfacePort",
     "direction": "inout",
     "items": [
      "PatientInput",
      "DisplayData"
     ]
    },
    {
     "name": "bolusOut",
     "port_type": "PatientInterfacePort",
     "direction": "out",
     "items": [
      "PatientInput"
     ]
    },
    {
     "name": "bolusDataIn",
     "port_type": "PatientInterfacePort",
     "direction": "in",
     "items": [
      "DisplayData"
     ]
    },
    {
     "name": "resourceIn",
     "port_type": "ResourceLevelPort",
     "direction": "in",
     "items": [
      "ResourceLevel"
     ]
    },
    {
     "name": "occlusionAlertIn",
     "port_type": "AlertPort",
     "direction": "in",
     "items": [
      "Alert"
     ]
    },
    {
     "name": "resourceAlertIn",
     "port_type": "AlertPort",
     "direction": "in",
     "items": [
      "Alert"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CommandGateway",
   "usage_name": "commandGateway",
   "description": "Accepts commands only from paired devices and routes accepted commands to the controllers. Rejects commands from unpaired sources.",
   "parent": "insulinPump",
   "ports": [
    {
     "name": "externalIn",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Patient",
   "usage_name": "patient",
   "description": "External actor who requests boluses, programs the profile and reads the display.",
   "ports": [
    {
     "name": "patientPort",
     "port_type": "PatientInterfacePort",
     "direction": "inout",
     "items": [
      "PatientInput",
      "DisplayData"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CgmSensor",
   "usage_name": "cgmSensor",
   "description": "External continuous glucose monitor that produces glucose readings.",
   "ports": [
    {
     "name": "glucoseOut",
     "port_type": "GlucosePort",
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
   "description": "External paired device, such as a controller or phone, that sends commands to the pump.",
   "ports": [
    {
     "name": "commandOut",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "GlucosePort",
  "DosePort",
  "DeliveryStatusPort",
  "AlertPort",
  "PatientInterfacePort",
  "ResourceLevelPort",
  "CommandPort",
  "InterlockPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "cgmLink",
   "source": "cgmSensor.glucoseOut",
   "target": "cgmInterface.cgmIn",
   "description": "CGM glucose readings enter the pump."
  },
  {
   "name": "glucoseFeed",
   "source": "cgmInterface.glucoseOut",
   "target": "basalDeliveryController.glucoseIn",
   "description": "Validated glucose readings feed the low-glucose suspension logic."
  },
  {
   "name": "patientLink",
   "source": "patient.patientPort",
   "target": "pumpUserInterface.patientIn",
   "description": "Patient interaction with the pump UI."
  },
  {
   "name": "bolusRequest",
   "source": "pumpUserInterface.bolusOut",
   "target": "bolusController.userIn",
   "description": "Patient bolus requests are passed to the bolus controller."
  },
  {
   "name": "bolusHistory",
   "source": "bolusController.displayOut",
   "target": "pumpUserInterface.bolusDataIn",
   "description": "Last-bolus record for display."
  },
  {
   "name": "pairedLink",
   "source": "pairedDevice.commandOut",
   "target": "commandGateway.externalIn",
   "description": "Commands from paired devices enter the pump."
  },
  {
   "name": "commandRoute",
   "source": "commandGateway.commandOut",
   "target": "bolusController.commandIn",
   "description": "Accepted commands are routed to the bolus controller."
  },
  {
   "name": "basalDose",
   "source": "basalDeliveryController.doseOut",
   "target": "insulinDeliveryDriver.basalIn",
   "description": "Basal dose commands to the driver."
  },
  {
   "name": "bolusDose",
   "source": "bolusController.doseOut",
   "target": "insulinDeliveryDriver.bolusIn",
   "description": "Bolus dose commands to the driver."
  },
  {
   "name": "interlockCommand",
   "source": "safetyMonitor.interlockOut",
   "target": "insulinDeliveryDriver.interlockIn",
   "description": "Safety interlock that stops driver delivery on over-delivery."
  },
  {
   "name": "statusToOcclusion",
   "source": "insulinDeliveryDriver.statusOut",
   "target": "occlusionMonitor.statusIn",
   "description": "Pressure and delivery status for occlusion detection."
  },
  {
   "name": "statusToSafety",
   "source": "insulinDeliveryDriver.statusOut",
   "target": "safetyMonitor.statusIn",
   "description": "Delivered and programmed amounts for independent over-delivery monitoring."
  },
  {
   "name": "occlusionAlarm",
   "source": "occlusionMonitor.alarmOut",
   "target": "pumpUserInterface.occlusionAlertIn",
   "description": "Occlusion alarm presented to the patient."
  },
  {
   "name": "resourceToMonitor",
   "source": "insulinDeliveryDriver.resourceOut",
   "target": "resourceMonitor.levelIn",
   "description": "Battery and reservoir levels to the resource monitor."
  },
  {
   "name": "resourceToUi",
   "source": "insulinDeliveryDriver.resourceOut",
   "target": "pumpUserInterface.resourceIn",
   "description": "Remaining insulin and battery status for display."
  },
  {
   "name": "resourceAlarm",
   "source": "resourceMonitor.alertOut",
   "target": "pumpUserInterface.resourceAlertIn",
   "description": "Depletion warning presented to the patient."
  }
 ],
 "allocations": [
  {
   "requirement_id": "IP-01",
   "components": [
    "basalDeliveryController"
   ],
   "rationale": "Computes the basal rate from the 24-hour programmable profile."
  },
  {
   "requirement_id": "IP-02",
   "components": [
    "bolusController"
   ],
   "rationale": "Validates requested bolus doses against the 0.05 to 25 unit range."
  },
  {
   "requirement_id": "IP-03",
   "components": [
    "cgmInterface"
   ],
   "rationale": "Owns the CGM link and the 5-minute reading interval."
  },
  {
   "requirement_id": "IP-04",
   "components": [
    "basalDeliveryController"
   ],
   "rationale": "Suspends basal delivery when glucose is below 70 mg/dL."
  },
  {
   "requirement_id": "IP-05",
   "components": [
    "pumpUserInterface"
   ],
   "rationale": "Displays remaining insulin, battery status and last bolus."
  },
  {
   "requirement_id": "IP-06",
   "components": [
    "occlusionMonitor"
   ],
   "rationale": "Detects occlusion from pressure and alarms before more than 1 unit is missed."
  },
  {
   "requirement_id": "IP-07",
   "components": [
    "safetyMonitor"
   ],
   "rationale": "Independent monitor that limits single-fault over-delivery to 0.5 units via interlock."
  },
  {
   "requirement_id": "IP-08",
   "components": [
    "insulinDeliveryDriver"
   ],
   "rationale": "Mechanism-level delivery accuracy within ±5 % for boluses of 1 unit or more."
  },
  {
   "requirement_id": "IP-09",
   "components": [
    "resourceMonitor"
   ],
   "rationale": "Warns at least 4 hours before battery or reservoir depletion."
  },
  {
   "requirement_id": "IP-10",
   "components": [
    "commandGateway"
   ],
   "rationale": "Accepts commands only from paired devices."
  },
  {
   "requirement_id": "IP-11",
   "components": [
    "insulinPump"
   ],
   "rationale": "Process obligation for the complete pump software, held at the root."
  }
 ],
 "verifications": [
  {
   "name": "verifyBasalProfile",
   "requirement_ids": [
    "IP-01"
   ],
   "method": "test",
   "description": "Load a 24-hour profile and confirm the delivered basal rate per hour matches the programmed profile."
  },
  {
   "name": "verifyBolusRange",
   "requirement_ids": [
    "IP-02"
   ],
   "method": "test",
   "description": "Request boluses at 0.049, 0.05, 25 and 25.01 units and confirm acceptance only within range."
  },
  {
   "name": "verifyCgmInterval",
   "requirement_ids": [
    "IP-03"
   ],
   "method": "test",
   "description": "Feed CGM readings and confirm the pump samples every 5 minutes."
  },
  {
   "name": "verifyLowGlucoseSuspend",
   "requirement_ids": [
    "IP-04"
   ],
   "method": "test",
   "description": "Inject glucose values at 69, 70 and 71 mg/dL and confirm basal delivery is suspended below 70 mg/dL."
  },
  {
   "name": "verifyDisplay",
   "requirement_ids": [
    "IP-05"
   ],
   "method": "inspection",
   "description": "Inspect the UI screens to confirm remaining insulin, battery status and last bolus are shown."
  },
  {
   "name": "verifyOcclusionDetection",
   "requirement_ids": [
    "IP-06"
   ],
   "method": "analysis",
   "description": "Analyse worst-case delivery rate and detection latency to show alarm occurs before more than 1 unit is missed, then confirm with occlusion fault-injection tests."
  },
  {
   "name": "verifySingleFaultOverDelivery",
   "requirement_ids": [
    "IP-07"
   ],
   "method": "analysis",
   "description": "FMEA of single faults showing over-delivery is at most 0.5 units, supported by fault-injection tests of the interlock path."
  },
  {
   "name": "verifyDeliveryAccuracy",
   "requirement_ids": [
    "IP-08"
   ],
   "method": "test",
   "description": "Deliver boluses of 1 unit or more on a calibrated rig and confirm each is within ±5 % of the commanded volume."
  },
  {
   "name": "verifyDepletionWarning",
   "requirement_ids": [
    "IP-09"
   ],
   "method": "test",
   "description": "Simulate battery and reservoir depletion and confirm the warning is raised at least 4 hours before depletion."
  },
  {
   "name": "verifyPairingAccess",
   "requirement_ids": [
    "IP-10"
   ],
   "method": "test",
   "description": "Send commands from paired and unpaired devices and confirm only paired commands are accepted."
  },
  {
   "name": "verifyIec62304Process",
   "requirement_ids": [
    "IP-11"
   ],
   "method": "inspection",
   "description": "Audit the software development records for IEC 62304 class C compliance."
  }
 ],
 "assumptions": [
  "Battery level and reservoir level are measured within InsulinDeliveryDriver, which reports them through resourceOut. No separate power or reservoir sensing component is modelled.",
  "Occlusion pressure is sensed by the driver and reported in DeliveryStatus. The sensor is not modelled as a separate component.",
  "Basal suspension is implemented by BasalDeliveryController withholding basal dose commands. The driver is not required to know why delivery stopped.",
  "The SafetyMonitor is assumed to be independent of the controllers, in software or hardware, so that a single fault in a controller cannot disable it. Its independence mechanism is not specified in the requirements.",
  "The SafetyMonitor compares delivered against programmed insulin using the DeliveryStatus reported by the driver. Interlock stops further driver delivery.",
  "Basal profile programming is assumed to be entered through PumpUserInterface or a paired device. The programming path is not specified in the requirements.",
  "The pairing protocol (how a device becomes paired) is out of scope. CommandGateway enforces only that commands come from paired devices.",
  "The CGM link and the paired-device link are assumed to be wireless. Their technology and latency are not specified.",
  "The occlusion alarm latency bound is assumed to be derived by analysis from the maximum basal and bolus delivery rates, which are not specified.",
  "Last-bolus history is assumed to be stored by BolusController and provided to the UI on request.",
  "IEC 62304 class C is interpreted as applying to the software components of InsulinPump. Its process obligations are allocated to the root component.",
  "Glucose units are mg/dL and insulin units are 'unit' as stated in the requirements. Unit conversion is not required."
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

