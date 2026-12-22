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
  "id": "LIB-01",
  "original_text": "The kiosk shall identify the borrower by reading the university ID card.",
  "normalized_text": "The kiosk shall identify the borrower by reading the university ID card.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-02",
  "original_text": "The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.",
  "normalized_text": "The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-03",
  "original_text": "The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.",
  "normalized_text": "The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "unpaid fees",
    "operator": ">",
    "value": "10",
    "unit": "EUR",
    "source_quote": "unpaid fees above 10 EUR",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LIB-04",
  "original_text": "The kiosk shall print or email a receipt listing all borrowed items and their due dates.",
  "normalized_text": "The kiosk shall print or email a receipt listing all borrowed items and their due dates.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-05",
  "original_text": "The return machine shall accept returned items at any time and reactivate their security tags.",
  "normalized_text": "The return machine shall accept returned items at any time and reactivate their security tags.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-06",
  "original_text": "The security gate shall raise an alarm when an item with an active security tag passes through it.",
  "normalized_text": "The security gate shall raise an alarm when an item with an active security tag passes through it.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "LIB-07",
  "original_text": "The system shall send a reminder email three days before the due date of each loan.",
  "normalized_text": "The system shall send a reminder email three days before the due date of each loan.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "reminder lead time before due date",
    "operator": "=",
    "value": "three",
    "unit": "days",
    "source_quote": "three days before the due date",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LIB-08",
  "original_text": "A complete loan transaction of up to five items shall take less than 30 seconds.",
  "normalized_text": "The self-service system shall complete a loan transaction of up to five items in less than 30 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "loan transaction duration",
    "operator": "<",
    "value": "30",
    "unit": "seconds",
    "source_quote": "shall take less than 30 seconds",
    "verified_in_source": true
   },
   {
    "parameter": "items per loan transaction",
    "operator": "<=",
    "value": "five",
    "unit": "items",
    "source_quote": "up to five items",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "LIB-09",
  "original_text": "Borrowers shall authenticate via the university SSO service before viewing their loan history.",
  "normalized_text": "The self-service system shall require borrowers to authenticate via the university SSO service before displaying their loan history.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "LIB-10",
  "original_text": "The kiosk user interface shall conform to WCAG 2.1 level AA.",
  "normalized_text": "The kiosk user interface shall conform to WCAG 2.1 level AA.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 },
 {
  "id": "LIB-11",
  "original_text": "The self-service system shall be available during all library opening hours.",
  "normalized_text": "The self-service system shall be available during all library opening hours.",
  "type": "non-functional",
  "subtype": "availability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "LibrarySelfService",
 "description": "The LibrarySelfService system provides automated borrowing, returning, and loan-related notifications for a university library. A loan kiosk identifies borrowers from their university ID card, registers loans for items placed on its RFID pad, and deactivates security tags. A return machine accepts returned items at any time and reactivates their tags, and a security gate alarms on active tags. A central loan service holds loan records, applies the fee and overdue eligibility rule, and drives reminder notifications. A notification service sends reminder and receipt emails, and a self-service portal authenticates borrowers via university SSO before displaying loan history. The system's logical structure is kept minimal: each component exists only to realise one or more stated requirements.",
 "boundary": [
  "Inside: loanKiosk (including its card reader, RFID pad and receipt printer/email function), returnMachine, securityGate, loanService, notificationService, selfServicePortal",
  "Outside: borrower (user presenting ID card and items), universitySsoService (external authentication service), emailServer (external mail delivery service), physical security tags and library items, library staff who respond to alarms"
 ],
 "components": [
  {
   "name": "LoanKiosk",
   "usage_name": "loanKiosk",
   "description": "Self-service kiosk that reads the university ID card, registers loans for RFID-tagged items, deactivates their security tags, refuses ineligible loans, issues receipts and meets the transaction performance and accessibility targets.",
   "ports": [
    {
     "name": "borrowerCardPort",
     "port_type": "CardReadPort",
     "direction": "in",
     "items": [
      "BorrowerIdentity"
     ]
    },
    {
     "name": "itemPadPort",
     "port_type": "RfidPadPort",
     "direction": "inout",
     "items": [
      "RfidItemRead",
      "SecurityTagState"
     ]
    },
    {
     "name": "loanRequestPort",
     "port_type": "LoanServicePort",
     "direction": "out",
     "items": [
      "LoanRecord",
      "BorrowerIdentity"
     ]
    },
    {
     "name": "receiptPort",
     "port_type": "ReceiptPort",
     "direction": "out",
     "items": [
      "Receipt"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxItemsPerTransaction",
     "type": "Integer",
     "value": "5",
     "unit": "items",
     "source_requirement": "LIB-08"
    },
    {
     "name": "transactionTimeLimit",
     "type": "DurationValue",
     "value": "30",
     "unit": "seconds",
     "source_requirement": "LIB-08"
    },
    {
     "name": "accessibilityLevel",
     "type": "String",
     "value": "WCAG 2.1 AA",
     "source_requirement": "LIB-10"
    }
   ],
   "external": false
  },
  {
   "name": "ReturnMachine",
   "usage_name": "returnMachine",
   "description": "Accepts returned items at any time, closes the corresponding loan and reactivates each item's security tag.",
   "ports": [
    {
     "name": "returnItemPort",
     "port_type": "ReturnItemPort",
     "direction": "in",
     "items": [
      "RfidItemRead"
     ]
    },
    {
     "name": "loanReturnPort",
     "port_type": "LoanServicePort",
     "direction": "out",
     "items": [
      "LoanRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SecurityGate",
   "usage_name": "securityGate",
   "description": "Detects items with an active security tag passing through the gate and raises an alarm.",
   "ports": [
    {
     "name": "tagSensorPort",
     "port_type": "GateSensorPort",
     "direction": "in",
     "items": [
      "SecurityTagState"
     ]
    },
    {
     "name": "alarmPort",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "Alarm"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LoanService",
   "usage_name": "loanService",
   "description": "Central record of loans. Evaluates whether a borrower has overdue items or unpaid fees above the threshold, provides loan history, triggers reminders for due dates, and is available during library opening hours.",
   "ports": [
    {
     "name": "loanServicePort",
     "port_type": "LoanServicePort",
     "direction": "inout",
     "items": [
      "LoanRecord",
      "BorrowerIdentity"
     ]
    },
    {
     "name": "historyPort",
     "port_type": "LoanServicePort",
     "direction": "inout",
     "items": [
      "LoanRecord"
     ]
    },
    {
     "name": "reminderPort",
     "port_type": "ReminderPort",
     "direction": "out",
     "items": [
      "Reminder"
     ]
    }
   ],
   "attributes": [
    {
     "name": "unpaidFeeThreshold",
     "type": "Real",
     "value": "10",
     "unit": "EUR",
     "source_requirement": "LIB-03"
    },
    {
     "name": "availabilityScope",
     "type": "String",
     "value": "library opening hours",
     "source_requirement": "LIB-11"
    }
   ],
   "external": false
  },
  {
   "name": "NotificationService",
   "usage_name": "notificationService",
   "description": "Composes and sends reminder emails three days before each loan's due date and delivers receipt emails.",
   "ports": [
    {
     "name": "reminderPort",
     "port_type": "ReminderPort",
     "direction": "in",
     "items": [
      "Reminder"
     ]
    },
    {
     "name": "receiptPort",
     "port_type": "ReceiptPort",
     "direction": "in",
     "items": [
      "Receipt"
     ]
    },
    {
     "name": "emailPort",
     "port_type": "EmailPort",
     "direction": "out",
     "items": [
      "EmailMessage"
     ]
    }
   ],
   "attributes": [
    {
     "name": "reminderLeadTime",
     "type": "DurationValue",
     "value": "3",
     "unit": "days",
     "source_requirement": "LIB-07"
    }
   ],
   "external": false
  },
  {
   "name": "SelfServicePortal",
   "usage_name": "selfServicePortal",
   "description": "Web-based self-service access for borrowers. Requires SSO authentication before displaying loan history.",
   "ports": [
    {
     "name": "ssoPort",
     "port_type": "SsoPort",
     "direction": "inout",
     "items": [
      "AuthToken"
     ]
    },
    {
     "name": "historyPort",
     "port_type": "LoanServicePort",
     "direction": "inout",
     "items": [
      "LoanRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Borrower",
   "usage_name": "borrower",
   "description": "Library user who presents a university ID card and items at the kiosk, or logs in to the portal.",
   "ports": [
    {
     "name": "cardPresentation",
     "port_type": "CardReadPort",
     "direction": "out",
     "items": [
      "BorrowerIdentity"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "UniversitySsoService",
   "usage_name": "universitySsoService",
   "description": "External university single sign-on service that authenticates borrowers.",
   "ports": [
    {
     "name": "ssoPort",
     "port_type": "SsoPort",
     "direction": "inout",
     "items": [
      "AuthToken"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "EmailServer",
   "usage_name": "emailServer",
   "description": "External mail delivery service used for reminder and receipt emails.",
   "ports": [
    {
     "name": "emailPort",
     "port_type": "EmailPort",
     "direction": "in",
     "items": [
      "EmailMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "CardReadPort",
  "RfidPadPort",
  "ReturnItemPort",
  "LoanServicePort",
  "ReceiptPort",
  "GateSensorPort",
  "AlarmPort",
  "ReminderPort",
  "EmailPort",
  "SsoPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "borrowerCardToKiosk",
   "source": "borrower.cardPresentation",
   "target": "loanKiosk.borrowerCardPort",
   "description": "Borrower's university ID card is read by the kiosk to identify the borrower (LIB-01)."
  },
  {
   "name": "kioskLoanRequest",
   "source": "loanKiosk.loanRequestPort",
   "target": "loanService.loanServicePort",
   "description": "Kiosk submits loan registrations and eligibility checks to the loan service (LIB-02, LIB-03)."
  },
  {
   "name": "returnLoanClose",
   "source": "returnMachine.loanReturnPort",
   "target": "loanService.loanServicePort",
   "description": "Return machine reports returned items so the loan service closes the corresponding loans (LIB-05)."
  },
  {
   "name": "kioskReceipt",
   "source": "loanKiosk.receiptPort",
   "target": "notificationService.receiptPort",
   "description": "Kiosk passes the receipt of borrowed items and due dates for printing or emailing (LIB-04)."
  },
  {
   "name": "reminderDispatch",
   "source": "loanService.reminderPort",
   "target": "notificationService.reminderPort",
   "description": "Loan service triggers reminders for loans approaching their due date (LIB-07)."
  },
  {
   "name": "notificationEmail",
   "source": "notificationService.emailPort",
   "target": "emailServer.emailPort",
   "description": "Reminder and receipt emails are delivered via the external mail server (LIB-04, LIB-07)."
  },
  {
   "name": "portalSso",
   "source": "selfServicePortal.ssoPort",
   "target": "universitySsoService.ssoPort",
   "description": "Portal authenticates borrowers via university SSO before showing loan history (LIB-09)."
  },
  {
   "name": "portalHistory",
   "source": "selfServicePortal.historyPort",
   "target": "loanService.historyPort",
   "description": "Authenticated portal retrieves the borrower's loan history from the loan service (LIB-09)."
  }
 ],
 "allocations": [
  {
   "requirement_id": "LIB-01",
   "components": [
    "loanKiosk"
   ],
   "rationale": "The kiosk owns the card reader that identifies the borrower."
  },
  {
   "requirement_id": "LIB-02",
   "components": [
    "loanKiosk"
   ],
   "rationale": "The kiosk reads the RFID pad, registers each loan and deactivates the security tag."
  },
  {
   "requirement_id": "LIB-03",
   "components": [
    "loanService"
   ],
   "rationale": "The loan service holds overdue and fee status and makes the eligibility decision; the kiosk only presents the refusal."
  },
  {
   "requirement_id": "LIB-04",
   "components": [
    "loanKiosk"
   ],
   "rationale": "The kiosk produces the receipt (print or email request) listing items and due dates."
  },
  {
   "requirement_id": "LIB-05",
   "components": [
    "returnMachine"
   ],
   "rationale": "The return machine accepts returns and reactivates security tags."
  },
  {
   "requirement_id": "LIB-06",
   "components": [
    "securityGate"
   ],
   "rationale": "The security gate senses active tags and raises the alarm."
  },
  {
   "requirement_id": "LIB-07",
   "components": [
    "notificationService"
   ],
   "rationale": "The notification service sends due-date reminder emails with the three-day lead time."
  },
  {
   "requirement_id": "LIB-08",
   "components": [
    "loanKiosk"
   ],
   "rationale": "The kiosk executes the loan transaction for up to five items within the time limit."
  },
  {
   "requirement_id": "LIB-09",
   "components": [
    "selfServicePortal"
   ],
   "rationale": "The portal enforces SSO authentication before rendering loan history."
  },
  {
   "requirement_id": "LIB-10",
   "components": [
    "loanKiosk"
   ],
   "rationale": "The kiosk user interface is the component that must conform to WCAG 2.1 AA."
  },
  {
   "requirement_id": "LIB-11",
   "components": [
    "loanService"
   ],
   "rationale": "The central loan service is the shared dependency of kiosk, return and portal; its availability governs the self-service system."
  }
 ],
 "verifications": [
  {
   "name": "cardIdentificationTest",
   "requirement_ids": [
    "LIB-01"
   ],
   "method": "test",
   "description": "Present valid and invalid university ID cards to the kiosk and verify correct borrower identification or rejection."
  },
  {
   "name": "loanRegistrationTest",
   "requirement_ids": [
    "LIB-02"
   ],
   "method": "test",
   "description": "Place tagged items on the RFID pad and verify a loan is registered per item and the security tag is deactivated."
  },
  {
   "name": "loanEligibilityTest",
   "requirement_ids": [
    "LIB-03"
   ],
   "method": "test",
   "description": "Set up borrowers with overdue items and with unpaid fees of 10 EUR, 10.01 EUR and below 10 EUR; verify loans are refused only when overdue items exist or fees exceed 10 EUR."
  },
  {
   "name": "receiptContentDemonstration",
   "requirement_ids": [
    "LIB-04"
   ],
   "method": "demonstration",
   "description": "Complete a loan and verify the printed or emailed receipt lists all borrowed items with due dates."
  },
  {
   "name": "returnTagReactivationTest",
   "requirement_ids": [
    "LIB-05"
   ],
   "method": "test",
   "description": "Return items at various times of day and verify acceptance and reactivation of each security tag."
  },
  {
   "name": "gateAlarmTest",
   "requirement_ids": [
    "LIB-06"
   ],
   "method": "test",
   "description": "Pass items with active and inactive tags through the gate and verify an alarm only for active tags."
  },
  {
   "name": "reminderEmailTest",
   "requirement_ids": [
    "LIB-07"
   ],
   "method": "test",
   "description": "Create loans with known due dates and verify a reminder email is sent exactly three days before each due date."
  },
  {
   "name": "loanTransactionTimingTest",
   "requirement_ids": [
    "LIB-08"
   ],
   "method": "test",
   "description": "Time loan transactions of one to five items and verify each completes in less than 30 seconds."
  },
  {
   "name": "portalSsoInspection",
   "requirement_ids": [
    "LIB-09"
   ],
   "method": "inspection",
   "description": "Inspect the portal authentication flow and attempt to access loan history without SSO login; verify access is denied until SSO authentication succeeds."
  },
  {
   "name": "wcagConformanceAnalysis",
   "requirement_ids": [
    "LIB-10"
   ],
   "method": "analysis",
   "description": "Audit the kiosk user interface against WCAG 2.1 level AA success criteria and record the conformance result."
  },
  {
   "name": "availabilityAnalysis",
   "requirement_ids": [
    "LIB-11"
   ],
   "method": "analysis",
   "description": "Analyse the availability design of the loan service (redundancy, maintenance windows) against the library opening hours."
  }
 ],
 "assumptions": [
  "A separate SelfServicePortal component is assumed for LIB-09 because the requirement refers to displaying loan history, which is not stated to occur at the kiosk.",
  "The loan service is assumed to be a single central backend shared by the kiosk, return machine and portal; its existence is inferred from the need to hold loan records and evaluate fees and overdue items.",
  "The RFID pad, card reader and receipt printer are assumed to be sub-elements of the loan kiosk rather than separate components, since no requirement distinguishes them.",
  "Security tags are physical items; their state is assumed to be carried by the item and sensed by the gate and set by the kiosk and return machine, so no separate tag-state component is modelled.",
  "The alarm raised by the security gate is assumed to be a local signal to library staff; staff are outside the boundary and the alarm port is left unconnected.",
  "Receipt emails are assumed to be routed through the notification service, so that all outbound email is handled by one component.",
  "The university SSO service and the email server are assumed to be external systems provided by the university and not part of the system to be built.",
  "Fee and overdue data are assumed to be maintained by the loan service and updated from outside the system; the source of fee data is not specified.",
  "The unpaid-fee threshold is interpreted as refusing loans where unpaid fees strictly exceed 10 EUR, as stated in LIB-03.",
  "Reminder timing is assumed to be evaluated by the loan service against the current date and the due date, with the three-day lead time as configured in the notification service.",
  "Availability (LIB-11) is assumed to require the loan service to be operational for all library opening hours; the required availability percentage and maintenance policy are not specified.",
  "The kiosk is assumed to support both print and email receipt options, with the borrower's choice captured at the kiosk.",
  "Loan transaction time (LIB-08) is assumed to be measured from card identification to completion of the loan registration and tag deactivation for all items."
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

