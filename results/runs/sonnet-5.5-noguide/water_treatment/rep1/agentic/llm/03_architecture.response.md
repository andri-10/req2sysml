```json
{
  "system_name": "ChlorineDosingSystem",
  "description": "A local control system that doses sodium hypochlorite into a water treatment line. It measures water flow and doses proportionally (feed-forward), trims the dose with a feedback loop on outlet residual free chlorine (setpoint 0.3 mg/L), stops dosing at zero flow, supports automatic/manual mode selection on a local HMI, raises residual chlorine alarms and tank low-level warnings, forwards values and alarms to the utility SCADA, protects remote access per IEC 62443 SL2, and archives chlorine values for at least 3 years.",
  "boundary": [
    "Inside: flow meter, residual chlorine analyser, tank level sensor, dosing pump, dosing controller, alarm manager, local HMI, data historian, remote access gateway.",
    "Outside (external): the water pipeline/process, the hypochlorite tank as a physical vessel (only its level is sensed), the operator, the utility SCADA system, remote users/engineers."
  ],
  "components": [
    {
      "name": "FlowMeter", "usage_name": "flowMeter",
      "description": "Measures the water flow in the treatment line and provides it to the controller.",
      "parent": null,
      "ports": [
        {"name": "flowSignalOut", "port_type": "FlowSignalPort", "direction": "out", "items": ["FlowValue"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "ChlorineAnalyser", "usage_name": "chlorineAnalyser",
      "description": "Measures residual free chlorine at the outlet.",
      "parent": null,
      "ports": [
        {"name": "chlorineSignalOut", "port_type": "ChlorineSignalPort", "direction": "out", "items": ["ChlorineValue"]}
      ],
      "attributes": [
        {"name": "measurementAccuracy", "type": "Real", "value": "0.02", "unit": "mg/L", "source_requirement": "WT-8"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "TankLevelSensor", "usage_name": "tankLevelSensor",
      "description": "Measures the fill level of the hypochlorite tank.",
      "parent": null,
      "ports": [
        {"name": "levelSignalOut", "port_type": "LevelSignalPort", "direction": "out", "items": ["TankLevelValue"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "DosingPump", "usage_name": "dosingPump",
      "description": "Metering pump that injects hypochlorite at the commanded rate.",
      "parent": null,
      "ports": [
        {"name": "pumpCommandIn", "port_type": "PumpCommandPort", "direction": "in", "items": ["DoseRateCommand"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "DosingController", "usage_name": "dosingController",
      "description": "Controller (PLC) implementing flow-proportional dosing, residual chlorine trim to setpoint, zero-flow dosing stop, and auto/manual mode handling.",
      "parent": null,
      "ports": [
        {"name": "flowIn", "port_type": "FlowSignalPort", "direction": "in", "items": ["FlowValue"]},
        {"name": "chlorineIn", "port_type": "ChlorineSignalPort", "direction": "in", "items": ["ChlorineValue"]},
        {"name": "pumpCommandOut", "port_type": "PumpCommandPort", "direction": "out", "items": ["DoseRateCommand"]},
        {"name": "modeIn", "port_type": "OperatorInterfacePort", "direction": "in", "items": ["ModeSelection", "ManualDoseRate"]},
        {"name": "processDataOut", "port_type": "ProcessDataPort", "direction": "out", "items": ["FlowValue", "ChlorineValue", "DosingStatus"]}
      ],
      "attributes": [
        {"name": "chlorineSetpoint", "type": "Real", "value": "0.3", "unit": "mg/L", "source_requirement": "WT-2"},
        {"name": "zeroFlowThreshold", "type": "Real", "value": "0", "unit": null, "source_requirement": "WT-7"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "AlarmManager", "usage_name": "alarmManager",
      "description": "Evaluates residual chlorine against alarm limits with a time delay and tank level against the warning threshold; issues alarms and warnings.",
      "parent": null,
      "ports": [
        {"name": "chlorineIn", "port_type": "ChlorineSignalPort", "direction": "in", "items": ["ChlorineValue"]},
        {"name": "levelIn", "port_type": "LevelSignalPort", "direction": "in", "items": ["TankLevelValue"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["AlarmEvent"]}
      ],
      "attributes": [
        {"name": "lowChlorineLimit", "type": "Real", "value": "0.1", "unit": "mg/L", "source_requirement": "WT-3"},
        {"name": "highChlorineLimit", "type": "Real", "value": "0.6", "unit": "mg/L", "source_requirement": "WT-3"},
        {"name": "alarmDelay", "type": "DurationValue", "value": "5", "unit": "min", "source_requirement": "WT-3"},
        {"name": "lowTankLevelLimit", "type": "Real", "value": "15", "unit": "%", "source_requirement": "WT-4"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "LocalHmi", "usage_name": "localHmi",
      "description": "Local operator panel for auto/manual selection, display of values, and presentation of alarms and warnings (including tank low-level warning).",
      "parent": null,
      "ports": [
        {"name": "operatorCommandOut", "port_type": "OperatorInterfacePort", "direction": "out", "items": ["ModeSelection", "ManualDoseRate"]},
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["AlarmEvent"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "DataHistorian", "usage_name": "dataHistorian",
      "description": "Stores time-stamped chlorine values for regulatory retention.",
      "parent": null,
      "ports": [
        {"name": "processDataIn", "port_type": "ProcessDataPort", "direction": "in", "items": ["FlowValue", "ChlorineValue", "DosingStatus"]}
      ],
      "attributes": [
        {"name": "retentionPeriod", "type": "Real", "value": "3", "unit": "year", "source_requirement": "WT-10"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "ScadaGateway", "usage_name": "scadaGateway",
      "description": "Communication interface that forwards measured values and alarms to the utility SCADA.",
      "parent": null,
      "ports": [
        {"name": "processDataIn", "port_type": "ProcessDataPort", "direction": "in", "items": ["FlowValue", "ChlorineValue", "DosingStatus"]},
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["AlarmEvent"]},
        {"name": "scadaLinkOut", "port_type": "ScadaLinkPort", "direction": "out", "items": ["ScadaTelemetry"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "RemoteAccessGateway", "usage_name": "remoteAccessGateway",
      "description": "Secured entry point (authentication, encryption, access control) for remote access to the controller, compliant with IEC 62443 SL2.",
      "parent": null,
      "ports": [
        {"name": "remoteLink", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["RemoteSession"]},
        {"name": "controllerAccessOut", "port_type": "OperatorInterfacePort", "direction": "out", "items": ["ModeSelection", "ManualDoseRate"]}
      ],
      "attributes": [
        {"name": "securityLevel", "type": "Integer", "value": "2", "unit": null, "source_requirement": "WT-9"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "UtilityScada", "usage_name": "utilityScada",
      "description": "External utility SCADA system receiving telemetry and alarms.",
      "parent": null,
      "ports": [
        {"name": "scadaLinkIn", "port_type": "ScadaLinkPort", "direction": "in", "items": ["ScadaTelemetry"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "RemoteEngineer", "usage_name": "remoteEngineer",
      "description": "External remote user accessing the controller.",
      "parent": null,
      "ports": [
        {"name": "remoteLinkOut", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["RemoteSession"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    }
  ],
  "port_types": [
    "FlowSignalPort", "ChlorineSignalPort", "LevelSignalPort", "PumpCommandPort",
    "OperatorInterfacePort", "ProcessDataPort", "AlarmPort", "ScadaLinkPort", "RemoteAccessPort"
  ],
  "interfaces": [
    "FlowSignalInterface", "ChlorineSignalInterface", "LevelSignalInterface", "PumpCommandInterface",
    "OperatorInterface", "ProcessDataInterface", "AlarmInterface", "ScadaLinkInterface", "RemoteAccessInterface"
  ],
  "connections": [
    {"name": "flowToController", "source": "flowMeter.flowSignalOut", "target": "dosingController.flowIn", "interface": "FlowSignalInterface", "description": "Measured water flow to controller."},
    {"name": "chlorineToController", "source": "chlorineAnalyser.chlorineSignalOut", "target": "dosingController.chlorineIn", "interface": "ChlorineSignalInterface", "description": "Outlet residual chlorine to controller for trim."},
    {"name": "chlorineToAlarms", "source": "chlorineAnalyser.chlorineSignalOut", "target": "alarmManager.chlorineIn", "interface": "ChlorineSignalInterface", "description": "Outlet residual chlorine to alarm evaluation."},
    {"name": "levelToAlarms", "source": "tankLevelSensor.levelSignalOut", "target": "alarmManager.levelIn", "interface": "LevelSignalInterface", "description": "Tank level to warning evaluation."},
    {"name": "controllerToPump", "source": "dosingController.pumpCommandOut", "target": "dosingPump.pumpCommandIn", "interface": "PumpCommandInterface", "description": "Dose rate command."},
    {"name": "hmiToController", "source": "localHmi.operatorCommandOut", "target": "dosingController.modeIn", "interface": "OperatorInterface", "description": "Auto/manual selection and manual dose rate."},
    {"name": "remoteToController", "source": "remoteAccessGateway.controllerAccessOut", "target": "dosingController.modeIn", "interface": "OperatorInterface", "description": "Remote access path to controller, only via secured gateway."},
    {"name": "alarmsToHmi", "source": "alarmManager.alarmOut", "target": "localHmi.alarmIn", "interface": "AlarmInterface", "description": "Alarms and warnings shown to operator."},
    {"name": "alarmsToGateway", "source": "alarmManager.alarmOut", "target": "scadaGateway.alarmIn", "interface": "AlarmInterface", "description": "Alarms forwarded to SCADA."},
    {"name": "dataToGateway", "source": "dosingController.processDataOut", "target": "scadaGateway.processDataIn", "interface": "ProcessDataInterface", "description": "Measured values to SCADA gateway."},
    {"name": "dataToHistorian", "source": "dosingController.processDataOut", "target": "dataHistorian.processDataIn", "interface": "ProcessDataInterface", "description": "Values to long-term archive."},
    {"name": "gatewayToScada", "source": "scadaGateway.scadaLinkOut", "target": "utilityScada.scadaLinkIn", "interface": "ScadaLinkInterface", "description": "Telemetry and alarms to utility SCADA."},
    {"name": "remoteSession", "source": "remoteEngineer.remoteLinkOut", "target": "remoteAccessGateway.remoteLink", "interface": "RemoteAccessInterface", "description": "Remote session entering the system."}
  ],
  "allocations": [
    {"requirement_id": "WT-1", "components": ["dosingController", "flowMeter", "dosingPump"], "rationale": "Controller computes flow-proportional dose from flow meter signal; pump executes it."},
    {"requirement_id": "WT-2", "components": ["dosingController"], "rationale": "Feedback trim loop on analyser value runs in the controller."},
    {"requirement_id": "WT-3", "components": ["alarmManager"], "rationale": "Threshold and 5-minute delay logic for residual chlorine alarms."},
    {"requirement_id": "WT-4", "components": ["alarmManager", "tankLevelSensor"], "rationale": "Level sensed by sensor; 15 % threshold evaluated and warning raised by alarm manager, shown on HMI."},
    {"requirement_id": "WT-5", "components": ["scadaGateway"], "rationale": "Gateway transmits values and alarms to utility SCADA."},
    {"requirement_id": "WT-6", "components": ["localHmi", "dosingController"], "rationale": "HMI provides the switch; controller implements the modes."},
    {"requirement_id": "WT-7", "components": ["dosingController"], "rationale": "Controller inhibits pump command at zero flow."},
    {"requirement_id": "WT-8", "components": ["chlorineAnalyser"], "rationale": "Accuracy is a property of the analyser."},
    {"requirement_id": "WT-9", "components": ["remoteAccessGateway"], "rationale": "Single secured remote entry point enforcing IEC 62443 SL2."},
    {"requirement_id": "WT-10", "components": ["dataHistorian"], "rationale": "Historian archives chlorine values for at least 3 years."}
  ],
  "verifications": [
    {"name": "verifyFlowProportionalDosing", "requirement_ids": ["WT-1"], "method": "test", "description": "Step the simulated flow and check the pump command scales proportionally."},
    {"name": "verifyResidualTrim", "requirement_ids": ["WT-2"], "method": "test", "description": "Disturb the process and confirm residual settles at 0.3 mg/L."},
    {"name": "verifyChlorineAlarms", "requirement_ids": ["WT-3"], "method": "test", "description": "Inject values below 0.1 and above 0.6 mg/L; confirm alarm only after more than 5 minutes."},
    {"name": "verifyTankLowWarning", "requirement_ids": ["WT-4"], "method": "test", "description": "Simulate tank level crossing 15 % and confirm the operator warning."},
    {"name": "verifyScadaTransmission", "requirement_ids": ["WT-5"], "method": "test", "description": "Confirm values and alarms arrive at a SCADA test endpoint."},
    {"name": "verifyModeSwitch", "requirement_ids": ["WT-6"], "method": "demonstration", "description": "Operator switches between automatic and manual on the local HMI and the dosing behaviour follows."},
    {"name": "verifyZeroFlowStop", "requirement_ids": ["WT-7"], "method": "test", "description": "Set flow to zero in auto mode and confirm dosing stops."},
    {"name": "verifyAnalyserAccuracy", "requirement_ids": ["WT-8"], "method": "test", "description": "Calibrate against reference standards and confirm error within ±0.02 mg/L."},
    {"name": "verifyRemoteAccessSecurity", "requirement_ids": ["WT-9"], "method": "analysis", "description": "Assess the remote access path against IEC 62443-3-3 SL2 requirements, supported by penetration testing."},
    {"name": "verifyRecordRetention", "requirement_ids": ["WT-10"], "method": "inspection", "description": "Inspect historian configuration and storage sizing for at least 3 years of retention."}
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
```