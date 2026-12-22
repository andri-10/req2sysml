# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "SH-01",
  "original_text": "The resident shall be able to switch any light on or off from the mobile app.",
  "normalized_text": "The system shall enable the resident to switch any light on or off from the mobile app.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-02",
  "original_text": "The system shall maintain each room at the temperature set point defined in the heating schedule.",
  "normalized_text": "The system shall maintain each room at the temperature set point defined in the heating schedule.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-03",
  "original_text": "The system shall lock all external doors when the resident activates away mode.",
  "normalized_text": "The system shall lock all external doors when the resident activates away mode.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-04",
  "original_text": "The system shall send a push notification to the resident when motion is detected while away mode is active.",
  "normalized_text": "The system shall send a push notification to the resident when motion is detected while away mode is active.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SH-05",
  "original_text": "The system shall record a video clip of at least 30 seconds when a security camera detects motion.",
  "normalized_text": "The system shall record a video clip of at least 30 seconds when a security camera detects motion.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "video clip duration",
    "operator": ">=",
    "value": "30",
    "unit": "s",
    "source_quote": "record a video clip of at least 30 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SH-06",
  "original_text": "The system shall turn on the hallway lights at sunset and turn them off at 23:00.",
  "normalized_text": "The system shall turn on the hallway lights at sunset and turn them off at 23:00.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "hallway lights off time",
    "operator": "=",
    "value": "23:00",
    "unit": "",
    "source_quote": "turn them off at 23:00",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SH-07",
  "original_text": "Commands issued from the mobile app shall take effect within 1 second on the local network.",
  "normalized_text": "The system shall cause commands issued from the mobile app to take effect within 1 second on the local network.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "command effect latency",
    "operator": "<=",
    "value": "1",
    "unit": "s",
    "source_quote": "take effect within 1 second on the local network",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SH-08",
  "original_text": "All communication between the mobile app and the hub shall be encrypted using TLS 1.3.",
  "normalized_text": "The system shall encrypt all communication between the mobile app and the hub using TLS 1.3.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "SH-09",
  "original_text": "The hub shall continue executing local automations when the internet connection is unavailable.",
  "normalized_text": "The hub shall continue executing local automations when the internet connection is unavailable.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "SH-10",
  "original_text": "The mobile app shall be intuitive for elderly residents.",
  "normalized_text": "The mobile app shall be intuitive for elderly residents.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 },
 {
  "id": "SH-11",
  "original_text": "The hub shall consume less than 5 W in normal operation.",
  "normalized_text": "The hub shall consume less than 5 W in normal operation.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "power consumption",
    "operator": "<",
    "value": "5",
    "unit": "W",
    "source_quote": "consume less than 5 W in normal operation",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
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
   "ports": [
    {
     "name": "appPort",
     "port_type": "SecureAppPort",
     "direction": "inout",
     "items": [
      "ApplicationCommand"
     ]
    },
    {
     "name": "lightingPort",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "SwitchCommand"
     ]
    },
    {
     "name": "heatingPort",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "SetPointCommand"
     ]
    },
    {
     "name": "lockPort",
     "port_type": "CommandPort",
     "direction": "out",
     "items": [
      "LockCommand"
     ]
    },
    {
     "name": "motionPort",
     "port_type": "EventPort",
     "direction": "in",
     "items": [
      "MotionEvent"
     ]
    },
    {
     "name": "cameraPort",
     "port_type": "VideoRecordPort",
     "direction": "inout",
     "items": [
      "VideoClip"
     ]
    },
    {
     "name": "pushPort",
     "port_type": "NotificationPort",
     "direction": "out",
     "items": [
      "PushNotification"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCommandLatency",
     "type": "DurationValue",
     "value": "1",
     "unit": "s",
     "source_requirement": "SH-07"
    },
    {
     "name": "hallwayLightsOffTime",
     "type": "String",
     "value": "23:00",
     "source_requirement": "SH-06"
    },
    {
     "name": "powerLimit",
     "type": "Real",
     "value": "5",
     "unit": "W",
     "source_requirement": "SH-11"
    },
    {
     "name": "awayModeActive",
     "type": "Boolean",
     "value": "false",
     "source_requirement": "SH-03"
    }
   ],
   "multiplicity": "1",
   "external": false
  },
  {
   "name": "ResidentMobileApp",
   "usage_name": "mobileApp",
   "description": "Smartphone application used by the resident to switch lights, activate away mode, and set heating schedules. Its user interface is designed for elderly residents.",
   "ports": [
    {
     "name": "hubPort",
     "port_type": "SecureAppPort",
     "direction": "inout",
     "items": [
      "ApplicationCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "commandEffectLatency",
     "type": "DurationValue",
     "value": "1",
     "unit": "s",
     "source_requirement": "SH-07"
    }
   ],
   "multiplicity": "1",
   "external": false
  },
  {
   "name": "LightingController",
   "usage_name": "lightingController",
   "description": "Networked switch or dimmer actuator that turns individual lights on or off on command from the hub.",
   "ports": [
    {
     "name": "commandPort",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "SwitchCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "HeatingController",
   "usage_name": "heatingController",
   "description": "Room heating controller that regulates each room's temperature to the set point defined in the heating schedule held by the hub.",
   "ports": [
    {
     "name": "commandPort",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "SetPointCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "DoorLock",
   "usage_name": "doorLock",
   "description": "Electronic lock on an external door that can be locked on command from the hub.",
   "ports": [
    {
     "name": "commandPort",
     "port_type": "CommandPort",
     "direction": "in",
     "items": [
      "LockCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "MotionSensor",
   "usage_name": "motionSensor",
   "description": "Passive infrared sensor that reports motion events to the hub.",
   "ports": [
    {
     "name": "eventPort",
     "port_type": "EventPort",
     "direction": "out",
     "items": [
      "MotionEvent"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "SecurityCamera",
   "usage_name": "securityCamera",
   "description": "Camera that records a video clip when it detects motion and sends the clip to the hub for storage.",
   "ports": [
    {
     "name": "videoPort",
     "port_type": "VideoRecordPort",
     "direction": "inout",
     "items": [
      "VideoClip"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minClipDuration",
     "type": "DurationValue",
     "value": "30",
     "unit": "s",
     "source_requirement": "SH-05"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "PushNotificationService",
   "usage_name": "pushNotificationService",
   "description": "External cloud service that delivers push notifications to the resident's phone. Reached through the internet connection.",
   "ports": [
    {
     "name": "inPort",
     "port_type": "NotificationPort",
     "direction": "in",
     "items": [
      "PushNotification"
     ]
    }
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
  {
   "name": "appLink",
   "source": "mobileApp.hubPort",
   "target": "hub.appPort",
   "interface": "LocalNetworkInterface",
   "description": "TLS 1.3 encrypted application command channel on the local network"
  },
  {
   "name": "lightingLink",
   "source": "hub.lightingPort",
   "target": "lightingController.commandPort",
   "description": "Switch commands from hub to lights"
  },
  {
   "name": "heatingLink",
   "source": "hub.heatingPort",
   "target": "heatingController.commandPort",
   "description": "Set point commands from hub to heating controllers"
  },
  {
   "name": "lockLink",
   "source": "hub.lockPort",
   "target": "doorLock.commandPort",
   "description": "Lock commands from hub to external door locks"
  },
  {
   "name": "motionLink",
   "source": "motionSensor.eventPort",
   "target": "hub.motionPort",
   "description": "Motion events from sensors to hub"
  },
  {
   "name": "cameraLink",
   "source": "securityCamera.videoPort",
   "target": "hub.cameraPort",
   "description": "Recorded video clips from camera to hub"
  },
  {
   "name": "pushLink",
   "source": "hub.pushPort",
   "target": "pushNotificationService.inPort",
   "description": "Push alerts from hub to external service via the internet connection; not needed for local automations"
  }
 ],
 "allocations": [
  {
   "requirement_id": "SH-01",
   "components": [
    "mobileApp",
    "lightingController"
   ],
   "rationale": "The app issues the on/off request and the lighting controller switches the light; the hub relays the command."
  },
  {
   "requirement_id": "SH-02",
   "components": [
    "heatingController"
   ],
   "rationale": "Regulating room temperature to the scheduled set point is the heating controller's responsibility; the schedule is held by the hub."
  },
  {
   "requirement_id": "SH-03",
   "components": [
    "hub",
    "doorLock"
   ],
   "rationale": "The hub detects away mode and commands the locks; the door locks execute the locking."
  },
  {
   "requirement_id": "SH-04",
   "components": [
    "motionSensor",
    "hub"
   ],
   "rationale": "The sensor detects motion and reports it; the hub checks away mode and dispatches the push notification."
  },
  {
   "requirement_id": "SH-05",
   "components": [
    "securityCamera"
   ],
   "rationale": "Motion-triggered recording with a minimum clip duration is an intrinsic camera function."
  },
  {
   "requirement_id": "SH-06",
   "components": [
    "hub",
    "lightingController"
   ],
   "rationale": "The hub holds the sunset and 23:00 schedule; the lighting controller switches the hallway lights."
  },
  {
   "requirement_id": "SH-07",
   "components": [
    "hub",
    "mobileApp"
   ],
   "rationale": "End-to-end command latency depends on the app issuing the command and the hub relaying it promptly over the local network."
  },
  {
   "requirement_id": "SH-08",
   "components": [
    "hub",
    "mobileApp"
   ],
   "rationale": "TLS 1.3 must be terminated at both the app and the hub endpoints of the app link."
  },
  {
   "requirement_id": "SH-09",
   "components": [
    "hub"
   ],
   "rationale": "Automation execution is local to the hub, so it must not depend on internet connectivity."
  },
  {
   "requirement_id": "SH-10",
   "components": [
    "mobileApp"
   ],
   "rationale": "Usability for elderly residents is a property of the app's user interface."
  },
  {
   "requirement_id": "SH-11",
   "components": [
    "hub"
   ],
   "rationale": "Power draw is a property of the hub hardware and its operating mode."
  }
 ],
 "verifications": [
  {
   "name": "verifyLightSwitching",
   "requirement_ids": [
    "SH-01"
   ],
   "method": "demonstration",
   "description": "Switch each installed light on and off from the app and confirm the physical state changes."
  },
  {
   "name": "verifyHeatingSetPoint",
   "requirement_ids": [
    "SH-02"
   ],
   "method": "test",
   "description": "Program set points per room and confirm each room's temperature settles within tolerance of its scheduled set point."
  },
  {
   "name": "verifyAwayModeLocking",
   "requirement_ids": [
    "SH-03"
   ],
   "method": "test",
   "description": "Activate away mode and confirm every external door lock reports locked."
  },
  {
   "name": "verifyMotionAlertInAwayMode",
   "requirement_ids": [
    "SH-04"
   ],
   "method": "test",
   "description": "With away mode active, trigger a motion sensor and confirm a push notification is received by the resident's phone."
  },
  {
   "name": "verifyClipRecording",
   "requirement_ids": [
    "SH-05"
   ],
   "method": "test",
   "description": "Trigger camera motion and confirm a stored clip of at least 30 seconds is produced."
  },
  {
   "name": "verifyHallwayLightSchedule",
   "requirement_ids": [
    "SH-06"
   ],
   "method": "test",
   "description": "Use a simulated clock and sunset time to confirm hallway lights turn on at sunset and off at 23:00."
  },
  {
   "name": "verifyCommandLatency",
   "requirement_ids": [
    "SH-07"
   ],
   "method": "test",
   "description": "Measure time from app command issue to device state change on the local network across repeated trials; confirm all are within 1 second."
  },
  {
   "name": "verifyTls13Encryption",
   "requirement_ids": [
    "SH-08"
   ],
   "method": "inspection",
   "description": "Inspect the app-to-hub connection with a protocol analyser and confirm TLS 1.3 is negotiated and no plaintext traffic is present."
  },
  {
   "name": "verifyOfflineAutomation",
   "requirement_ids": [
    "SH-09"
   ],
   "method": "test",
   "description": "Disconnect the internet, then confirm scheduled and motion-triggered automations still execute on the hub."
  },
  {
   "name": "verifyElderlyUsability",
   "requirement_ids": [
    "SH-10"
   ],
   "method": "demonstration",
   "description": "Have elderly test users complete core tasks (light control, away mode, heating schedule) and measure task success and time against agreed criteria."
  },
  {
   "name": "verifyHubPowerDraw",
   "requirement_ids": [
    "SH-11"
   ],
   "method": "test",
   "description": "Measure hub power draw in normal operation with a power meter and confirm it is below 5 W."
  }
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

