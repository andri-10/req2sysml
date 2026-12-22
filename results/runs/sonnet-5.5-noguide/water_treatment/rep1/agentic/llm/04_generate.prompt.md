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
  "id": "WT-1",
  "original_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
  "normalized_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-2",
  "original_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "normalized_text": "The system shall correct the hypochlorite dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual free chlorine at outlet",
    "operator": "=",
    "value": "0.3",
    "unit": "mg/L",
    "source_quote": "at 0.3 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-3",
  "original_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "normalized_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual chlorine low alarm threshold",
    "operator": "<",
    "value": "0.1",
    "unit": "mg/L",
    "source_quote": "below 0.1 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "residual chlorine high alarm threshold",
    "operator": ">",
    "value": "0.6",
    "unit": "mg/L",
    "source_quote": "above 0.6 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "alarm delay (duration out of range)",
    "operator": ">",
    "value": "5",
    "unit": "minutes",
    "source_quote": "for more than 5 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-4",
  "original_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
  "normalized_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "hypochlorite tank level warning threshold",
    "operator": "<",
    "value": "15",
    "unit": "%",
    "source_quote": "falls below 15 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-5",
  "original_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "normalized_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-6",
  "original_text": "Operators shall be able to switch between automatic and manual dosing on the local HMI.",
  "normalized_text": "The system shall allow operators to switch between automatic and manual dosing on the local HMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-7",
  "original_text": "Dosing shall stop automatically when the water flow is zero.",
  "normalized_text": "The system shall stop dosing automatically when the water flow is zero.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-8",
  "original_text": "The chlorine analyser shall have a measurement accuracy of \u00b10.02 mg/L.",
  "normalized_text": "The chlorine analyser shall have a measurement accuracy of \u00b10.02 mg/L.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "chlorine analyser measurement accuracy",
    "operator": "<=",
    "value": "\u00b10.02",
    "unit": "mg/L",
    "source_quote": "measurement accuracy of \u00b10.02 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-9",
  "original_text": "Remote access to the controller shall be protected according to IEC 62443 security level 2.",
  "normalized_text": "The system shall protect remote access to the controller according to IEC 62443 security level 2.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": [
   {
    "parameter": "IEC 62443 security level for remote access",
    "operator": "=",
    "value": "2",
    "unit": "",
    "source_quote": "IEC 62443 security level 2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-10",
  "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
  "normalized_text": "The system shall retain records of chlorine values for at least 3 years to meet drinking water regulations.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": [
   {
    "parameter": "chlorine record retention period",
    "operator": ">=",
    "value": "3",
    "unit": "years",
    "source_quote": "at least 3 years",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ChlorineDosingSystem",
 "description": "A local control system that doses sodium hypochlorite into a water treatment line. It measures water flow and doses proportionally (feed-forward), trims the dose with a feedback loop on outlet residual free chlorine (setpoint 0.3 mg/L), stops dosing at zero flow, supports automatic/manual mode selection on a local HMI, raises residual chlorine alarms and tank low-level warnings, forwards values and alarms to the utility SCADA, protects remote access per IEC 62443 SL2, and archives chlorine values for at least 3 years.",
 "boundary": [
  "Inside: flow meter, residual chlorine analyser, tank level sensor, dosing pump, dosing controller, alarm manager, local HMI, data historian, remote access gateway.",
  "Outside (external): the water pipeline/process, the hypochlorite tank as a physical vessel (only its level is sensed), the operator, the utility SCADA system, remote users/engineers."
 ],
 "components": [
  {
   "name": "FlowMeter",
   "usage_name": "flowMeter",
   "description": "Measures the water flow in the treatment line and provides it to the controller.",
   "ports": [
    {
     "name": "flowSignalOut",
     "port_type": "FlowSignalPort",
     "direction": "out",
     "items": [
      "FlowValue"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ChlorineAnalyser",
   "usage_name": "chlorineAnalyser",
   "description": "Measures residual free chlorine at the outlet.",
   "ports": [
    {
     "name": "chlorineSignalOut",
     "port_type": "ChlorineSignalPort",
     "direction": "out",
     "items": [
      "ChlorineValue"
     ]
    }
   ],
   "attributes": [
    {
     "name": "measurementAccuracy",
     "type": "Real",
     "value": "0.02",
     "unit": "mg/L",
     "source_requirement": "WT-8"
    }
   ],
   "external": false
  },
  {
   "name": "TankLevelSensor",
   "usage_name": "tankLevelSensor",
   "description": "Measures the fill level of the hypochlorite tank.",
   "ports": [
    {
     "name": "levelSignalOut",
     "port_type": "LevelSignalPort",
     "direction": "out",
     "items": [
      "TankLevelValue"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DosingPump",
   "usage_name": "dosingPump",
   "description": "Metering pump that injects hypochlorite at the commanded rate.",
   "ports": [
    {
     "name": "pumpCommandIn",
     "port_type": "PumpCommandPort",
     "direction": "in",
     "items": [
      "DoseRateCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DosingController",
   "usage_name": "dosingController",
   "description": "Controller (PLC) implementing flow-proportional dosing, residual chlorine trim to setpoint, zero-flow dosing stop, and auto/manual mode handling.",
   "ports": [
    {
     "name": "flowIn",
     "port_type": "FlowSignalPort",
     "direction": "in",
     "items": [
      "FlowValue"
     ]
    },
    {
     "name": "chlorineIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineValue"
     ]
    },
    {
     "name": "pumpCommandOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "DoseRateCommand"
     ]
    },
    {
     "name": "modeIn",
     "port_type": "OperatorInterfacePort",
     "direction": "in",
     "items": [
      "ModeSelection",
      "ManualDoseRate"
     ]
    },
    {
     "name": "processDataOut",
     "port_type": "ProcessDataPort",
     "direction": "out",
     "items": [
      "FlowValue",
      "ChlorineValue",
      "DosingStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "chlorineSetpoint",
     "type": "Real",
     "value": "0.3",
     "unit": "mg/L",
     "source_requirement": "WT-2"
    },
    {
     "name": "zeroFlowThreshold",
     "type": "Real",
     "value": "0",
     "source_requirement": "WT-7"
    }
   ],
   "external": false
  },
  {
   "name": "AlarmManager",
   "usage_name": "alarmManager",
   "description": "Evaluates residual chlorine against alarm limits with a time delay and tank level against the warning threshold; issues alarms and warnings.",
   "ports": [
    {
     "name": "chlorineIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineValue"
     ]
    },
    {
     "name": "levelIn",
     "port_type": "LevelSignalPort",
     "direction": "in",
     "items": [
      "TankLevelValue"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "AlarmEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "lowChlorineLimit",
     "type": "Real",
     "value": "0.1",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "highChlorineLimit",
     "type": "Real",
     "value": "0.6",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "alarmDelay",
     "type": "DurationValue",
     "value": "5",
     "unit": "min",
     "source_requirement": "WT-3"
    },
    {
     "name": "lowTankLevelLimit",
     "type": "Real",
     "value": "15",
     "unit": "%",
     "source_requirement": "WT-4"
    }
   ],
   "external": false
  },
  {
   "name": "LocalHmi",
   "usage_name": "localHmi",
   "description": "Local operator panel for auto/manual selection, display of values, and presentation of alarms and warnings (including tank low-level warning).",
   "ports": [
    {
     "name": "operatorCommandOut",
     "port_type": "OperatorInterfacePort",
     "direction": "out",
     "items": [
      "ModeSelection",
      "ManualDoseRate"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "AlarmEvent"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DataHistorian",
   "usage_name": "dataHistorian",
   "description": "Stores time-stamped chlorine values for regulatory retention.",
   "ports": [
    {
     "name": "processDataIn",
     "port_type": "ProcessDataPort",
     "direction": "in",
     "items": [
      "FlowValue",
      "ChlorineValue",
      "DosingStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "Real",
     "value": "3",
     "unit": "year",
     "source_requirement": "WT-10"
    }
   ],
   "external": false
  },
  {
   "name": "ScadaGateway",
   "usage_name": "scadaGateway",
   "description": "Communication interface that forwards measured values and alarms to the utility SCADA.",
   "ports": [
    {
     "name": "processDataIn",
     "port_type": "ProcessDataPort",
     "direction": "in",
     "items": [
      "FlowValue",
      "ChlorineValue",
      "DosingStatus"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "AlarmEvent"
     ]
    },
    {
     "name": "scadaLinkOut",
     "port_type": "ScadaLinkPort",
     "direction": "out",
     "items": [
      "ScadaTelemetry"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RemoteAccessGateway",
   "usage_name": "remoteAccessGateway",
   "description": "Secured entry point (authentication, encryption, access control) for remote access to the controller, compliant with IEC 62443 SL2.",
   "ports": [
    {
     "name": "remoteLink",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "RemoteSession"
     ]
    },
    {
     "name": "controllerAccessOut",
     "port_type": "OperatorInterfacePort",
     "direction": "out",
     "items": [
      "ModeSelection",
      "ManualDoseRate"
     ]
    }
   ],
   "attributes": [
    {
     "name": "securityLevel",
     "type": "Integer",
     "value": "2",
     "source_requirement": "WT-9"
    }
   ],
   "external": false
  },
  {
   "name": "UtilityScada",
   "usage_name": "utilityScada",
   "description": "External utility SCADA system receiving telemetry and alarms.",
   "ports": [
    {
     "name": "scadaLinkIn",
     "port_type": "ScadaLinkPort",
     "direction": "in",
     "items": [
      "ScadaTelemetry"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "RemoteEngineer",
   "usage_name": "remoteEngineer",
   "description": "External remote user accessing the controller.",
   "ports": [
    {
     "name": "remoteLinkOut",
     "port_type": "RemoteAccessPort",
     "direction": "inout",
     "items": [
      "RemoteSession"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "FlowSignalPort",
  "ChlorineSignalPort",
  "LevelSignalPort",
  "PumpCommandPort",
  "OperatorInterfacePort",
  "ProcessDataPort",
  "AlarmPort",
  "ScadaLinkPort",
  "RemoteAccessPort"
 ],
 "interfaces": [
  "FlowSignalInterface",
  "ChlorineSignalInterface",
  "LevelSignalInterface",
  "PumpCommandInterface",
  "OperatorInterface",
  "ProcessDataInterface",
  "AlarmInterface",
  "ScadaLinkInterface",
  "RemoteAccessInterface"
 ],
 "connections": [
  {
   "name": "flowToController",
   "source": "flowMeter.flowSignalOut",
   "target": "dosingController.flowIn",
   "interface": "FlowSignalInterface",
   "description": "Measured water flow to controller."
  },
  {
   "name": "chlorineToController",
   "source": "chlorineAnalyser.chlorineSignalOut",
   "target": "dosingController.chlorineIn",
   "interface": "ChlorineSignalInterface",
   "description": "Outlet residual chlorine to controller for trim."
  },
  {
   "name": "chlorineToAlarms",
   "source": "chlorineAnalyser.chlorineSignalOut",
   "target": "alarmManager.chlorineIn",
   "interface": "ChlorineSignalInterface",
   "description": "Outlet residual chlorine to alarm evaluation."
  },
  {
   "name": "levelToAlarms",
   "source": "tankLevelSensor.levelSignalOut",
   "target": "alarmManager.levelIn",
   "interface": "LevelSignalInterface",
   "description": "Tank level to warning evaluation."
  },
  {
   "name": "controllerToPump",
   "source": "dosingController.pumpCommandOut",
   "target": "dosingPump.pumpCommandIn",
   "interface": "PumpCommandInterface",
   "description": "Dose rate command."
  },
  {
   "name": "hmiToController",
   "source": "localHmi.operatorCommandOut",
   "target": "dosingController.modeIn",
   "interface": "OperatorInterface",
   "description": "Auto/manual selection and manual dose rate."
  },
  {
   "name": "remoteToController",
   "source": "remoteAccessGateway.controllerAccessOut",
   "target": "dosingController.modeIn",
   "interface": "OperatorInterface",
   "description": "Remote access path to controller, only via secured gateway."
  },
  {
   "name": "alarmsToHmi",
   "source": "alarmManager.alarmOut",
   "target": "localHmi.alarmIn",
   "interface": "AlarmInterface",
   "description": "Alarms and warnings shown to operator."
  },
  {
   "name": "alarmsToGateway",
   "source": "alarmManager.alarmOut",
   "target": "scadaGateway.alarmIn",
   "interface": "AlarmInterface",
   "description": "Alarms forwarded to SCADA."
  },
  {
   "name": "dataToGateway",
   "source": "dosingController.processDataOut",
   "target": "scadaGateway.processDataIn",
   "interface": "ProcessDataInterface",
   "description": "Measured values to SCADA gateway."
  },
  {
   "name": "dataToHistorian",
   "source": "dosingController.processDataOut",
   "target": "dataHistorian.processDataIn",
   "interface": "ProcessDataInterface",
   "description": "Values to long-term archive."
  },
  {
   "name": "gatewayToScada",
   "source": "scadaGateway.scadaLinkOut",
   "target": "utilityScada.scadaLinkIn",
   "interface": "ScadaLinkInterface",
   "description": "Telemetry and alarms to utility SCADA."
  },
  {
   "name": "remoteSession",
   "source": "remoteEngineer.remoteLinkOut",
   "target": "remoteAccessGateway.remoteLink",
   "interface": "RemoteAccessInterface",
   "description": "Remote session entering the system."
  }
 ],
 "allocations": [
  {
   "requirement_id": "WT-1",
   "components": [
    "dosingController",
    "flowMeter",
    "dosingPump"
   ],
   "rationale": "Controller computes flow-proportional dose from flow meter signal; pump executes it."
  },
  {
   "requirement_id": "WT-2",
   "components": [
    "dosingController"
   ],
   "rationale": "Feedback trim loop on analyser value runs in the controller."
  },
  {
   "requirement_id": "WT-3",
   "components": [
    "alarmManager"
   ],
   "rationale": "Threshold and 5-minute delay logic for residual chlorine alarms."
  },
  {
   "requirement_id": "WT-4",
   "components": [
    "alarmManager",
    "tankLevelSensor"
   ],
   "rationale": "Level sensed by sensor; 15 % threshold evaluated and warning raised by alarm manager, shown on HMI."
  },
  {
   "requirement_id": "WT-5",
   "components": [
    "scadaGateway"
   ],
   "rationale": "Gateway transmits values and alarms to utility SCADA."
  },
  {
   "requirement_id": "WT-6",
   "components": [
    "localHmi",
    "dosingController"
   ],
   "rationale": "HMI provides the switch; controller implements the modes."
  },
  {
   "requirement_id": "WT-7",
   "components": [
    "dosingController"
   ],
   "rationale": "Controller inhibits pump command at zero flow."
  },
  {
   "requirement_id": "WT-8",
   "components": [
    "chlorineAnalyser"
   ],
   "rationale": "Accuracy is a property of the analyser."
  },
  {
   "requirement_id": "WT-9",
   "components": [
    "remoteAccessGateway"
   ],
   "rationale": "Single secured remote entry point enforcing IEC 62443 SL2."
  },
  {
   "requirement_id": "WT-10",
   "components": [
    "dataHistorian"
   ],
   "rationale": "Historian archives chlorine values for at least 3 years."
  }
 ],
 "verifications": [
  {
   "name": "verifyFlowProportionalDosing",
   "requirement_ids": [
    "WT-1"
   ],
   "method": "test",
   "description": "Step the simulated flow and check the pump command scales proportionally."
  },
  {
   "name": "verifyResidualTrim",
   "requirement_ids": [
    "WT-2"
   ],
   "method": "test",
   "description": "Disturb the process and confirm residual settles at 0.3 mg/L."
  },
  {
   "name": "verifyChlorineAlarms",
   "requirement_ids": [
    "WT-3"
   ],
   "method": "test",
   "description": "Inject values below 0.1 and above 0.6 mg/L; confirm alarm only after more than 5 minutes."
  },
  {
   "name": "verifyTankLowWarning",
   "requirement_ids": [
    "WT-4"
   ],
   "method": "test",
   "description": "Simulate tank level crossing 15 % and confirm the operator warning."
  },
  {
   "name": "verifyScadaTransmission",
   "requirement_ids": [
    "WT-5"
   ],
   "method": "test",
   "description": "Confirm values and alarms arrive at a SCADA test endpoint."
  },
  {
   "name": "verifyModeSwitch",
   "requirement_ids": [
    "WT-6"
   ],
   "method": "demonstration",
   "description": "Operator switches between automatic and manual on the local HMI and the dosing behaviour follows."
  },
  {
   "name": "verifyZeroFlowStop",
   "requirement_ids": [
    "WT-7"
   ],
   "method": "test",
   "description": "Set flow to zero in auto mode and confirm dosing stops."
  },
  {
   "name": "verifyAnalyserAccuracy",
   "requirement_ids": [
    "WT-8"
   ],
   "method": "test",
   "description": "Calibrate against reference standards and confirm error within ±0.02 mg/L."
  },
  {
   "name": "verifyRemoteAccessSecurity",
   "requirement_ids": [
    "WT-9"
   ],
   "method": "analysis",
   "description": "Assess the remote access path against IEC 62443-3-3 SL2 requirements, supported by penetration testing."
  },
  {
   "name": "verifyRecordRetention",
   "requirement_ids": [
    "WT-10"
   ],
   "method": "inspection",
   "description": "Inspect historian configuration and storage sizing for at least 3 years of retention."
  }
 ],
 "assumptions": [
  "Dosing is feed-forward flow-proportional with a feedback trim from the outlet analyser; the control algorithm (e.g. PI) is not specified.",
  "Alarm evaluation is performed in a separate AlarmManager function, independent of the dosing control loop; it may be hosted on the same PLC physically.",
  "The tank low-level warning (WT-4) is presented to the operator on the local HMI, as no other operator interface is specified; it is also forwarded to SCADA with other alarms.",
  "Manual dosing mode uses an operator-entered dose rate; the zero-flow stop (WT-7) is applied in automatic mode and also assumed in manual mode for safety, which is a design choice.",
  "Zero flow is interpreted as flow at or below the flow meter's noise/zero-cut-off; the verified_in_source flag of WT-7 is false, so the exact threshold should be confirmed.",
  "The 0.3 mg/L setpoint is treated as a regulation target with an unspecified tolerance band; the alarm band is 0.1 to 0.6 mg/L.",
  "Remote access is limited to operator-level functions (mode and manual dose commands, monitoring) through a single RemoteAccessGateway; the remote command scope is not specified.",
  "Only chlorine values are required to be retained for 3 years (WT-10); flow and dosing status are archived as well for context, with an unspecified retention.",
  "The historian is inside the system boundary and local; the data is time-stamped and its storage medium is not specified.",
  "The hypochlorite tank, water pipeline and operator are treated as outside the boundary; only the tank level sensor, dosing pump and flow/chlorine instruments are inside.",
  "Interface definitions are one per port type, carrying the same items in both directions of connection.",
  "Sensor-to-controller signals are assumed to be digital or analogue field signals; the physical medium is not specified.",
  "Alarm acknowledgment and alarm history handling are not required and are not modelled."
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

