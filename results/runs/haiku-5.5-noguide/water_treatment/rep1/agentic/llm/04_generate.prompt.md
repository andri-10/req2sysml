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
  "normalized_text": "The chlorination control system shall dose hypochlorite proportionally to the measured water flow.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-2",
  "original_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "normalized_text": "The chlorination control system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual free chlorine at outlet",
    "operator": "=",
    "value": "0.3",
    "unit": "mg/L",
    "source_quote": "keep the residual free chlorine at the outlet at 0.3 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-3",
  "original_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "normalized_text": "The chlorination control system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "residual chlorine (lower alarm limit)",
    "operator": "<",
    "value": "0.1",
    "unit": "mg/L",
    "source_quote": "residual chlorine is below 0.1 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "residual chlorine (upper alarm limit)",
    "operator": ">",
    "value": "0.6",
    "unit": "mg/L",
    "source_quote": "above 0.6 mg/L",
    "verified_in_source": true
   },
   {
    "parameter": "duration of out-of-limit condition before alarm",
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
  "normalized_text": "The chlorination control system shall warn the operator when the hypochlorite tank level falls below 15 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "hypochlorite tank level",
    "operator": "<",
    "value": "15",
    "unit": "%",
    "source_quote": "tank level falls below 15 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-5",
  "original_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
  "normalized_text": "The chlorination control system shall transmit measured values and alarms to the utility SCADA system.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-6",
  "original_text": "Operators shall be able to switch between automatic and manual dosing on the local HMI.",
  "normalized_text": "The chlorination control system shall allow operators to switch between automatic and manual dosing on the local HMI.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "WT-7",
  "original_text": "Dosing shall stop automatically when the water flow is zero.",
  "normalized_text": "The chlorination control system shall stop dosing automatically when the water flow is zero.",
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
    "parameter": "measurement accuracy",
    "operator": "\u00b1",
    "value": "0.02",
    "unit": "mg/L",
    "source_quote": "measurement accuracy of \u00b10.02 mg/L",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-9",
  "original_text": "Remote access to the controller shall be protected according to IEC 62443 security level 2.",
  "normalized_text": "The chlorination control system shall protect remote access to the controller according to IEC 62443 security level 2.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": [
   {
    "parameter": "IEC 62443 security level",
    "operator": "=",
    "value": "2",
    "source_quote": "IEC 62443 security level 2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "WT-10",
  "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
  "normalized_text": "The chlorination control system shall retain records of chlorine values for at least 3 years.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": [
   {
    "parameter": "record retention period",
    "operator": ">=",
    "value": "3",
    "unit": "years",
    "source_quote": "retained for at least 3 years",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ChlorinationControlSystem",
 "description": "The chlorination control system doses sodium hypochlorite into a water flow in proportion to measured flow, and trims the dose by feedback so that the free chlorine residual at the outlet is held at 0.3 mg/L. A chlorine analyser measures the residual, and an alarm monitor raises alarms when the residual stays outside 0.1 to 0.6 mg/L for more than 5 minutes, and warns the operator when the hypochlorite tank level falls below 15 %. A local HMI lets operators switch between automatic and manual dosing, a SCADA gateway transmits values and alarms to the utility SCADA system, and a remote access guard protects remote access to the controller at IEC 62443 security level 2. A record store retains chlorine values for at least 3 years. Flow meter, tank level sensor, dosing pump, operator, remote engineer and utility SCADA are external to the system.",
 "boundary": [
  "Inside: DosingController (proportional dosing, residual feedback, zero-flow stop)",
  "Inside: ChlorineAnalyser (residual chlorine measurement, accuracy +/-0.02 mg/L)",
  "Inside: AlarmMonitor (residual out-of-limit alarms with 5 min delay, tank level warning)",
  "Inside: LocalHmi (automatic/manual mode selection and operator display)",
  "Inside: ScadaGateway (transmission of values and alarms to utility SCADA)",
  "Inside: RemoteAccessGuard (IEC 62443 SL-2 protection of remote controller access)",
  "Inside: ChlorineRecordStore (retention of chlorine records for at least 3 years)",
  "Outside: WaterFlowMeter (supplies measured water flow)",
  "Outside: HypochloriteTankLevelSensor (supplies hypochlorite tank level)",
  "Outside: HypochloritePump (actuator that physically doses hypochlorite)",
  "Outside: UtilityScadaSystem (receiving SCADA system)",
  "Outside: Operator (uses the local HMI)",
  "Outside: RemoteEngineer (remote user of the controller)"
 ],
 "components": [
  {
   "name": "DosingController",
   "usage_name": "dosingController",
   "description": "Computes the hypochlorite dose from measured flow, applies residual feedback to hold 0.3 mg/L, stops dosing at zero flow, and honours the automatic/manual mode.",
   "ports": [
    {
     "name": "flowIn",
     "port_type": "FlowSignalPort",
     "direction": "in",
     "items": [
      "WaterFlowValue"
     ]
    },
    {
     "name": "residualIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineValue"
     ]
    },
    {
     "name": "doseOut",
     "port_type": "DoseCommandPort",
     "direction": "out",
     "items": [
      "DoseCommand"
     ]
    },
    {
     "name": "modeIn",
     "port_type": "ModeSelectPort",
     "direction": "in",
     "items": [
      "ModeCommand"
     ]
    },
    {
     "name": "accessIn",
     "port_type": "ControllerAccessPort",
     "direction": "inout",
     "items": [
      "AccessSession"
     ]
    }
   ],
   "attributes": [
    {
     "name": "residualSetpoint",
     "type": "Real",
     "value": "0.3",
     "unit": "mg/L",
     "source_requirement": "WT-2"
    },
    {
     "name": "zeroFlowThreshold",
     "type": "Real",
     "value": "0",
     "unit": "m3/h",
     "source_requirement": "WT-7"
    }
   ],
   "external": false
  },
  {
   "name": "ChlorineAnalyser",
   "usage_name": "chlorineAnalyser",
   "description": "Measures free chlorine residual at the outlet and provides the reading to control, alarm, SCADA and record functions.",
   "ports": [
    {
     "name": "residualOut",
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
   "name": "AlarmMonitor",
   "usage_name": "alarmMonitor",
   "description": "Evaluates residual against the 0.1 to 0.6 mg/L band with a 5 minute persistence requirement, evaluates tank level against 15 %, and emits alarms and warnings.",
   "ports": [
    {
     "name": "residualIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineValue"
     ]
    },
    {
     "name": "levelIn",
     "port_type": "TankLevelSignalPort",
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
     "name": "lowerAlarmLimit",
     "type": "Real",
     "value": "0.1",
     "unit": "mg/L",
     "source_requirement": "WT-3"
    },
    {
     "name": "upperAlarmLimit",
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
     "name": "tankLevelWarningLimit",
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
   "description": "Local operator panel that displays status and alarms and lets the operator select automatic or manual dosing.",
   "ports": [
    {
     "name": "modeOut",
     "port_type": "ModeSelectPort",
     "direction": "out",
     "items": [
      "ModeCommand"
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
     "name": "operatorLink",
     "port_type": "OperatorInterfacePort",
     "direction": "inout",
     "items": [
      "OperatorInput"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ScadaGateway",
   "usage_name": "scadaGateway",
   "description": "Communication gateway that forwards chlorine values and alarms to the utility SCADA system.",
   "ports": [
    {
     "name": "valueIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineValue"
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
     "name": "scadaLink",
     "port_type": "ScadaLinkPort",
     "direction": "inout",
     "items": [
      "ScadaTelemetry"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RemoteAccessGuard",
   "usage_name": "remoteAccessGuard",
   "description": "Mediates all remote access to the controller and enforces IEC 62443 security level 2 controls.",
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
     "name": "controllerLink",
     "port_type": "ControllerAccessPort",
     "direction": "inout",
     "items": [
      "AccessSession"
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
   "name": "ChlorineRecordStore",
   "usage_name": "chlorineRecordStore",
   "description": "Persistent storage of chlorine residual records with a minimum 3 year retention period.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "ChlorineSignalPort",
     "direction": "in",
     "items": [
      "ChlorineValue"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "Integer",
     "value": "3",
     "unit": "years",
     "source_requirement": "WT-10"
    }
   ],
   "external": false
  },
  {
   "name": "WaterFlowMeter",
   "usage_name": "waterFlowMeter",
   "description": "External flow measurement device supplying the measured water flow.",
   "ports": [
    {
     "name": "flowOut",
     "port_type": "FlowSignalPort",
     "direction": "out",
     "items": [
      "WaterFlowValue"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "HypochloriteTankLevelSensor",
   "usage_name": "tankLevelSensor",
   "description": "External sensor measuring the hypochlorite storage tank level.",
   "ports": [
    {
     "name": "levelOut",
     "port_type": "TankLevelSignalPort",
     "direction": "out",
     "items": [
      "TankLevelValue"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "HypochloritePump",
   "usage_name": "hypochloritePump",
   "description": "External dosing pump that injects hypochlorite as commanded.",
   "ports": [
    {
     "name": "doseIn",
     "port_type": "DoseCommandPort",
     "direction": "in",
     "items": [
      "DoseCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "UtilityScadaSystem",
   "usage_name": "utilityScadaSystem",
   "description": "External utility supervisory control and data acquisition system.",
   "ports": [
    {
     "name": "scadaLink",
     "port_type": "ScadaLinkPort",
     "direction": "inout",
     "items": [
      "ScadaTelemetry"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Operator",
   "usage_name": "operator",
   "description": "Plant operator who uses the local HMI.",
   "ports": [
    {
     "name": "operatorLink",
     "port_type": "OperatorInterfacePort",
     "direction": "inout",
     "items": [
      "OperatorInput"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "RemoteEngineer",
   "usage_name": "remoteEngineer",
   "description": "Remote user accessing the controller over a network.",
   "ports": [
    {
     "name": "remoteLink",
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
  "TankLevelSignalPort",
  "DoseCommandPort",
  "ModeSelectPort",
  "AlarmPort",
  "ScadaLinkPort",
  "OperatorInterfacePort",
  "RemoteAccessPort",
  "ControllerAccessPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "flowToDosing",
   "source": "waterFlowMeter.flowOut",
   "target": "dosingController.flowIn",
   "description": "Measured water flow to the dosing computation (WT-1)."
  },
  {
   "name": "residualToDosing",
   "source": "chlorineAnalyser.residualOut",
   "target": "dosingController.residualIn",
   "description": "Outlet residual to the feedback correction (WT-2)."
  },
  {
   "name": "residualToAlarm",
   "source": "chlorineAnalyser.residualOut",
   "target": "alarmMonitor.residualIn",
   "description": "Outlet residual to the out-of-limit alarm logic (WT-3)."
  },
  {
   "name": "residualToScada",
   "source": "chlorineAnalyser.residualOut",
   "target": "scadaGateway.valueIn",
   "description": "Residual values to SCADA (WT-5)."
  },
  {
   "name": "residualToRecords",
   "source": "chlorineAnalyser.residualOut",
   "target": "chlorineRecordStore.recordIn",
   "description": "Residual values to record retention (WT-10)."
  },
  {
   "name": "levelToAlarm",
   "source": "tankLevelSensor.levelOut",
   "target": "alarmMonitor.levelIn",
   "description": "Hypochlorite tank level to the low-level warning (WT-4)."
  },
  {
   "name": "doseToPump",
   "source": "dosingController.doseOut",
   "target": "hypochloritePump.doseIn",
   "description": "Dose command to the dosing pump (WT-1, WT-2, WT-7)."
  },
  {
   "name": "alarmToScada",
   "source": "alarmMonitor.alarmOut",
   "target": "scadaGateway.alarmIn",
   "description": "Alarms forwarded to SCADA (WT-5)."
  },
  {
   "name": "alarmToHmi",
   "source": "alarmMonitor.alarmOut",
   "target": "localHmi.alarmIn",
   "description": "Alarms and warnings shown to the operator (WT-3, WT-4)."
  },
  {
   "name": "modeToDosing",
   "source": "localHmi.modeOut",
   "target": "dosingController.modeIn",
   "description": "Automatic/manual mode selection (WT-6)."
  },
  {
   "name": "scadaLinkConn",
   "source": "scadaGateway.scadaLink",
   "target": "utilityScadaSystem.scadaLink",
   "description": "Telemetry link to utility SCADA (WT-5)."
  },
  {
   "name": "remoteToGuard",
   "source": "remoteEngineer.remoteLink",
   "target": "remoteAccessGuard.remoteLink",
   "description": "Remote access entry point, mediated by the guard (WT-9)."
  },
  {
   "name": "guardToController",
   "source": "remoteAccessGuard.controllerLink",
   "target": "dosingController.accessIn",
   "description": "Guarded access path into the controller (WT-9)."
  },
  {
   "name": "operatorToHmi",
   "source": "operator.operatorLink",
   "target": "localHmi.operatorLink",
   "description": "Operator interaction with the local HMI (WT-6)."
  }
 ],
 "allocations": [
  {
   "requirement_id": "WT-1",
   "components": [
    "dosingController"
   ],
   "rationale": "Flow-proportional dose computation is the core control function of the dosing controller."
  },
  {
   "requirement_id": "WT-2",
   "components": [
    "dosingController"
   ],
   "rationale": "Residual feedback correction to the 0.3 mg/L setpoint is performed by the dosing controller, using the analyser reading as input."
  },
  {
   "requirement_id": "WT-3",
   "components": [
    "alarmMonitor"
   ],
   "rationale": "The alarm monitor owns the 0.1/0.6 mg/L limits and the 5 minute persistence logic."
  },
  {
   "requirement_id": "WT-4",
   "components": [
    "alarmMonitor"
   ],
   "rationale": "The alarm monitor evaluates tank level against 15 % and generates the operator warning."
  },
  {
   "requirement_id": "WT-5",
   "components": [
    "scadaGateway"
   ],
   "rationale": "The SCADA gateway is the sole external telemetry path for values and alarms."
  },
  {
   "requirement_id": "WT-6",
   "components": [
    "localHmi"
   ],
   "rationale": "The local HMI provides the operator control for automatic and manual mode selection."
  },
  {
   "requirement_id": "WT-7",
   "components": [
    "dosingController"
   ],
   "rationale": "The dosing controller gates the dose command when measured flow is zero."
  },
  {
   "requirement_id": "WT-8",
   "components": [
    "chlorineAnalyser"
   ],
   "rationale": "The analyser is the component whose measurement accuracy is specified."
  },
  {
   "requirement_id": "WT-9",
   "components": [
    "remoteAccessGuard"
   ],
   "rationale": "The remote access guard is the single point of entry for remote controller access and carries the security level."
  },
  {
   "requirement_id": "WT-10",
   "components": [
    "chlorineRecordStore"
   ],
   "rationale": "The record store is responsible for persistent retention of chlorine values."
  }
 ],
 "verifications": [
  {
   "name": "verifyProportionalDosing",
   "requirement_ids": [
    "WT-1"
   ],
   "method": "test",
   "description": "Step the simulated flow over its range and confirm the dose command tracks flow proportionally."
  },
  {
   "name": "verifyResidualSetpointControl",
   "requirement_ids": [
    "WT-2"
   ],
   "method": "test",
   "description": "Run closed-loop tests with a simulated chlorine demand and confirm the outlet residual converges to 0.3 mg/L."
  },
  {
   "name": "verifyResidualAlarm",
   "requirement_ids": [
    "WT-3"
   ],
   "method": "test",
   "description": "Inject residual values below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes and confirm alarm activation only beyond 5 minutes."
  },
  {
   "name": "verifyTankLevelWarning",
   "requirement_ids": [
    "WT-4"
   ],
   "method": "test",
   "description": "Lower the simulated tank level through 15 % and confirm the operator warning is raised."
  },
  {
   "name": "verifyScadaTransmission",
   "requirement_ids": [
    "WT-5"
   ],
   "method": "demonstration",
   "description": "Connect to a SCADA test client and observe received values and alarms during simulated events."
  },
  {
   "name": "verifyModeSwitching",
   "requirement_ids": [
    "WT-6"
   ],
   "method": "demonstration",
   "description": "Operate the local HMI to switch between automatic and manual dosing and observe the resulting controller behaviour."
  },
  {
   "name": "verifyZeroFlowStop",
   "requirement_ids": [
    "WT-7"
   ],
   "method": "test",
   "description": "Set simulated flow to zero in automatic mode and confirm the dose command is stopped."
  },
  {
   "name": "verifyAnalyserAccuracy",
   "requirement_ids": [
    "WT-8"
   ],
   "method": "test",
   "description": "Compare analyser readings with certified reference standards across the range and confirm deviation within +/-0.02 mg/L."
  },
  {
   "name": "analyseRemoteAccessSecurity",
   "requirement_ids": [
    "WT-9"
   ],
   "method": "analysis",
   "description": "Assess the remote access design and its controls against IEC 62443 security level 2 requirements."
  },
  {
   "name": "inspectRecordRetention",
   "requirement_ids": [
    "WT-10"
   ],
   "method": "inspection",
   "description": "Inspect the record store configuration and confirm chlorine records are retained for at least 3 years."
  }
 ],
 "assumptions": [
  "WT-4 is allocated to the alarm monitor as the operator warning path; the tank level sensor is treated as external and its signal is not specified by the requirements.",
  "The chlorine analyser is included inside the system boundary because WT-8 specifies its accuracy; the requirements do not state whether it is a system-owned or an external device.",
  "The hypochlorite dosing pump is external and receives a dose command; the requirements do not define its interface or control signal type.",
  "The flow-zero threshold for WT-7 is taken as exactly zero because the source quote for the constraint was not verified in the requirement text; a small tolerance may be needed in practice.",
  "The operator warning for WT-4 and the alarms for WT-3 are both presented on the local HMI and forwarded to SCADA; the requirements do not state which channel is mandatory.",
  "Dose proportionality is expressed as a gain on measured flow; the requirements do not specify the dosing gain or units of the dose command.",
  "Feedback correction for WT-2 is assumed to act on the dose command from the same controller; no separate feedback controller component is introduced.",
  "The 5 minute alarm delay in WT-3 is interpreted as a continuous out-of-limit duration that resets when the residual returns within limits.",
  "Remote access is assumed to be the only remote entry path to the controller; local HMI access is not subject to WT-9.",
  "Record retention in WT-10 is assumed to apply to residual chlorine values only, stored within the system; storage location and format are not specified.",
  "A single ChlorineAnalyser measures the outlet residual; no redundancy is required by the requirements and none is introduced.",
  "Mode switching in WT-6 is assumed to be a single manual/automatic selection without a requirement for bumpless transfer."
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

