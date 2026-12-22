```json
{
  "system_name": "BikeSharingSystem",
  "description": "The BikeSharingSystem is a station-based e-bike rental system. Users unlock bikes through a customer app or a contactless card at a station terminal. A rental service validates unlock requests, commands the docking station to release the bike, and ends the rental when the bike is locked into any docking point. Docking stations charge the batteries of docked e-bikes and report dock occupancy to an availability service, which publishes real-time bike and free-dock counts to the app. At rental end, the rental service instructs a payment adapter to charge the user through an external payment service provider (PSP). The payment adapter relays only tokenised payment data, so the operator's systems never store card data. The bikes and stations are designed to IP65 ingress protection.",
  "boundary": [
    "Inside: customerApp, stationTerminal, dockingStation, ebike, rentalService, availabilityService, paymentAdapter",
    "Outside: user (external actor who interacts with the app and terminal)",
    "Outside: paymentServiceProvider (external PSP that processes charges and holds card data)",
    "Outside: physical environment (weather) and the electrical grid supplying the docking stations"
  ],
  "components": [
    {
      "name": "BikeSharingSystem",
      "usage_name": "bikeSharingSystem",
      "description": "Root system of interest containing all internal parts.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CustomerApp",
      "usage_name": "customerApp",
      "description": "Mobile application used by the user to request bike unlocks and to display real-time bike and dock availability per station.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "unlockRequestOut",
          "port_type": "UnlockRequestPort",
          "direction": "out",
          "items": ["UnlockRequest"]
        },
        {
          "name": "availabilityIn",
          "port_type": "AvailabilityPort",
          "direction": "in",
          "items": ["AvailabilityReport"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "StationTerminal",
      "usage_name": "stationTerminal",
      "description": "Terminal at each station with a contactless card reader used to submit unlock requests.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "cardReadOut",
          "port_type": "UnlockRequestPort",
          "direction": "out",
          "items": ["UnlockRequest"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DockingStation",
      "usage_name": "dockingStation",
      "description": "Station hardware with docking points that releases and locks bikes, detects docking events, charges docked e-bikes, and is weatherproof to IP65.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "unlockCmdIn",
          "port_type": "UnlockRequestPort",
          "direction": "in",
          "items": ["UnlockRequest"]
        },
        {
          "name": "dockEventOut",
          "port_type": "DockEventPort",
          "direction": "out",
          "items": ["DockEvent"]
        },
        {
          "name": "bikeLink",
          "port_type": "BikeLinkPort",
          "direction": "inout",
          "items": ["BikeLockCommand"]
        },
        {
          "name": "chargeOut",
          "port_type": "ChargingPort",
          "direction": "out",
          "items": ["ChargeSupply"]
        }
      ],
      "attributes": [
        {
          "name": "releaseTimeLimit",
          "type": "DurationValue",
          "value": 3,
          "unit": "s",
          "source_requirement": "BS-06"
        },
        {
          "name": "ingressProtection",
          "type": "String",
          "value": "IP65",
          "unit": null,
          "source_requirement": "BS-09"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Ebike",
      "usage_name": "ebike",
      "description": "Electric bike with a battery, assisted drive, and a dock-compatible lock, weatherproof to IP65.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "bikeLink",
          "port_type": "BikeLinkPort",
          "direction": "inout",
          "items": ["BikeLockCommand"]
        },
        {
          "name": "chargeIn",
          "port_type": "ChargingPort",
          "direction": "in",
          "items": ["ChargeSupply"]
        }
      ],
      "attributes": [
        {
          "name": "assistedRangeMin",
          "type": "Real",
          "value": 50,
          "unit": "km",
          "source_requirement": "BS-07"
        },
        {
          "name": "ingressProtection",
          "type": "String",
          "value": "IP65",
          "unit": null,
          "source_requirement": "BS-09"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "RentalService",
      "usage_name": "rentalService",
      "description": "Back-end service that validates unlock requests, issues unlock commands, tracks rental state, ends rentals on docking events, and triggers the end-of-rental charge.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "unlockRequestIn",
          "port_type": "UnlockRequestPort",
          "direction": "in",
          "items": ["UnlockRequest"]
        },
        {
          "name": "unlockCmdOut",
          "port_type": "UnlockRequestPort",
          "direction": "out",
          "items": ["UnlockRequest"]
        },
        {
          "name": "dockEventIn",
          "port_type": "DockEventPort",
          "direction": "in",
          "items": ["DockEvent"]
        },
        {
          "name": "paymentOut",
          "port_type": "PaymentPort",
          "direction": "out",
          "items": ["PaymentRequest"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AvailabilityService",
      "usage_name": "availabilityService",
      "description": "Service that aggregates dock events into per-station counts of available bikes and free docks and pushes them in real time to the app.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "dockEventIn",
          "port_type": "DockEventPort",
          "direction": "in",
          "items": ["DockEvent"]
        },
        {
          "name": "availabilityOut",
          "port_type": "AvailabilityPort",
          "direction": "out",
          "items": ["AvailabilityReport"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PaymentAdapter",
      "usage_name": "paymentAdapter",
      "description": "Adapter that forwards end-of-rental charge requests to the external PSP using tokenised payment references only and never stores card data.",
      "parent": "bikeSharingSystem",
      "ports": [
        {
          "name": "paymentRequestIn",
          "port_type": "PaymentPort",
          "direction": "in",
          "items": ["PaymentRequest"]
        },
        {
          "name": "pspLink",
          "port_type": "PspLinkPort",
          "direction": "inout",
          "items": ["PaymentRequest", "PaymentResult"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PaymentServiceProvider",
      "usage_name": "paymentServiceProvider",
      "description": "External PSP that processes card payments and holds the card data.",
      "parent": null,
      "ports": [
        {
          "name": "pspLink",
          "port_type": "PspLinkPort",
          "direction": "inout",
          "items": ["PaymentRequest", "PaymentResult"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "User",
      "usage_name": "user",
      "description": "Person renting bikes using the app or a contactless card.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "UnlockRequestPort",
    "DockEventPort",
    "BikeLinkPort",
    "ChargingPort",
    "AvailabilityPort",
    "PaymentPort",
    "PspLinkPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "appUnlockRequest",
      "source": "customerApp.unlockRequestOut",
      "target": "rentalService.unlockRequestIn",
      "interface": null,
      "description": "App-originated unlock request for validation."
    },
    {
      "name": "cardUnlockRequest",
      "source": "stationTerminal.cardReadOut",
      "target": "rentalService.unlockRequestIn",
      "interface": null,
      "description": "Card-originated unlock request from the station terminal for validation."
    },
    {
      "name": "unlockCommand",
      "source": "rentalService.unlockCmdOut",
      "target": "dockingStation.unlockCmdIn",
      "interface": null,
      "description": "Validated unlock command sent to the docking point holding the bike."
    },
    {
      "name": "dockEventToRental",
      "source": "dockingStation.dockEventOut",
      "target": "rentalService.dockEventIn",
      "interface": null,
      "description": "Docking and undocking events used to end rentals when a bike is locked into any docking point."
    },
    {
      "name": "dockEventToAvailability",
      "source": "dockingStation.dockEventOut",
      "target": "availabilityService.dockEventIn",
      "interface": null,
      "description": "Dock occupancy events used to compute station availability."
    },
    {
      "name": "availabilityFeed",
      "source": "availabilityService.availabilityOut",
      "target": "customerApp.availabilityIn",
      "interface": null,
      "description": "Real-time per-station bike and free-dock counts pushed to the app."
    },
    {
      "name": "endOfRentalPayment",
      "source": "rentalService.paymentOut",
      "target": "paymentAdapter.paymentRequestIn",
      "interface": null,
      "description": "Charge request issued at the end of each rental."
    },
    {
      "name": "pspChannel",
      "source": "paymentAdapter.pspLink",
      "target": "paymentServiceProvider.pspLink",
      "interface": null,
      "description": "Tokenised charge request and result exchange with the external PSP."
    },
    {
      "name": "bikeDockLink",
      "source": "dockingStation.bikeLink",
      "target": "ebike.bikeLink",
      "interface": null,
      "description": "Mechanical lock and release command link between the dock and the bike."
    },
    {
      "name": "dockChargeLink",
      "source": "dockingStation.chargeOut",
      "target": "ebike.chargeIn",
      "interface": null,
      "description": "Charging supply from the docking point to the docked e-bike battery."
    }
  ],
  "allocations": [
    {
      "requirement_id": "BS-01",
      "components": ["customerApp", "stationTerminal", "rentalService"],
      "rationale": "Unlock requests originate in the app or the station terminal; the rental service validates them before release. The unlock origin is shared, so several components realise the requirement."
    },
    {
      "requirement_id": "BS-02",
      "components": ["dockingStation", "rentalService"],
      "rationale": "The docking station detects the lock event; the rental service ends the rental on that event. Both are needed, so the requirement is shared."
    },
    {
      "requirement_id": "BS-03",
      "components": ["dockingStation"],
      "rationale": "Charging of docked e-bike batteries is performed by the docking point hardware."
    },
    {
      "requirement_id": "BS-04",
      "components": ["availabilityService"],
      "rationale": "Aggregation of dock occupancy into real-time station counts is the single responsibility of the availability service, which feeds the app."
    },
    {
      "requirement_id": "BS-05",
      "components": ["paymentAdapter"],
      "rationale": "The payment adapter is the only component that interfaces with the external PSP for end-of-rental charging."
    },
    {
      "requirement_id": "BS-06",
      "components": ["dockingStation"],
      "rationale": "The bike is physically released by the docking point after a valid unlock command, so the release time limit is realised there."
    },
    {
      "requirement_id": "BS-07",
      "components": ["ebike"],
      "rationale": "Assisted range is a property of the e-bike battery and drive system."
    },
    {
      "requirement_id": "BS-08",
      "components": ["paymentAdapter"],
      "rationale": "The adapter relays only tokenised references to the PSP, so card data never enters the operator's systems."
    },
    {
      "requirement_id": "BS-09",
      "components": ["dockingStation", "ebike"],
      "rationale": "Both stations and bikes must meet the IP65 rating, so the requirement is shared between the two physical components."
    }
  ],
  "verifications": [
    {
      "name": "verifyUnlockViaAppAndCard",
      "requirement_ids": ["BS-01"],
      "method": "test",
      "description": "Execute end-to-end unlock scenarios using the app and a contactless card at a station terminal, and confirm that valid requests release a bike and invalid requests do not."
    },
    {
      "name": "verifyRentalEndOnDocking",
      "requirement_ids": ["BS-02"],
      "method": "test",
      "description": "Lock a bike into each docking point type and confirm the rental ends and the end time is recorded."
    },
    {
      "name": "verifyDockedBatteryCharging",
      "requirement_ids": ["BS-03"],
      "method": "test",
      "description": "Dock discharged e-bikes and measure battery state of charge over time to confirm charging occurs."
    },
    {
      "name": "verifyRealTimeAvailability",
      "requirement_ids": ["BS-04"],
      "method": "test",
      "description": "Change dock occupancy and confirm the app shows updated bike and free-dock counts within the real-time latency budget."
    },
    {
      "name": "verifyEndOfRentalCharge",
      "requirement_ids": ["BS-05"],
      "method": "demonstration",
      "description": "Complete rentals against the PSP sandbox and confirm one charge per rental is requested at rental end."
    },
    {
      "name": "verifyBikeReleaseTime",
      "requirement_ids": ["BS-06"],
      "method": "test",
      "description": "Measure elapsed time from a valid unlock request to physical release over repeated trials and confirm it is at most 3 s."
    },
    {
      "name": "verifyAssistedRange",
      "requirement_ids": ["BS-07"],
      "method": "test",
      "description": "Run a fully charged e-bike under the standard assisted-range test cycle and confirm at least 50 km is achieved."
    },
    {
      "name": "verifyNoCardDataStorage",
      "requirement_ids": ["BS-08"],
      "method": "inspection",
      "description": "Inspect the data model, persistence layer, logs, and PSP messages to confirm no card data is stored or transmitted through operator systems."
    },
    {
      "name": "verifyIp65Rating",
      "requirement_ids": ["BS-09"],
      "method": "test",
      "description": "Test sample stations and bikes against IEC 60529 IP65 dust and water jet procedures."
    }
  ],
  "assumptions": [
    "The docking points detect a bike lock event reliably and report it to the rental service as the end-of-rental trigger.",
    "Unlock requests from the app and the card terminal are validated by the same rental service instance.",
    "The contactless card is tokenised by the PSP or card scheme, so the terminal forwards only a payment token or card identifier, not the card data.",
    "Payment is charged once per rental at rental end and the PSP returns a result that the payment adapter reports back.",
    "Real-time availability means updates are pushed to the app within a few seconds of a dock event; the exact latency target is not specified.",
    "The docking station's power supply is grid-connected and sufficient to charge all docked e-bikes concurrently.",
    "Each e-bike is identified uniquely and its lock can be commanded only by the docking point that holds it.",
    "The user is identified by an account in the app; card-only users are identified by their card token.",
    "The e-bike battery capacity is sized to meet the 50 km assisted-range requirement; the capacity value is not stated in the source.",
    "Weatherproofing applies to the operating enclosure; connectors and cabling are covered by the same IP65 rating."
  ]
}
```