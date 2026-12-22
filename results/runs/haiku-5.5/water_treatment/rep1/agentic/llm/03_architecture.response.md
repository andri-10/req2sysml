```json
{
  "system_name": "ChlorineDosingControlSystem",
  "description": "A water-treatment chlorination subsystem that doses sodium hypochlorite in proportion to measured water flow and closed-loop corrects the dose so that the outlet residual free chlorine tracks a 0.3 mg/L setpoint. It monitors the residual against alarm limits, monitors the hypochlorite tank level, supports automatic and manual dosing from a local HMI, reports values and alarms to the utility SCADA, retains chlorine records for at least three years, and protects remote access to the controller at IEC 62443 security level 2.",
  "boundary": [
    "Inside: flow meter, chlorine analyser, hypochlorite tank level monitoring, dosing controller, dosing pump, alarm manager, local HMI, SCADA gateway, remote access gateway, data historian",
    "Outside: utility SCADA system (external), plant operator (external), remote engineer or maintainer (external), water pipe and outlet process, hypochlorite supply and tank physical hardware, drinking water regulator"
  ],
  "components": [
    {
      "name": "FlowMeter",
      "usage_name": "flowMeter",
      "description": "Measures the water flow rate in the treated water line; provides the basis for proportional dosing and zero-flow detection.",
      "parent": null,
      "ports": [
        {"name": "flowOut", "port_type": "MeasurementPort", "direction": "out", "items": ["FlowMeasurement"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ChlorineAnalyser",
      "usage_name": "chlorineAnalyser",
      "description": "Measures the residual free chlorine concentration at the outlet.",
      "parent": null,
      "ports": [
        {"name": "residualOut", "port_type": "MeasurementPort", "direction": "out", "items": ["ChlorineMeasurement"]}
      ],
      "attributes": [
        {"name": "measurementAccuracy", "type": "Real", "value": 0.02, "unit": "mg/L", "source_requirement": "WT-8"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HypochloriteTankMonitor",
      "usage_name": "hypochloriteTankMonitor",
      "description": "Monitors the hypochlorite tank level and raises a low-level warning.",
      "parent": null,
      "ports": [
        {"name": "warningOut", "port_type": "AlarmPort", "direction": "out", "items": ["AlarmEvent"]}
      ],
      "attributes": [
        {"name": "levelWarningThreshold", "type": "Real", "value": 15, "unit": "%", "source_requirement": "WT-4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DosingController",
      "usage_name": "dosingController",
      "description": "Computes the flow-proportional dose, applies closed-loop correction to the 0.3 mg/L residual setpoint, stops dosing at zero flow, and arbitrates between automatic and manual mode.",
      "parent": null,
      "ports": [
        {"name": "flowIn", "port_type": "MeasurementPort", "direction": "in", "items": ["FlowMeasurement"]},
        {"name": "residualIn", "port_type": "MeasurementPort", "direction": "in", "items": ["ChlorineMeasurement"]},
        {"name": "modeIn", "port_type": "ModeCommandPort", "direction": "in", "items": ["ModeCommand"]},
        {"name": "doseCmdOut", "port_type": "DoseCommandPort", "direction": "out", "items": ["DoseCommand"]},
        {"name": "remoteIn", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["RemoteSession"]}
      ],
      "attributes": [
        {"name": "setpointResidualChlorine", "type": "Real", "value": 0.3, "unit": "mg/L", "source_requirement": "WT-2"},
        {"name": "zeroFlowThreshold", "type": "Real", "value": 0, "unit": null, "source_requirement": "WT-7"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DosingPump",
      "usage_name": "dosingPump",
      "description": "Injects sodium hypochlorite into the water line at the commanded rate.",
      "parent": null,
      "ports": [
        {"name": "doseCmdIn", "port_type": "DoseCommandPort", "direction": "in", "items": ["DoseCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AlarmManager",
      "usage_name": "alarmManager",
      "description": "Evaluates the residual chlorine against the low and high alarm limits with a persistence timer and emits alarm events.",
      "parent": null,
      "ports": [
        {"name": "residualIn", "port_type": "MeasurementPort", "direction": "in", "items": ["ChlorineMeasurement"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["AlarmEvent"]}
      ],
      "attributes": [
        {"name": "lowerAlarmLimit", "type": "Real", "value": 0.1, "unit": "mg/L", "source_requirement": "WT-3"},
        {"name": "upperAlarmLimit", "type": "Real", "value": 0.6, "unit": "mg/L", "source_requirement": "WT-3"},
        {"name": "alarmDelay", "type": "DurationValue", "value": 5, "unit": "minutes", "source_requirement": "WT-3"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LocalHmi",
      "usage_name": "localHmi",
      "description": "Local operator interface for selecting automatic or manual dosing and for displaying values, alarms and warnings.",
      "parent": null,
      "ports": [
        {"name": "modeOut", "port_type": "ModeCommandPort", "direction": "out", "items": ["ModeCommand"]},
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["AlarmEvent"]},
        {"name": "operatorPort", "port_type": "OperatorPort", "direction": "inout", "items": ["OperatorInput"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ScadaGateway",
      "usage_name": "scadaGateway",
      "description": "Transmits measured values and alarms to the utility SCADA system.",
      "parent": null,
      "ports": [
        {"name": "dataIn", "port_type": "MeasurementPort", "direction": "in", "items": ["FlowMeasurement", "ChlorineMeasurement"]},
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["AlarmEvent"]},
        {"name": "utilityPort", "port_type": "ScadaPort", "direction": "inout", "items": ["ScadaMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RemoteAccessGateway",
      "usage_name": "remoteAccessGateway",
      "description": "Mediates remote sessions to the controller, enforcing IEC 62443 security level 2 controls.",
      "parent": null,
      "ports": [
        {"name": "remotePort", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["RemoteSession"]},
        {"name": "controllerPort", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["RemoteSession"]}
      ],
      "attributes": [
        {"name": "securityLevel", "type": "Integer", "value": 2, "unit": null, "source_requirement": "WT-9"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DataHistorian",
      "usage_name": "dataHistorian",
      "description": "Stores chlorine measurement records for regulatory retention.",
      "parent": null,
      "ports": [
        {"name": "recordIn", "port_type": "MeasurementPort", "direction": "in", "items": ["ChlorineMeasurement"]}
      ],
      "attributes": [
        {"name": "retentionPeriod", "type": "DurationValue", "value": 3, "unit": "years", "source_requirement": "WT-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "UtilitySystem",
      "usage_name": "utilityScada",
      "description": "External utility SCADA system receiving values and alarms.",
      "parent": null,
      "ports": [
        {"name": "scadaPort", "port_type": "ScadaPort", "direction": "inout", "items": ["ScadaMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PlantOperator",
      "usage_name": "operator",
      "description": "Plant operator interacting with the local HMI.",
      "parent": null,
      "ports": [
        {"name": "operatorPort", "port_type": "OperatorPort", "direction": "inout", "items": ["OperatorInput"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "RemoteEngineer",
      "usage_name": "remoteEngineer",
      "description": "External remote engineer or maintainer accessing the controller.",
      "parent": null,
      "ports": [
        {"name": "remotePort", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["RemoteSession"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": ["MeasurementPort", "DoseCommandPort", "ModeCommandPort", "AlarmPort", "ScadaPort", "RemoteAccessPort", "OperatorPort"],
  "interfaces": [],
  "connections": [
    {"name": "flowToController", "source": "flowMeter.flowOut", "target": "dosingController.flowIn", "interface": null, "description": "Flow measurement for proportional dosing and zero-flow stop."},
    {"name": "residualToController", "source": "chlorineAnalyser.residualOut", "target": "dosingController.residualIn", "interface": null, "description": "Outlet residual for closed-loop correction."},
    {"name": "residualToAlarm", "source": "chlorineAnalyser.residualOut", "target": "alarmManager.residualIn", "interface": null, "description": "Residual for limit and duration evaluation."},
    {"name": "residualToHistorian", "source": "chlorineAnalyser.residualOut", "target": "dataHistorian.recordIn", "interface": null, "description": "Chlorine records for retention."},
    {"name": "flowToScada", "source": "flowMeter.flowOut", "target": "scadaGateway.dataIn", "interface": null, "description": "Flow values reported to SCADA."},
    {"name": "residualToScada", "source": "chlorineAnalyser.residualOut", "target": "scadaGateway.dataIn", "interface": null, "description": "Residual values reported to SCADA."},
    {"name": "doseCommand", "source": "dosingController.doseCmdOut", "target": "dosingPump.doseCmdIn", "interface": null, "description": "Dose rate or stop command to the pump."},
    {"name": "modeCommand", "source": "localHmi.modeOut", "target": "dosingController.modeIn", "interface": null, "description": "Automatic or manual mode selection."},
    {"name": "alarmToHmi", "source": "alarmManager.alarmOut", "target": "localHmi.alarmIn", "interface": null, "description": "Residual alarms shown locally."},
    {"name": "alarmToScada", "source": "alarmManager.alarmOut", "target": "scadaGateway.alarmIn", "interface": null, "description": "Residual alarms forwarded to SCADA."},
    {"name": "tankWarningToHmi", "source": "hypochloriteTankMonitor.warningOut", "target": "localHmi.alarmIn", "interface": null, "description": "Low tank level warning shown locally."},
    {"name": "tankWarningToScada", "source": "hypochloriteTankMonitor.warningOut", "target": "scadaGateway.alarmIn", "interface": null, "description": "Low tank level warning forwarded to SCADA."},
    {"name": "scadaLink", "source": "scadaGateway.utilityPort", "target": "utilitySystem.scadaPort", "interface": null, "description": "Link to the utility SCADA."},
    {"name": "operatorLink", "source": "localHmi.operatorPort", "target": "operator.operatorPort", "interface": null, "description": "Operator interaction with the local HMI."},
    {"name": "remoteSessionLink", "source": "remoteEngineer.remotePort", "target": "remoteAccessGateway.remotePort", "interface": null, "description": "External remote session entry point."},
    {"name": "remoteToController", "source": "remoteAccessGateway.controllerPort", "target": "dosingController.remoteIn", "interface": null, "description": "Mediated remote access to the controller."}
  ],
  "allocations": [
    {"requirement_id": "WT-1", "components": ["dosingPump"], "rationale": "The pump physically doses hypochlorite; the flow-proportional rate is computed by dosingController from flowMeter input."},
    {"requirement_id": "WT-2", "components": ["dosingController"], "rationale": "Closed-loop correction of the dose to the 0.3 mg/L residual setpoint is control logic."},
    {"requirement_id": "WT-3", "components": ["alarmManager"], "rationale": "Limit comparison and the 5-minute persistence timer are alarm logic."},
    {"requirement_id": "WT-4", "components": ["hypochloriteTankMonitor"], "rationale": "Tank level monitoring and the 15 % threshold warning are realised by the tank monitor."},
    {"requirement_id": "WT-5", "components": ["scadaGateway"], "rationale": "Transmission of values and alarms to the utility SCADA is the gateway's sole function."},
    {"requirement_id": "WT-6", "components": ["localHmi"], "rationale": "Automatic/manual selection is provided on the local HMI and sent to the controller."},
    {"requirement_id": "WT-7", "components": ["dosingController"], "rationale": "Stopping dosing on zero flow is a control decision based on flowMeter input."},
    {"requirement_id": "WT-8", "components": ["chlorineAnalyser"], "rationale": "Measurement accuracy is a property of the analyser."},
    {"requirement_id": "WT-9", "components": ["remoteAccessGateway"], "rationale": "Remote access protection at IEC 62443 SL2 is enforced at the remote access gateway."},
    {"requirement_id": "WT-10", "components": ["dataHistorian"], "rationale": "Long-term storage and retention of chlorine records is the historian's function."}
  ],
  "verifications": [
    {"name": "verifyProportionalDosing", "requirement_ids": ["WT-1"], "method": "test", "description": "Step the simulated flow through a range and confirm the pump dose rate is proportional to flow."},
    {"name": "verifyResidualSetpointControl", "requirement_ids": ["WT-2"], "method": "test", "description": "Closed-loop simulation confirms the outlet residual converges to 0.3 mg/L under disturbances."},
    {"name": "verifyResidualAlarm", "requirement_ids": ["WT-3"], "method": "test", "description": "Inject residuals below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes; confirm alarm only after more than 5 minutes."},
    {"name": "verifyTankLevelWarning", "requirement_ids": ["WT-4"], "method": "test", "description": "Lower simulated tank level through 15 % and confirm the warning is raised."},
    {"name": "verifyScadaTransmission", "requirement_ids": ["WT-5"], "method": "demonstration", "description": "Demonstrate values and alarms received at the utility SCADA test instance."},
    {"name": "verifyLocalModeSwitch", "requirement_ids": ["WT-6"], "method": "test", "description": "Switch between automatic and manual on the local HMI and confirm the controller mode changes."},
    {"name": "verifyZeroFlowStop", "requirement_ids": ["WT-7"], "method": "test", "description": "Set flow to zero during automatic dosing and confirm dosing stops."},
    {"name": "verifyAnalyserAccuracy", "requirement_ids": ["WT-8"], "method": "analysis", "description": "Calibrate against reference standards and confirm the error is within ±0.02 mg/L."},
    {"name": "verifyRemoteAccessSecurity", "requirement_ids": ["WT-9"], "method": "inspection", "description": "Assess remote access controls against IEC 62443 security level 2 requirements."},
    {"name": "verifyRecordRetention", "requirement_ids": ["WT-10"], "method": "inspection", "description": "Confirm the historian configuration retains chlorine records for at least 3 years."}
  ],
  "assumptions": [
    "The proportional dose ratio (mg per litre of flow per dose unit) is not specified and is set by commissioning.",
    "Alarm limits are treated as strict comparisons (below 0.1 and above 0.6 mg/L); values equal to the limits do not alarm.",
    "The 5-minute persistence timer applies to both the low and high limit conditions and resets when the residual returns in range.",
    "Zero flow is interpreted as zero at the flow sensor's resolution, with no tolerance band.",
    "The tank level sensor is part of HypochloriteTankMonitor; its measurement principle and accuracy are not specified.",
    "The chlorine analyser accuracy requirement is verified by calibration, not by a specified test interval.",
    "Manual dosing mode uses a manually entered dose rate from the local HMI; the manual rate is not specified in the requirements.",
    "The SCADA communication protocol and update rate are not specified; the gateway is assumed to use a standard utility protocol.",
    "IEC 62443 security level 2 is applied to the remote access path to the controller only, not to the full local network.",
    "The data historian is an on-site component; the retention period applies to chlorine values only.",
    "The residual alarm and tank warning are reported through the same AlarmPort item type for simplicity.",
    "Flow measurement, residual measurement, and tank level measurement are assumed to be available as digital signals to the controller.",
    "The system is assumed to operate continuously with no redundancy requirement stated in the source."
  ]
}
```