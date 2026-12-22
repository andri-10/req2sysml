```json
{
  "system_name": "InsulinPump",
  "description": "A wearable insulin pump that delivers basal insulin from a programmable 24-hour profile and patient-requested boluses. It receives CGM glucose readings every 5 minutes and suspends basal delivery on low glucose. A TherapyController decides what to deliver. An independent SafetyMonitor gates every delivery command and watches delivery feedback, so that a single fault cannot cause more than 0.5 units of over-delivery, and it detects occlusions before more than 1 unit is missed. A DeliveryMechanism holds the reservoir and meters the insulin. A PowerSupply reports battery state. A UserInterface shows status and raises alarms and warnings. A CommunicationModule accepts data and commands only from paired devices. All pump software is developed to IEC 62304 class C.",
  "boundary": [
    "Inside: TherapyController, SafetyMonitor, DeliveryMechanism (including the insulin reservoir and occlusion sensing), PowerSupply (battery), UserInterface, CommunicationModule, and the pump software running on them.",
    "Outside: Patient (user), Cgm (continuous glucose monitor), PairedDevice (e.g. remote controller or smartphone app), and the infusion set and body.",
    "The insulin cartridge and infusion set are physically outside the system. The reservoir level and the downstream occlusion are observed through the DeliveryMechanism."
  ],
  "components": [
    {
      "name": "TherapyController",
      "usage_name": "therapyController",
      "description": "Holds the programmable 24-hour basal profile and validates bolus requests against the allowed range. It consumes CGM readings, suspends basal delivery below the glucose threshold, and issues delivery commands. It also derives the display data (remaining insulin, battery status, last bolus) and the depletion warnings.",
      "parent": null,
      "ports": [
        {"name": "glucoseIn", "port_type": "GlucoseDataPort", "direction": "in", "items": ["GlucoseReading"]},
        {"name": "commandIn", "port_type": "PumpCommandPort", "direction": "in", "items": ["PumpCommand"]},
        {"name": "bolusRequestIn", "port_type": "BolusRequestPort", "direction": "in", "items": ["BolusRequest"]},
        {"name": "deliveryCmdOut", "port_type": "DeliveryCommandPort", "direction": "out", "items": ["DeliveryCommand"]},
        {"name": "deliveryStatusIn", "port_type": "DeliveryStatusPort", "direction": "in", "items": ["DeliveryStatus"]},
        {"name": "powerStatusIn", "port_type": "PowerStatusPort", "direction": "in", "items": ["BatteryStatus"]},
        {"name": "displayOut", "port_type": "DisplayDataPort", "direction": "out", "items": ["DisplayData", "DepletionWarning"]}
      ],
      "attributes": [
        {"name": "basalProfileDuration", "type": "DurationValue", "value": "24", "unit": "hour", "source_requirement": "IP-01"},
        {"name": "bolusMin", "type": "Real", "value": "0.05", "unit": "units", "source_requirement": "IP-02"},
        {"name": "bolusMax", "type": "Real", "value": "25", "unit": "units", "source_requirement": "IP-02"},
        {"name": "basalSuspendThreshold", "type": "Real", "value": "70", "unit": "mg/dL", "source_requirement": "IP-04"},
        {"name": "depletionWarningLeadTime", "type": "DurationValue", "value": "4", "unit": "hour", "source_requirement": "IP-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyMonitor",
      "usage_name": "safetyMonitor",
      "description": "Independent supervisor on a separate channel that gates all delivery commands, cross-checks commanded against measured delivery, and can inhibit delivery. It detects occlusions from delivery feedback and raises alarms.",
      "parent": null,
      "ports": [
        {"name": "deliveryCmdIn", "port_type": "DeliveryCommandPort", "direction": "in", "items": ["DeliveryCommand"]},
        {"name": "deliveryCmdOut", "port_type": "DeliveryCommandPort", "direction": "out", "items": ["DeliveryCommand"]},
        {"name": "sensorIn", "port_type": "DeliveryStatusPort", "direction": "in", "items": ["DeliveryStatus"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["Alarm"]}
      ],
      "attributes": [
        {"name": "maxExcessDeliveryUnderSingleFault", "type": "Real", "value": "0.5", "unit": "units", "source_requirement": "IP-07"},
        {"name": "maxMissedInsulinBeforeOcclusionAlarm", "type": "Real", "value": "1", "unit": "units", "source_requirement": "IP-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DeliveryMechanism",
      "usage_name": "deliveryMechanism",
      "description": "Reservoir, drive and metering hardware that delivers basal and bolus insulin. It senses the delivered volume, the reservoir level and the delivery pressure or occlusion state.",
      "parent": null,
      "ports": [
        {"name": "deliveryCmdIn", "port_type": "DeliveryCommandPort", "direction": "in", "items": ["DeliveryCommand"]},
        {"name": "statusOut", "port_type": "DeliveryStatusPort", "direction": "out", "items": ["DeliveryStatus"]},
        {"name": "statusToSafetyOut", "port_type": "DeliveryStatusPort", "direction": "out", "items": ["DeliveryStatus"]}
      ],
      "attributes": [
        {"name": "bolusAccuracy", "type": "Real", "value": "5", "unit": "%", "source_requirement": "IP-08"},
        {"name": "bolusAccuracyMinVolume", "type": "Real", "value": "1", "unit": "units", "source_requirement": "IP-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerSupply",
      "usage_name": "powerSupply",
      "description": "Battery and its monitoring. It reports the battery state and remaining runtime.",
      "parent": null,
      "ports": [
        {"name": "statusOut", "port_type": "PowerStatusPort", "direction": "out", "items": ["BatteryStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "UserInterface",
      "usage_name": "userInterface",
      "description": "Display and input elements. It shows remaining insulin, battery status and last bolus, accepts bolus requests from the patient, and presents alarms and depletion warnings.",
      "parent": null,
      "ports": [
        {"name": "patientIo", "port_type": "PatientInteractionPort", "direction": "inout", "items": ["PatientInput", "PatientOutput"]},
        {"name": "bolusRequestOut", "port_type": "BolusRequestPort", "direction": "out", "items": ["BolusRequest"]},
        {"name": "displayIn", "port_type": "DisplayDataPort", "direction": "in", "items": ["DisplayData", "DepletionWarning"]},
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["Alarm"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CommunicationModule",
      "usage_name": "communicationModule",
      "description": "Wireless link to the CGM and to paired devices. It manages pairing and authentication, receives CGM readings every 5 minutes, and forwards commands only if they come from paired devices.",
      "parent": null,
      "ports": [
        {"name": "cgmLink", "port_type": "CgmLinkPort", "direction": "in", "items": ["GlucoseReading"]},
        {"name": "deviceLink", "port_type": "PairedDeviceLinkPort", "direction": "inout", "items": ["PumpCommand"]},
        {"name": "glucoseOut", "port_type": "GlucoseDataPort", "direction": "out", "items": ["GlucoseReading"]},
        {"name": "commandOut", "port_type": "PumpCommandPort", "direction": "out", "items": ["PumpCommand"]}
      ],
      "attributes": [
        {"name": "cgmReadingInterval", "type": "DurationValue", "value": "5", "unit": "minute", "source_requirement": "IP-03"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Patient",
      "usage_name": "patient",
      "description": "Person wearing the pump. Programs the profile, requests boluses and responds to alarms.",
      "parent": null,
      "ports": [
        {"name": "interactionPort", "port_type": "PatientInteractionPort", "direction": "inout", "items": ["PatientInput", "PatientOutput"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Cgm",
      "usage_name": "cgm",
      "description": "External continuous glucose monitor that sends glucose readings.",
      "parent": null,
      "ports": [
        {"name": "dataOut", "port_type": "CgmLinkPort", "direction": "out", "items": ["GlucoseReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PairedDevice",
      "usage_name": "pairedDevice",
      "description": "External device (e.g. remote controller or phone app) that has been paired with the pump and can send commands.",
      "parent": null,
      "ports": [
        {"name": "linkPort", "port_type": "PairedDeviceLinkPort", "direction": "inout", "items": ["PumpCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "GlucoseDataPort",
    "PumpCommandPort",
    "BolusRequestPort",
    "DeliveryCommandPort",
    "DeliveryStatusPort",
    "PowerStatusPort",
    "DisplayDataPort",
    "AlarmPort",
    "PatientInteractionPort",
    "CgmLinkPort",
    "PairedDeviceLinkPort"
  ],
  "interfaces": [
    "CgmDataInterface",
    "PairedDeviceInterface",
    "PatientInterface",
    "InternalDataInterface",
    "DeliveryControlInterface"
  ],
  "connections": [
    {"name": "cgmToComm", "source": "cgm.dataOut", "target": "communicationModule.cgmLink", "interface": "CgmDataInterface", "description": "CGM glucose readings every 5 minutes."},
    {"name": "pairedDeviceToComm", "source": "pairedDevice.linkPort", "target": "communicationModule.deviceLink", "interface": "PairedDeviceInterface", "description": "Commands and data exchange with paired devices only."},
    {"name": "commGlucoseToTherapy", "source": "communicationModule.glucoseOut", "target": "therapyController.glucoseIn", "interface": "InternalDataInterface", "description": "Glucose readings forwarded to therapy logic."},
    {"name": "commCommandToTherapy", "source": "communicationModule.commandOut", "target": "therapyController.commandIn", "interface": "InternalDataInterface", "description": "Commands from authenticated paired devices."},
    {"name": "patientToUi", "source": "patient.interactionPort", "target": "userInterface.patientIo", "interface": "PatientInterface", "description": "Patient input and displayed or alarm output."},
    {"name": "uiBolusToTherapy", "source": "userInterface.bolusRequestOut", "target": "therapyController.bolusRequestIn", "interface": "InternalDataInterface", "description": "Bolus requests entered by the patient."},
    {"name": "therapyToSafety", "source": "therapyController.deliveryCmdOut", "target": "safetyMonitor.deliveryCmdIn", "interface": "DeliveryControlInterface", "description": "Delivery commands pass through the safety gate."},
    {"name": "safetyToDelivery", "source": "safetyMonitor.deliveryCmdOut", "target": "deliveryMechanism.deliveryCmdIn", "interface": "DeliveryControlInterface", "description": "Verified or inhibited commands reach the actuator."},
    {"name": "deliveryStatusToTherapy", "source": "deliveryMechanism.statusOut", "target": "therapyController.deliveryStatusIn", "interface": "InternalDataInterface", "description": "Reservoir level and delivered volumes for display and warnings."},
    {"name": "deliveryStatusToSafety", "source": "deliveryMechanism.statusToSafetyOut", "target": "safetyMonitor.sensorIn", "interface": "InternalDataInterface", "description": "Delivery feedback and occlusion sensing for the independent monitor."},
    {"name": "powerToTherapy", "source": "powerSupply.statusOut", "target": "therapyController.powerStatusIn", "interface": "InternalDataInterface", "description": "Battery status and remaining runtime."},
    {"name": "therapyToUiDisplay", "source": "therapyController.displayOut", "target": "userInterface.displayIn", "interface": "InternalDataInterface", "description": "Display data and depletion warnings."},
    {"name": "safetyToUiAlarm", "source": "safetyMonitor.alarmOut", "target": "userInterface.alarmIn", "interface": "InternalDataInterface", "description": "Occlusion and fault alarms."}
  ],
  "allocations": [
    {"requirement_id": "IP-01", "components": ["therapyController"], "rationale": "The therapy controller stores the 24-hour basal profile and schedules basal delivery commands."},
    {"requirement_id": "IP-02", "components": ["userInterface", "therapyController"], "rationale": "The UI accepts the bolus request and the therapy controller enforces the 0.05 to 25 unit range."},
    {"requirement_id": "IP-03", "components": ["communicationModule", "therapyController"], "rationale": "The communication module receives the CGM link every 5 minutes and the therapy controller consumes the readings."},
    {"requirement_id": "IP-04", "components": ["therapyController"], "rationale": "The therapy controller compares glucose to 70 mg/dL and suspends basal commands."},
    {"requirement_id": "IP-05", "components": ["userInterface", "therapyController"], "rationale": "The therapy controller supplies the display data and the UI shows it."},
    {"requirement_id": "IP-06", "components": ["safetyMonitor", "deliveryMechanism"], "rationale": "The delivery mechanism senses the occlusion and the safety monitor detects it and alarms within the missed-insulin limit."},
    {"requirement_id": "IP-07", "components": ["safetyMonitor"], "rationale": "An independent monitor gates and cross-checks delivery to limit the effect of a single fault to 0.5 units."},
    {"requirement_id": "IP-08", "components": ["deliveryMechanism"], "rationale": "Metering accuracy is a property of the delivery hardware."},
    {"requirement_id": "IP-09", "components": ["therapyController"], "rationale": "The therapy controller predicts battery and reservoir depletion from the status inputs and issues the warning 4 hours ahead."},
    {"requirement_id": "IP-10", "components": ["communicationModule"], "rationale": "Pairing and authentication are enforced at the wireless interface before commands are forwarded."},
    {"requirement_id": "IP-11", "components": ["therapyController", "safetyMonitor", "deliveryMechanism", "powerSupply", "userInterface", "communicationModule"], "rationale": "The development process requirement applies to the software of every internal component."}
  ],
  "verifications": [
    {"name": "verifyBasalProfile", "requirement_ids": ["IP-01"], "method": "test", "description": "Program a 24-hour profile and check the commanded basal rate in every hour segment."},
    {"name": "verifyBolusRange", "requirement_ids": ["IP-02"], "method": "test", "description": "Request boluses at 0.05 and 25 units (accepted) and just outside the range (rejected)."},
    {"name": "verifyCgmReception", "requirement_ids": ["IP-03"], "method": "test", "description": "Feed a simulated CGM and check that the pump receives a reading every 5 minutes."},
    {"name": "verifyLowGlucoseSuspend", "requirement_ids": ["IP-04"], "method": "test", "description": "Inject glucose values around 70 mg/dL and check that basal delivery is suspended below 70."},
    {"name": "verifyDisplayContent", "requirement_ids": ["IP-05"], "method": "demonstration", "description": "Show that the display presents remaining insulin, battery status and last bolus."},
    {"name": "verifyOcclusionDetection", "requirement_ids": ["IP-06"], "method": "test", "description": "Create an occlusion on a test bench and measure the missed insulin when the alarm is raised (at most 1 unit)."},
    {"name": "verifySingleFaultSafety", "requirement_ids": ["IP-07"], "method": "analysis", "description": "FMEA/FTA and fault injection to show that no single fault leads to more than 0.5 units of excess delivery."},
    {"name": "verifyBolusAccuracy", "requirement_ids": ["IP-08"], "method": "test", "description": "Gravimetric measurement of delivered volume for boluses of 1 unit or more, with a result within ±5 %."},
    {"name": "verifyDepletionWarning", "requirement_ids": ["IP-09"], "method": "test", "description": "Drain the battery and reservoir at the maximum consumption rate and check the warning at least 4 hours before depletion."},
    {"name": "verifyPairingSecurity", "requirement_ids": ["IP-10"], "method": "test", "description": "Send commands from paired and unpaired devices and check that only paired devices are accepted."},
    {"name": "verifyIec62304Compliance", "requirement_ids": ["IP-11"], "method": "inspection", "description": "Audit the lifecycle documents and records against the IEC 62304 class C process."}
  ],
  "assumptions": [
    "The SafetyMonitor is independent of the TherapyController (separate processing channel or diverse implementation). This is an architectural choice to meet the single-fault requirement IP-07, which the requirements do not state.",
    "All delivery commands pass through the SafetyMonitor, which can inhibit delivery. The requirements do not state this gating topology.",
    "The occlusion is detected by the SafetyMonitor from DeliveryMechanism pressure or flow feedback. The sensing technique is not specified.",
    "Remaining insulin is derived from the DeliveryMechanism reservoir sensing. A separate Reservoir component is not needed.",
    "The 'last bolus' is stored by the TherapyController for display. No separate data-logging component is introduced.",
    "Depletion warnings for battery and reservoir are computed by the TherapyController from predicted runtime or volume at the current consumption rate, and presented by the UserInterface.",
    "Pairing is established by an unspecified user-initiated procedure and enforced in the CommunicationModule. The authentication mechanism is not specified.",
    "The CGM is connected wirelessly via the CommunicationModule. The CGM is treated as a paired device, but the CGM readings use a separate link port.",
    "Power distribution from the PowerSupply to the other components is not modelled as a logical connection. Only battery status is exchanged.",
    "The basal profile is programmed through the UserInterface or a paired device. The mechanism is not specified.",
    "Basal delivery resumes automatically when the glucose is no longer below 70 mg/dL. Resumption behaviour is not specified.",
    "IEC 62304 class C is allocated to all internal components, since all of them contain software.",
    "The ±5 % accuracy of IP-08 is allocated to the DeliveryMechanism hardware, while the SafetyMonitor only supervises gross deviations."
  ]
}
```