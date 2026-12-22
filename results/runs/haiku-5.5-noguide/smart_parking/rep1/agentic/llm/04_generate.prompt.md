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
  "id": "R-001",
  "original_text": "Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it.",
  "normalized_text": "The system shall equip each parking space with a sensor that detects whether a vehicle occupies it.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
  "normalized_text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
  "normalized_text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "original_text": "The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.",
  "normalized_text": "The system shall keep the entry barrier closed when the car park is full, except for vehicles with a valid season ticket.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "Drivers shall be able to check the current number of free spaces in a mobile app before arriving.",
  "normalized_text": "The system shall allow drivers to check the current number of free spaces in a mobile app before arriving.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "original_text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
  "normalized_text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state.",
  "normalized_text": "The system shall update displayed occupancy figures no later than 5 seconds after a parking space changes state.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "occupancy display update latency",
    "operator": "<=",
    "value": "5",
    "unit": "s",
    "source_quote": "no later than 5 seconds after a space changes state",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-008",
  "original_text": "Licence plates shall be recognised correctly in at least 98 percent of passages in daylight.",
  "normalized_text": "The system shall recognise licence plates correctly in at least 98 percent of passages in daylight.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "licence plate recognition rate",
    "operator": ">=",
    "value": "98",
    "unit": "percent",
    "source_quote": "recognised correctly in at least 98 percent of passages in daylight",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-009",
  "original_text": "Space sensors shall operate at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "normalized_text": "The system space sensors shall operate at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "ambient temperature",
    "operator": ">=",
    "value": "-20",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "ambient temperature",
    "operator": "<=",
    "value": "50",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-010",
  "original_text": "Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.",
  "normalized_text": "The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding.",
  "type": "non-functional",
  "subtype": "privacy",
  "constraints": [
   {
    "parameter": "licence plate data deletion time after vehicle departure",
    "operator": "=",
    "value": "24",
    "unit": "hours",
    "source_quote": "deleted 24 hours after the vehicle has left",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "CarParkManagementSystem",
 "description": "The CarParkManagementSystem monitors occupancy of every parking space, presents free-space counts per level at the level entrances and in a mobile app, and controls entry through a licence-plate-based barrier. Each space sensor reports state changes to a central occupancy manager, which aggregates them into per-level free-space counts within the 5-second latency bound. A plate reader at each gate captures licence plates for entering and leaving vehicles; a barrier controller uses the free-space count and season-ticket validity to decide whether to open the barrier. A parking session manager derives each vehicle's parking duration and transmits it to the external city payment platform on departure. A licence-plate retention manager deletes plate data 24 hours after departure unless payment is outstanding.",
 "boundary": [
  "INSIDE: spaceSensor (space occupancy sensing and environmental operation)",
  "INSIDE: occupancyManager (state aggregation and free-space counting)",
  "INSIDE: levelDisplay (per-level free-space display at level entrances)",
  "INSIDE: mobileApp (driver access to free-space counts before arrival)",
  "INSIDE: platereader (licence plate capture at entry and exit gates)",
  "INSIDE: barrierController (entry barrier control and season-ticket check)",
  "INSIDE: parkingSessionManager (entry/exit pairing, duration calculation, payment transmission)",
  "INSIDE: licencePlateRetentionManager (licence plate data deletion)",
  "OUTSIDE: drivers (human actors who use the mobile app and vehicles)",
  "OUTSIDE: cityPaymentPlatform (external payment system that receives parking durations)",
  "OUTSIDE: season ticket register (external source of season ticket validity, assumed queried by barrierController)",
  "OUTSIDE: physical car park structure, barrier mechanism, and display hardware installation"
 ],
 "components": [
  {
   "name": "SpaceSensor",
   "usage_name": "spaceSensor",
   "description": "Per-space sensor that detects whether a vehicle occupies the parking space and reports state changes. Operates across the ambient temperature range -20 °C to 50 °C.",
   "ports": [
    {
     "name": "spaceStateOut",
     "port_type": "SpaceStatePort",
     "direction": "out",
     "items": [
      "SpaceStateEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minOperatingTemperature",
     "type": "Real",
     "value": "-20",
     "unit": "°C",
     "source_requirement": "R-009"
    },
    {
     "name": "maxOperatingTemperature",
     "type": "Real",
     "value": "50",
     "unit": "°C",
     "source_requirement": "R-009"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "OccupancyManager",
   "usage_name": "occupancyManager",
   "description": "Aggregates space state events into free-space counts per level and distributes them to the level displays, the mobile app, and the barrier controller. Guarantees that occupancy figures reflect state changes within 5 seconds.",
   "ports": [
    {
     "name": "spaceStateIn",
     "port_type": "SpaceStatePort",
     "direction": "in",
     "items": [
      "SpaceStateEvent"
     ]
    },
    {
     "name": "freeCountOut",
     "port_type": "FreeSpaceCountPort",
     "direction": "out",
     "items": [
      "FreeSpaceCount"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxDisplayUpdateLatency",
     "type": "DurationValue",
     "value": "5",
     "unit": "s",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "LevelDisplay",
   "usage_name": "levelDisplay",
   "description": "Display at the entrance of each level showing the number of free spaces on that level.",
   "ports": [
    {
     "name": "freeCountIn",
     "port_type": "FreeSpaceCountPort",
     "direction": "in",
     "items": [
      "FreeSpaceCount"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "MobileApp",
   "usage_name": "mobileApp",
   "description": "Mobile application that lets drivers check the current number of free spaces before arriving.",
   "ports": [
    {
     "name": "freeCountIn",
     "port_type": "FreeSpaceCountPort",
     "direction": "in",
     "items": [
      "FreeSpaceCount"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PlateReader",
   "usage_name": "plateReader",
   "description": "Camera-based licence plate reader at each entry and exit gate that captures the plate of each passing vehicle.",
   "ports": [
    {
     "name": "plateOut",
     "port_type": "PlateReadPort",
     "direction": "out",
     "items": [
      "PlateRead"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minDaylightRecognitionRate",
     "type": "Real",
     "value": "98",
     "unit": "percent",
     "source_requirement": "R-008"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "BarrierController",
   "usage_name": "barrierController",
   "description": "Controls the entry barrier. Keeps it closed when the car park is full unless the vehicle holds a valid season ticket. Emits entry and exit events for session tracking.",
   "ports": [
    {
     "name": "plateIn",
     "port_type": "PlateReadPort",
     "direction": "in",
     "items": [
      "PlateRead"
     ]
    },
    {
     "name": "freeCountIn",
     "port_type": "FreeSpaceCountPort",
     "direction": "in",
     "items": [
      "FreeSpaceCount"
     ]
    },
    {
     "name": "vehicleEventOut",
     "port_type": "VehicleEventPort",
     "direction": "out",
     "items": [
      "VehicleEvent"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "ParkingSessionManager",
   "usage_name": "parkingSessionManager",
   "description": "Pairs entry and exit events by licence plate, computes each vehicle's parking duration, transmits the duration to the city payment platform on departure, and maintains session records including payment status.",
   "ports": [
    {
     "name": "plateIn",
     "port_type": "PlateReadPort",
     "direction": "in",
     "items": [
      "PlateRead"
     ]
    },
    {
     "name": "vehicleEventIn",
     "port_type": "VehicleEventPort",
     "direction": "in",
     "items": [
      "VehicleEvent"
     ]
    },
    {
     "name": "paymentOut",
     "port_type": "DurationReportPort",
     "direction": "out",
     "items": [
      "ParkingDurationReport"
     ]
    },
    {
     "name": "sessionRecordInout",
     "port_type": "SessionRecordPort",
     "direction": "inout",
     "items": [
      "ParkingSession"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LicencePlateRetentionManager",
   "usage_name": "licencePlateRetentionManager",
   "description": "Deletes licence plate data 24 hours after a vehicle has left, unless payment is outstanding for that session.",
   "ports": [
    {
     "name": "sessionRecordInout",
     "port_type": "SessionRecordPort",
     "direction": "inout",
     "items": [
      "ParkingSession"
     ]
    }
   ],
   "attributes": [
    {
     "name": "plateDataRetentionAfterDeparture",
     "type": "DurationValue",
     "value": "24",
     "unit": "hours",
     "source_requirement": "R-010"
    }
   ],
   "external": false
  },
  {
   "name": "CityPaymentPlatform",
   "usage_name": "cityPaymentPlatform",
   "description": "External city payment platform that receives parking durations from the system and determines payment status.",
   "ports": [
    {
     "name": "paymentIn",
     "port_type": "DurationReportPort",
     "direction": "in",
     "items": [
      "ParkingDurationReport"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "SpaceStatePort",
  "FreeSpaceCountPort",
  "PlateReadPort",
  "VehicleEventPort",
  "DurationReportPort",
  "SessionRecordPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "spaceStateToOccupancy",
   "source": "spaceSensor.spaceStateOut",
   "target": "occupancyManager.spaceStateIn",
   "description": "Space state change events from all space sensors to the occupancy manager."
  },
  {
   "name": "freeCountToLevelDisplay",
   "source": "occupancyManager.freeCountOut",
   "target": "levelDisplay.freeCountIn",
   "description": "Per-level free-space counts to the level entrance displays."
  },
  {
   "name": "freeCountToMobileApp",
   "source": "occupancyManager.freeCountOut",
   "target": "mobileApp.freeCountIn",
   "description": "Per-level free-space counts to the mobile app."
  },
  {
   "name": "freeCountToBarrier",
   "source": "occupancyManager.freeCountOut",
   "target": "barrierController.freeCountIn",
   "description": "Free-space count used to determine whether the car park is full."
  },
  {
   "name": "plateToBarrier",
   "source": "plateReader.plateOut",
   "target": "barrierController.plateIn",
   "description": "Licence plate reads at the gate, used for season-ticket check and barrier decision."
  },
  {
   "name": "plateToSessionManager",
   "source": "plateReader.plateOut",
   "target": "parkingSessionManager.plateIn",
   "description": "Licence plate reads at the gate, used to identify the vehicle's parking session."
  },
  {
   "name": "vehicleEventToSessionManager",
   "source": "barrierController.vehicleEventOut",
   "target": "parkingSessionManager.vehicleEventIn",
   "description": "Entry and exit events for pairing into parking sessions."
  },
  {
   "name": "durationToPayment",
   "source": "parkingSessionManager.paymentOut",
   "target": "cityPaymentPlatform.paymentIn",
   "description": "Parking duration of each vehicle transmitted on departure."
  },
  {
   "name": "sessionRecordToRetention",
   "source": "parkingSessionManager.sessionRecordInout",
   "target": "licencePlateRetentionManager.sessionRecordInout",
   "description": "Session records, including departure time and outstanding-payment status, shared with the retention manager for deletion decisions."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "spaceSensor"
   ],
   "rationale": "The per-space sensor is the most specific component that detects occupancy of a single space."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "levelDisplay"
   ],
   "rationale": "The level entrance display is the component that presents the free-space count per level."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "plateReader"
   ],
   "rationale": "The gate plate reader is the component that reads licence plates of entering and leaving vehicles."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "barrierController"
   ],
   "rationale": "The barrier controller holds the closed-when-full rule and the season-ticket exception."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "mobileApp"
   ],
   "rationale": "The mobile app is the component that exposes current free-space counts to drivers before arrival."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "parkingSessionManager"
   ],
   "rationale": "The session manager computes parking duration on departure and transmits it to the payment platform."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "occupancyManager"
   ],
   "rationale": "The occupancy manager is the single point that aggregates state changes and propagates counts, so it controls the update latency."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "plateReader"
   ],
   "rationale": "Plate recognition accuracy is a property of the plate reader."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "spaceSensor"
   ],
   "rationale": "The temperature operating range applies to the space sensors."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "licencePlateRetentionManager"
   ],
   "rationale": "The retention manager owns the deletion timing and the outstanding-payment exception for plate data."
  }
 ],
 "verifications": [
  {
   "name": "verifySpaceOccupancyDetection",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Park and remove test vehicles at each space in a sensor test bed and confirm the sensor reports the correct occupancy state."
  },
  {
   "name": "verifyLevelFreeCountDisplay",
   "requirement_ids": [
    "R-002"
   ],
   "method": "demonstration",
   "description": "Observe each level entrance display during occupancy changes and confirm it shows the correct free-space count for that level."
  },
  {
   "name": "verifyPlateCapture",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Drive test vehicles through entry and exit gates and confirm a licence plate read is produced for each passage."
  },
  {
   "name": "verifyBarrierFullPolicy",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Simulate full and non-full car park states with and without valid season tickets and confirm the barrier opens only when permitted."
  },
  {
   "name": "verifyMobileAppFreeCount",
   "requirement_ids": [
    "R-005"
   ],
   "method": "demonstration",
   "description": "Open the mobile app remotely before arrival and confirm the displayed free-space count matches the current system state."
  },
  {
   "name": "verifyDurationTransmission",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Complete test sessions and confirm the correct parking duration is transmitted to the payment platform on each departure."
  },
  {
   "name": "verifyOccupancyUpdateLatency",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Trigger space state changes and measure the time until the level display and mobile app reflect the change; confirm it is no more than 5 seconds."
  },
  {
   "name": "verifyDaylightRecognitionRate",
   "requirement_ids": [
    "R-008"
   ],
   "method": "test",
   "description": "Run a field trial of at least a statistically significant number of daylight passages and confirm at least 98 percent are recognised correctly."
  },
  {
   "name": "verifySensorEnvironmentalRange",
   "requirement_ids": [
    "R-009"
   ],
   "method": "test",
   "description": "Operate space sensors in an environmental chamber at -20 °C and 50 °C and confirm correct occupancy detection at both limits."
  },
  {
   "name": "verifyPlateDataRetention",
   "requirement_ids": [
    "R-010"
   ],
   "method": "analysis",
   "description": "Review the retention logic and run tests with departure and outstanding-payment scenarios to confirm plate data is deleted 24 hours after departure unless payment is outstanding."
  }
 ],
 "assumptions": [
  "The car park has one entry and one exit gate per access point, each equipped with a plate reader and a barrier controller.",
  "Season ticket validity is determined by querying an external season ticket register; the register is outside the system boundary.",
  "The mobile app is part of the system boundary; its user account handling and authentication are not specified and are not modelled.",
  "The occupancy manager is a central backend that serves the level displays, the mobile app, and the barrier controller.",
  "The 5-second latency bound covers the full path from space state change to display or app update.",
  "The car park is considered full when the per-level free-space count across all levels is zero.",
  "Each space sensor is associated with a level so that per-level counts can be derived.",
  "Parking duration is measured from the entry plate read to the exit plate read for the same licence plate.",
  "Payment outstanding status is provided by the city payment platform and is carried on the session record.",
  "Plate data is stored only within the parking session records; no separate image or log store is modelled.",
  "Daylight is assumed to mean the period of natural daylight at the gate; the exact illuminance threshold is not defined.",
  "The 98 percent recognition rate applies to passages in daylight only; no requirement is stated for night-time accuracy.",
  "The -20 °C to 50 °C operating range applies to space sensors only and not to the plate reader or barrier controller.",
  "Communication links between sensors, gates, and the central backend are assumed to be available; no availability or security requirements are stated.",
  "Drivers are external actors and are not modelled as components."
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

