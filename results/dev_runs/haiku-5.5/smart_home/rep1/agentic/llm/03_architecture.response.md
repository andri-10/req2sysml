```json
{
  "system_name": "SmartHomeSystem",
  "description": "A local-first residential smart home system in which a SmartHomeHub on the home network orchestrates lighting, heating, door locking, motion sensing and video recording. The resident controls the home through a ResidentMobileApp that communicates with the hub over TLS 1.3 on the local network. The hub executes schedules and away-mode behaviour locally so that automations keep working without internet access, and it uses an external push notification service only for alerts that require internet reachability. Commands from the app must take effect within 1 second on the local network, and the hub must stay under 5 W in normal operation.",
  "boundary": [
    "Inside: SmartHomeHub, ResidentMobileApp, LightingController, HeatingController, DoorLock, MotionSensor, SecurityCamera, and the local-network communication between them",
    "Inside: hub-side automation logic for schedules (hallway lights, heating set points), away mode, and motion-triggered alerts",
    "Outside: the resident (external actor who uses the app)",
    "Outside: the internet connection and the external push notification service (used only to deliver alerts)",
    "Outside: the physical building, the sun (sunset time source), and the room temperature physics",
    "Outside: the power supply of the lamps, radiators, and locks other than the monitoring of the hub's own power draw"
  ],
  "components": [
    {
      "name": "SmartHomeHub",
      "usage_name": "hub",
      "description": "Central controller on the local network. Runs the local automation engine (schedules, away mode, motion-to-alert logic), relays commands from the mobile app to devices, and keeps executing automations when the internet is down.",
      "parent": null,
      "ports": [
        {"name": "appPort", "port_type": "SecureAppPort", "direction": "inout", "items": ["ApplicationCommand"]},
        {"name": "lightingPort", "port_type": "CommandPort", "direction": "out", "items": ["SwitchCommand"]},
        {"name": "heatingPort", "port_type": "CommandPort", "direction": "out", "items": ["SetPointCommand"]},
        {"name": "lockPort", "port_type": "CommandPort", "direction": "out", "items": ["LockCommand"]},
        {"name": "motionPort", "port_type": "EventPort", "direction": "in", "items": ["MotionEvent"]},
        {"name": "cameraPort", "port_type": "VideoRecordPort", "direction": "inout", "items": ["VideoClip"]},
        {"name": "pushPort", "port_type": "NotificationPort", "direction": "out", "items": ["PushNotification"]}
      ],
      "attributes": [
        {"name": "maxCommandLatency", "type": "DurationValue", "value": 1, "unit": "s", "source_requirement": "SH-07"},
        {"name": "hallwayLightsOffTime", "type": "String", "value": "23:00", "unit": null, "source_requirement": "SH-06"},
        {"name": "powerLimit", "type": "Real", "value": 5, "unit": "W", "source_requirement": "SH-11"},
        {"name": "awayModeActive", "type": "Boolean", "value": false, "unit": null, "source_requirement": "SH-03"}
      ],
      "multiplicity": "1",
      "external": false
    },
    {
      "name": "ResidentMobileApp",
      "usage_name": "mobileApp",
      "description": "Smartphone application used by the resident to switch lights, activate away mode, and set heating schedules. Its user interface is designed for elderly residents.",
      "parent": null,
      "ports": [
        {"name": "hubPort", "port_type": "SecureAppPort", "direction": "inout", "items": ["ApplicationCommand"]}
      ],
      "attributes": [
        {"name": "commandEffectLatency", "type": "DurationValue", "value": 1, "unit": "s", "source_requirement": "SH-07"}
      ],
      "multiplicity": "1",
      "external": false
    },
    {
      "name": "LightingController",
      "usage_name": "lightingController",
      "description": "Networked switch or dimmer actuator that turns individual lights on or off on command from the hub.",
      "parent": null,
      "ports": [
        {"name": "commandPort", "port_type": "CommandPort", "direction": "in", "items": ["SwitchCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "HeatingController",
      "usage_name": "heatingController",
      "description": "Room heating controller that regulates each room's temperature to the set point defined in the heating schedule held by the hub.",
      "parent": null,
      "ports": [
        {"name": "commandPort", "port_type": "CommandPort", "direction": "in", "items": ["SetPointCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "DoorLock",
      "usage_name": "doorLock",
      "description": "Electronic lock on an external door that can be locked on command from the hub.",
      "parent": null,
      "ports": [
        {"name": "commandPort", "port_type": "CommandPort", "direction": "in", "items": ["LockCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "MotionSensor",
      "usage_name": "motionSensor",
      "description": "Passive infrared sensor that reports motion events to the hub.",
      "parent": null,
      "ports": [
        {"name": "eventPort", "port_type": "EventPort", "direction": "out", "items": ["MotionEvent"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "SecurityCamera",
      "usage_name": "securityCamera",
      "description": "Camera that records a video clip when it detects motion and sends the clip to the hub for storage.",
      "parent": null,
      "ports": [
        {"name": "videoPort", "port_type": "VideoRecordPort", "direction": "inout", "items": ["VideoClip"]}
      ],
      "attributes": [
        {"name": "minClipDuration", "type": "DurationValue", "value": 30, "unit": "s", "source_requirement": "SH-05"}
      ],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "PushNotificationService",
      "usage_name": "pushNotificationService",
      "description": "External cloud service that delivers push notifications to the resident's phone. Reached through the internet connection.",
      "parent": null,
      "ports": [
        {"name": "inPort", "port_type": "NotificationPort", "direction": "in", "items": ["PushNotification"]}
      ],
      "attributes": [],
      "multiplicity": "1",
      "external": true
    }
  ],
  "port_types": [
    "CommandPort",
    "EventPort",
    "SecureAppPort",
    "VideoRecordPort",
    "NotificationPort"
  ],
  "interfaces": [
    "LocalNetworkInterface"
  ],
  "connections": [
    {"name": "appLink", "source": "mobileApp.hubPort", "target": "hub.appPort", "interface": "LocalNetworkInterface", "description": "TLS 1.3 encrypted application command channel on the local network"},
    {"name": "lightingLink", "source": "hub.lightingPort", "target": "lightingController.commandPort", "interface": null, "description": "Switch commands from hub to lights"},
    {"name": "heatingLink", "source": "hub.heatingPort", "target": "heatingController.commandPort", "interface": null, "description": "Set point commands from hub to heating controllers"},
    {"name": "lockLink", "source": "hub.lockPort", "target": "doorLock.commandPort", "interface": null, "description": "Lock commands from hub to external door locks"},
    {"name": "motionLink", "source": "motionSensor.eventPort", "target": "hub.motionPort", "interface": null, "description": "Motion events from sensors to hub"},
    {"name": "cameraLink", "source": "securityCamera.videoPort", "target": "hub.cameraPort", "interface": null, "description": "Recorded video clips from camera to hub"},
    {"name": "pushLink", "source": "hub.pushPort", "target": "pushNotificationService.inPort", "interface": null, "description": "Push alerts from hub to external service via the internet connection; not needed for local automations"}
  ],
  "allocations": [
    {"requirement_id": "SH-01", "components": ["mobileApp", "lightingController"], "rationale": "The app issues the on/off request and the lighting controller switches the light; the hub relays the command."},
    {"requirement_id": "SH-02", "components": ["heatingController"], "rationale": "Regulating room temperature to the scheduled set point is the heating controller's responsibility; the schedule is held by the hub."},
    {"requirement_id": "SH-03", "components": ["hub", "doorLock"], "rationale": "The hub detects away mode and commands the locks; the door locks execute the locking."},
    {"requirement_id": "SH-04", "components": ["motionSensor", "hub"], "rationale": "The sensor detects motion and reports it; the hub checks away mode and dispatches the push notification."},
    {"requirement_id": "SH-05", "components": ["securityCamera"], "rationale": "Motion-triggered recording with a minimum clip duration is an intrinsic camera function."},
    {"requirement_id": "SH-06", "components": ["hub", "lightingController"], "rationale": "The hub holds the sunset and 23:00 schedule; the lighting controller switches the hallway lights."},
    {"requirement_id": "SH-07", "components": ["hub", "mobileApp"], "rationale": "End-to-end command latency depends on the app issuing the command and the hub relaying it promptly over the local network."},
    {"requirement_id": "SH-08", "components": ["hub", "mobileApp"], "rationale": "TLS 1.3 must be terminated at both the app and the hub endpoints of the app link."},
    {"requirement_id": "SH-09", "components": ["hub"], "rationale": "Automation execution is local to the hub, so it must not depend on internet connectivity."},
    {"requirement_id": "SH-10", "components": ["mobileApp"], "rationale": "Usability for elderly residents is a property of the app's user interface."},
    {"requirement_id": "SH-11", "components": ["hub"], "rationale": "Power draw is a property of the hub hardware and its operating mode."}
  ],
  "verifications": [
    {"name": "verifyLightSwitching", "requirement_ids": ["SH-01"], "method": "demonstration", "description": "Switch each installed light on and off from the app and confirm the physical state changes."},
    {"name": "verifyHeatingSetPoint", "requirement_ids": ["SH-02"], "method": "test", "description": "Program set points per room and confirm each room's temperature settles within tolerance of its scheduled set point."},
    {"name": "verifyAwayModeLocking", "requirement_ids": ["SH-03"], "method": "test", "description": "Activate away mode and confirm every external door lock reports locked."},
    {"name": "verifyMotionAlertInAwayMode", "requirement_ids": ["SH-04"], "method": "test", "description": "With away mode active, trigger a motion sensor and confirm a push notification is received by the resident's phone."},
    {"name": "verifyClipRecording", "requirement_ids": ["SH-05"], "method": "test", "description": "Trigger camera motion and confirm a stored clip of at least 30 seconds is produced."},
    {"name": "verifyHallwayLightSchedule", "requirement_ids": ["SH-06"], "method": "test", "description": "Use a simulated clock and sunset time to confirm hallway lights turn on at sunset and off at 23:00."},
    {"name": "verifyCommandLatency", "requirement_ids": ["SH-07"], "method": "test", "description": "Measure time from app command issue to device state change on the local network across repeated trials; confirm all are within 1 second."},
    {"name": "verifyTls13Encryption", "requirement_ids": ["SH-08"], "method": "inspection", "description": "Inspect the app-to-hub connection with a protocol analyser and confirm TLS 1.3 is negotiated and no plaintext traffic is present."},
    {"name": "verifyOfflineAutomation", "requirement_ids": ["SH-09"], "method": "test", "description": "Disconnect the internet, then confirm scheduled and motion-triggered automations still execute on the hub."},
    {"name": "verifyElderlyUsability", "requirement_ids": ["SH-10"], "method": "demonstration", "description": "Have elderly test users complete core tasks (light control, away mode, heating schedule) and measure task success and time against agreed criteria."},
    {"name": "verifyHubPowerDraw", "requirement_ids": ["SH-11"], "method": "test", "description": "Measure hub power draw in normal operation with a power meter and confirm it is below 5 W."}
  ],
  "assumptions": [
    "The hub has a real-time clock and knows the local sunset time (for example through a configured location or a time-of-day table).",
    "Devices (lights, radiators or valves, locks, cameras, sensors) communicate with the hub over the local network or a local protocol; the hub is the only controller of devices.",
    "Heating set points are defined per room in a schedule stored on the hub.",
    "Each room has a temperature sensor, or the heating controller provides temperature feedback, so the room temperature can be maintained at its set point.",
    "Away mode is activated and deactivated from the mobile app and is stored on the hub.",
    "Video clips are stored locally on the hub or on local storage; storage capacity and retention policy are not specified.",
    "Push notifications require internet access; the external push service is therefore outside the boundary and only used for alerts.",
    "Elderly-user suitability is assessed through usability testing with elderly residents; specific accessibility standards are not stated.",
    "The mobile app runs on the resident's own smartphone and is not a separate hardware device.",
    "The hub's power limit of 5 W applies to the hub hardware only, not to attached devices.",
    "Only one hub is installed per home, so the hub has a multiplicity of 1."
  ]
}
```