```json
{
  "system_name": "ChlorineDosingSystem",
  "description": "A flow-proportional hypochlorite dosing system with residual-chlorine feedback trim for a water treatment outlet. A controller computes the dose from measured water flow (feed-forward) and corrects it using the free-chlorine analyser at the outlet (feedback) to hold 0.3 mg/L. The controller stops dosing at zero flow, supports automatic/manual mode selection from a local HMI, raises residual-chlorine alarms with a 5 minute delay, warns on low tank level, forwards values and alarms to the utility SCADA, protects remote access to IEC 62443 SL2, and logs chlorine values for at least 3 years.",
  "boundary": [
    "Inside: DosingController, FlowMeter, ChlorineAnalyser, TankLevelSensor, DosingPump, LocalHmi, ScadaGateway, RemoteAccessGuard, DataHistorian",
    "Outside: Operator, UtilityScada, water main/pipework, hypochlorite tank and chemical (physical process), plant power supply, remote engineering users"
  ],
  "components": [
    {
      "name": "DosingController", "usage_name": "dosingController",
      "description": "Control logic: flow-proportional dosing, residual chlorine trim, zero-flow stop, auto/manual mode handling, alarm and warning evaluation with delay.",
      "parent": null,
      "ports": [
        {"name": "flowIn", "port_type": "FlowSignalPort", "direction": "in", "items": ["FlowMeasurement"]},
        {"name": "chlorineIn", "port_type": "ChlorineSignalPort", "direction": "in", "items": ["ChlorineMeasurement"]},
        {"name": "levelIn", "port_type": "LevelSignalPort", "direction": "in", "items": ["TankLevelMeasurement"]},
        {"name": "pumpCmdOut", "port_type": "PumpCommandPort", "direction": "out", "items": ["DoseCommand"]},
        {"name": "hmiPort", "port_type": "HmiDataPort", "direction": "inout", "items": ["ModeRequest", "OperatorDisplayData"]},
        {"name": "dataOut", "port_type": "ProcessDataPort", "direction": "out", "items": ["ProcessData", "AlarmEvent"]},
        {"name": "remoteAccessPort", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["EngineeringAccessData"]}
      ],
      "attributes": [
        {"name": "chlorineSetpoint", "type": "Real", "value": "0.3", "unit": "mg/L", "source_requirement": "WT-2"},
        {"name": "lowChlorineAlarmThreshold", "type": "Real", "value": "0.1", "unit": "mg/L", "source_requirement": "WT-3"},
        {"name": "highChlorineAlarmThreshold", "type": "Real", "value": "0.6", "unit": "mg/L", "source_requirement": "WT-3"},
        {"name": "alarmDelay", "type": "DurationValue", "value": "5", "unit": "min", "source_requirement": "WT-3"},
        {"name": "lowTankLevelWarning", "type": "Real", "value": "15", "unit": "%", "source_requirement": "WT-4"},
        {"name": "zeroFlowStopThreshold", "type": "Real", "value": "0", "unit": null, "source_requirement": "WT-7"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "FlowMeter", "usage_name": "flowMeter",
      "description": "Measures the treated water flow.",
      "parent": null,
      "ports": [{"name": "flowOut", "port_type": "FlowSignalPort", "direction": "out", "items": ["FlowMeasurement"]}],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "ChlorineAnalyser", "usage_name": "chlorineAnalyser",
      "description": "Online analyser measuring residual free chlorine at the outlet.",
      "parent": null,
      "ports": [{"name": "chlorineOut", "port_type": "ChlorineSignalPort", "direction": "out", "items": ["ChlorineMeasurement"]}],
      "attributes": [{"name": "measurementAccuracy", "type": "Real", "value": "0.02", "unit": "mg/L", "source_requirement": "WT-8"}],
      "multiplicity": null, "external": false
    },
    {
      "name": "TankLevelSensor", "usage_name": "tankLevelSensor",
      "description": "Measures hypochlorite tank level in percent.",
      "parent": null,
      "ports": [{"name": "levelOut", "port_type": "LevelSignalPort", "direction": "out", "items": ["TankLevelMeasurement"]}],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "DosingPump", "usage_name": "dosingPump",
      "description": "Metering pump delivering hypochlorite at the commanded rate.",
      "parent": null,
      "ports": [{"name": "pumpCmdIn", "port_type": "PumpCommandPort", "direction": "in", "items": ["DoseCommand"]}],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "LocalHmi", "usage_name": "localHmi",
      "description": "Local operator interface for auto/manual selection, manual dose entry, and display of values, alarms and warnings.",
      "parent": null,
      "ports": [
        {"name": "controllerPort", "port_type": "HmiDataPort", "direction": "inout", "items": ["ModeRequest", "OperatorDisplayData"]},
        {"name": "operatorPort", "port_type": "OperatorInteractionPort", "direction": "inout", "items": ["OperatorInteraction"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "ScadaGateway", "usage_name": "scadaGateway",
      "description": "Communications interface transmitting measured values and alarms to the utility SCADA.",
      "parent": null,
      "ports": [
        {"name": "dataIn", "port_type": "ProcessDataPort", "direction": "in", "items": ["ProcessData", "AlarmEvent"]},
        {"name": "scadaPort", "port_type": "ScadaLinkPort", "direction": "out", "items": ["ScadaTelegram"]}
      ],
      "attributes": [], "multiplicity": null, "external": false
    },
    {
      "name": "RemoteAccessGuard", "usage_name": "remoteAccessGuard",
      "description": "Security boundary for remote access to the controller (authentication, authorisation, encrypted channel) meeting IEC 62443 SL2.",
      "parent": null,
      "ports": [
        {"name": "controllerSide", "port_type": "RemoteAccessPort", "direction": "inout", "items": ["EngineeringAccessData"]},
        {"name": "remoteSide", "port_type": "RemoteLinkPort", "direction": "inout", "items": ["RemoteSession"]}
      ],
      "attributes": [{"name": "securityLevel", "type": "Integer", "value": "2", "unit": null, "source_requirement": "WT-9"}],
      "multiplicity": null, "external": false
    },
    {
      "name": "DataHistorian", "usage_name": "dataHistorian",
      "description": "Stores time-stamped chlorine values for at least 3 years.",
      "parent": null,
      "ports": [{"name": "recordIn", "port_type": "ProcessDataPort", "direction": "in", "items": ["ProcessData", "AlarmEvent"]}],
      "attributes": [{"name": "retentionPeriod", "type": "Real", "value": "3", "unit": "years", "source_requirement": "WT-10"}],
      "multiplicity": null, "external": false
    },
    {
      "name": "Operator", "usage_name": "operator",
      "description": "Plant operator using the local HMI.",
      "parent": null,
      "ports": [{"name": "hmiSide", "port_type": "OperatorInteractionPort", "direction": "inout", "items": ["OperatorInteraction"]}],
      "attributes": [], "multiplicity": null, "external": true
    },
    {
      "name": "UtilityScada", "usage_name": "utilityScada",
      "description": "Utility supervisory control and data acquisition system.",
      "parent": null,
      "ports": [{"name": "gatewaySide", "port_type": "ScadaLinkPort", "direction": "in", "items": ["ScadaTelegram"]}],
      "attributes": [], "multiplicity": null, "external": true
    }
  ],
  "port_types": [
    "FlowSignalPort", "ChlorineSignalPort", "LevelSignalPort", "PumpCommandPort", "HmiDataPort",
    "ProcessDataPort", "RemoteAccessPort", "RemoteLinkPort", "ScadaLinkPort", "OperatorInteractionPort"
  ],
  "interfaces": [
    "FlowSignalInterface", "ChlorineSignalInterface", "LevelSignalInterface", "PumpCommandInterface",
    "HmiInterface", "ProcessDataInterface", "RemoteAccessInterface", "ScadaInterface", "OperatorInterface"
  ],
  "connections": [
    {"name": "flowToController", "source": "flowMeter.flowOut", "target": "dosingController.flowIn", "interface": "FlowSignalInterface", "description": "Measured water flow to controller."},
    {"name": "chlorineToController", "source": "chlorineAnalyser.chlorineOut", "target": "dosingController.chlorineIn", "interface": "ChlorineSignalInterface", "description": "Outlet residual chlorine to controller."},
    {"name": "levelToController", "source": "tankLevelSensor.levelOut", "target": "dosingController.levelIn", "interface": "LevelSignalInterface", "description": "Tank level to controller."},
    {"name": "controllerToPump", "source": "dosingController.pumpCmdOut", "target": "dosingPump.pumpCmdIn", "interface": "PumpCommandInterface", "description": "Dose command to pump."},
    {"name": "controllerToHmi", "source": "dosingController.hmiPort", "target": "localHmi.controllerPort", "interface": "HmiInterface", "description": "Mode requests and display data/alarms/warnings."},
    {"name": "controllerToGateway", "source": "dosingController.dataOut", "target": "scadaGateway.dataIn", "interface": "ProcessDataInterface", "description": "Measured values and alarms for SCADA."},
    {"name": "controllerToHistorian", "source": "dosingController.dataOut", "target": "dataHistorian.recordIn", "interface": "ProcessDataInterface", "description": "Chlorine values for long-term records."},
    {"name": "controllerToRemoteGuard", "source": "dosingController.remoteAccessPort", "target": "remoteAccessGuard.controllerSide", "interface": "RemoteAccessInterface", "description": "All remote access to the controller passes through the guard."},
    {"name": "operatorToHmi", "source": "operator.hmiSide", "target": "localHmi.operatorPort", "interface": "OperatorInterface", "description": "Operator interaction."},
    {"name": "gatewayToScada", "source": "scadaGateway.scadaPort", "target": "utilityScada.gatewaySide", "interface": "ScadaInterface", "description": "Telemetry to utility SCADA."}
  ],
  "allocations": [
    {"requirement_id": "WT-1", "components": ["dosingController"], "rationale": "Feed-forward dose calculation from flow is controller logic."},
    {"requirement_id": "WT-2", "components": ["dosingController"], "rationale": "Feedback trim of dose using analyser value is controller logic."},
    {"requirement_id": "WT-3", "components": ["dosingController"], "rationale": "Threshold and 5 minute delay alarm evaluation is in the controller."},
    {"requirement_id": "WT-4", "components": ["dosingController"], "rationale": "Level threshold evaluation and warning generation; HMI displays it."},
    {"requirement_id": "WT-5", "components": ["scadaGateway"], "rationale": "Gateway transmits values and alarms to SCADA."},
    {"requirement_id": "WT-6", "components": ["localHmi"], "rationale": "Mode switching is performed by the operator on the local HMI; the controller honours the request."},
    {"requirement_id": "WT-7", "components": ["dosingController"], "rationale": "Zero-flow dosing inhibit is controller logic."},
    {"requirement_id": "WT-8", "components": ["chlorineAnalyser"], "rationale": "Accuracy is a property of the analyser."},
    {"requirement_id": "WT-9", "components": ["remoteAccessGuard"], "rationale": "Remote access protection is realised by the guard."},
    {"requirement_id": "WT-10", "components": ["dataHistorian"], "rationale": "Historian retains the records."}
  ],
  "verifications": [
    {"name": "verifyFlowProportionalDosing", "requirement_ids": ["WT-1"], "method": "test", "description": "Step the simulated flow signal and check the dose command scales proportionally."},
    {"name": "verifyResidualControl", "requirement_ids": ["WT-2"], "method": "test", "description": "Closed-loop test or simulation showing outlet residual settles at 0.3 mg/L after disturbances."},
    {"name": "verifyChlorineAlarms", "requirement_ids": ["WT-3"], "method": "test", "description": "Inject residual values below 0.1 and above 0.6 mg/L; check alarm only after more than 5 minutes."},
    {"name": "verifyTankLevelWarning", "requirement_ids": ["WT-4"], "method": "test", "description": "Lower simulated level below 15 % and check the operator warning."},
    {"name": "verifyScadaTransmission", "requirement_ids": ["WT-5"], "method": "test", "description": "Check values and alarms arrive at a SCADA test endpoint."},
    {"name": "verifyModeSwitching", "requirement_ids": ["WT-6"], "method": "demonstration", "description": "Operator switches auto/manual on the local HMI and dosing behaviour changes accordingly."},
    {"name": "verifyZeroFlowStop", "requirement_ids": ["WT-7"], "method": "test", "description": "Set flow to zero in auto mode and confirm dosing stops."},
    {"name": "verifyAnalyserAccuracy", "requirement_ids": ["WT-8"], "method": "test", "description": "Calibrate against reference standards and confirm error within ±0.02 mg/L."},
    {"name": "verifyRemoteAccessSecurity", "requirement_ids": ["WT-9"], "method": "analysis", "description": "IEC 62443-3-3 SL2 assessment of remote access, supported by penetration/inspection of the guard."},
    {"name": "verifyRecordRetention", "requirement_ids": ["WT-10"], "method": "inspection", "description": "Inspect historian storage sizing and retention configuration for at least 3 years."}
  ],
  "assumptions": [
    "Hypochlorite dosing is by a single metering pump whose rate is commanded by the controller.",
    "Dose is feed-forward on flow with feedback trim from the analyser (e.g. PI trim); the controller algorithm is not specified in the requirements.",
    "The 5 minute delay applies to both low and high alarm conditions.",
    "The low tank level warning is shown on the local HMI and also sent to SCADA as an alarm/event; the requirements only say 'warn the operator'.",
    "In manual mode the operator sets the dose rate on the local HMI; zero-flow stop (WT-7) is assumed to apply to automatic mode only, as stated, with manual-mode behaviour unspecified.",
    "WT-6 is allocated to LocalHmi; the controller's mode handling is considered supporting behaviour.",
    "Zero flow is detected as the flow measurement being at or below a configured noise deadband around 0; the 'zero' value is not verified in the source.",
    "Chlorine values recorded include alarm events; a historian is a separate component from the controller to meet the 3-year retention.",
    "Remote access is by a dedicated guard (firewall/VPN/authentication) between external networks and the controller; SL2 target is applied to this zone and conduit.",
    "Physical process elements (tank, pipework, sample line) are outside the logical architecture boundary.",
    "Signal interfaces (analogue/digital/fieldbus) are not specified and are left technology-neutral.",
    "Operator and UtilityScada are modelled as external actors only and carry no requirements.",
    "WT-8 accuracy is a ± tolerance, modelled as the attribute measurementAccuracy = 0.02 mg/L (magnitude)."
  ]
}
```