```json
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
      "parent": null,
      "ports": [
        {"name": "borrowerCardPort", "port_type": "CardReadPort", "direction": "in", "items": ["BorrowerIdentity"]},
        {"name": "itemPadPort", "port_type": "RfidPadPort", "direction": "inout", "items": ["RfidItemRead", "SecurityTagState"]},
        {"name": "loanRequestPort", "port_type": "LoanServicePort", "direction": "out", "items": ["LoanRecord", "BorrowerIdentity"]},
        {"name": "receiptPort", "port_type": "ReceiptPort", "direction": "out", "items": ["Receipt"]}
      ],
      "attributes": [
        {"name": "maxItemsPerTransaction", "type": "Integer", "value": 5, "unit": "items", "source_requirement": "LIB-08"},
        {"name": "transactionTimeLimit", "type": "DurationValue", "value": 30, "unit": "seconds", "source_requirement": "LIB-08"},
        {"name": "accessibilityLevel", "type": "String", "value": "WCAG 2.1 AA", "unit": null, "source_requirement": "LIB-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ReturnMachine",
      "usage_name": "returnMachine",
      "description": "Accepts returned items at any time, closes the corresponding loan and reactivates each item's security tag.",
      "parent": null,
      "ports": [
        {"name": "returnItemPort", "port_type": "ReturnItemPort", "direction": "in", "items": ["RfidItemRead"]},
        {"name": "loanReturnPort", "port_type": "LoanServicePort", "direction": "out", "items": ["LoanRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SecurityGate",
      "usage_name": "securityGate",
      "description": "Detects items with an active security tag passing through the gate and raises an alarm.",
      "parent": null,
      "ports": [
        {"name": "tagSensorPort", "port_type": "GateSensorPort", "direction": "in", "items": ["SecurityTagState"]},
        {"name": "alarmPort", "port_type": "AlarmPort", "direction": "out", "items": ["Alarm"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LoanService",
      "usage_name": "loanService",
      "description": "Central record of loans. Evaluates whether a borrower has overdue items or unpaid fees above the threshold, provides loan history, triggers reminders for due dates, and is available during library opening hours.",
      "parent": null,
      "ports": [
        {"name": "loanServicePort", "port_type": "LoanServicePort", "direction": "inout", "items": ["LoanRecord", "BorrowerIdentity"]},
        {"name": "historyPort", "port_type": "LoanServicePort", "direction": "inout", "items": ["LoanRecord"]},
        {"name": "reminderPort", "port_type": "ReminderPort", "direction": "out", "items": ["Reminder"]}
      ],
      "attributes": [
        {"name": "unpaidFeeThreshold", "type": "Real", "value": 10, "unit": "EUR", "source_requirement": "LIB-03"},
        {"name": "availabilityScope", "type": "String", "value": "library opening hours", "unit": null, "source_requirement": "LIB-11"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "NotificationService",
      "usage_name": "notificationService",
      "description": "Composes and sends reminder emails three days before each loan's due date and delivers receipt emails.",
      "parent": null,
      "ports": [
        {"name": "reminderPort", "port_type": "ReminderPort", "direction": "in", "items": ["Reminder"]},
        {"name": "receiptPort", "port_type": "ReceiptPort", "direction": "in", "items": ["Receipt"]},
        {"name": "emailPort", "port_type": "EmailPort", "direction": "out", "items": ["EmailMessage"]}
      ],
      "attributes": [
        {"name": "reminderLeadTime", "type": "DurationValue", "value": 3, "unit": "days", "source_requirement": "LIB-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SelfServicePortal",
      "usage_name": "selfServicePortal",
      "description": "Web-based self-service access for borrowers. Requires SSO authentication before displaying loan history.",
      "parent": null,
      "ports": [
        {"name": "ssoPort", "port_type": "SsoPort", "direction": "inout", "items": ["AuthToken"]},
        {"name": "historyPort", "port_type": "LoanServicePort", "direction": "inout", "items": ["LoanRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Borrower",
      "usage_name": "borrower",
      "description": "Library user who presents a university ID card and items at the kiosk, or logs in to the portal.",
      "parent": null,
      "ports": [
        {"name": "cardPresentation", "port_type": "CardReadPort", "direction": "out", "items": ["BorrowerIdentity"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "UniversitySsoService",
      "usage_name": "universitySsoService",
      "description": "External university single sign-on service that authenticates borrowers.",
      "parent": null,
      "ports": [
        {"name": "ssoPort", "port_type": "SsoPort", "direction": "inout", "items": ["AuthToken"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "EmailServer",
      "usage_name": "emailServer",
      "description": "External mail delivery service used for reminder and receipt emails.",
      "parent": null,
      "ports": [
        {"name": "emailPort", "port_type": "EmailPort", "direction": "in", "items": ["EmailMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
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
      "interface": null,
      "description": "Borrower's university ID card is read by the kiosk to identify the borrower (LIB-01)."
    },
    {
      "name": "kioskLoanRequest",
      "source": "loanKiosk.loanRequestPort",
      "target": "loanService.loanServicePort",
      "interface": null,
      "description": "Kiosk submits loan registrations and eligibility checks to the loan service (LIB-02, LIB-03)."
    },
    {
      "name": "returnLoanClose",
      "source": "returnMachine.loanReturnPort",
      "target": "loanService.loanServicePort",
      "interface": null,
      "description": "Return machine reports returned items so the loan service closes the corresponding loans (LIB-05)."
    },
    {
      "name": "kioskReceipt",
      "source": "loanKiosk.receiptPort",
      "target": "notificationService.receiptPort",
      "interface": null,
      "description": "Kiosk passes the receipt of borrowed items and due dates for printing or emailing (LIB-04)."
    },
    {
      "name": "reminderDispatch",
      "source": "loanService.reminderPort",
      "target": "notificationService.reminderPort",
      "interface": null,
      "description": "Loan service triggers reminders for loans approaching their due date (LIB-07)."
    },
    {
      "name": "notificationEmail",
      "source": "notificationService.emailPort",
      "target": "emailServer.emailPort",
      "interface": null,
      "description": "Reminder and receipt emails are delivered via the external mail server (LIB-04, LIB-07)."
    },
    {
      "name": "portalSso",
      "source": "selfServicePortal.ssoPort",
      "target": "universitySsoService.ssoPort",
      "interface": null,
      "description": "Portal authenticates borrowers via university SSO before showing loan history (LIB-09)."
    },
    {
      "name": "portalHistory",
      "source": "selfServicePortal.historyPort",
      "target": "loanService.historyPort",
      "interface": null,
      "description": "Authenticated portal retrieves the borrower's loan history from the loan service (LIB-09)."
    }
  ],
  "allocations": [
    {
      "requirement_id": "LIB-01",
      "components": ["loanKiosk"],
      "rationale": "The kiosk owns the card reader that identifies the borrower."
    },
    {
      "requirement_id": "LIB-02",
      "components": ["loanKiosk"],
      "rationale": "The kiosk reads the RFID pad, registers each loan and deactivates the security tag."
    },
    {
      "requirement_id": "LIB-03",
      "components": ["loanService"],
      "rationale": "The loan service holds overdue and fee status and makes the eligibility decision; the kiosk only presents the refusal."
    },
    {
      "requirement_id": "LIB-04",
      "components": ["loanKiosk"],
      "rationale": "The kiosk produces the receipt (print or email request) listing items and due dates."
    },
    {
      "requirement_id": "LIB-05",
      "components": ["returnMachine"],
      "rationale": "The return machine accepts returns and reactivates security tags."
    },
    {
      "requirement_id": "LIB-06",
      "components": ["securityGate"],
      "rationale": "The security gate senses active tags and raises the alarm."
    },
    {
      "requirement_id": "LIB-07",
      "components": ["notificationService"],
      "rationale": "The notification service sends due-date reminder emails with the three-day lead time."
    },
    {
      "requirement_id": "LIB-08",
      "components": ["loanKiosk"],
      "rationale": "The kiosk executes the loan transaction for up to five items within the time limit."
    },
    {
      "requirement_id": "LIB-09",
      "components": ["selfServicePortal"],
      "rationale": "The portal enforces SSO authentication before rendering loan history."
    },
    {
      "requirement_id": "LIB-10",
      "components": ["loanKiosk"],
      "rationale": "The kiosk user interface is the component that must conform to WCAG 2.1 AA."
    },
    {
      "requirement_id": "LIB-11",
      "components": ["loanService"],
      "rationale": "The central loan service is the shared dependency of kiosk, return and portal; its availability governs the self-service system."
    }
  ],
  "verifications": [
    {
      "name": "cardIdentificationTest",
      "requirement_ids": ["LIB-01"],
      "method": "test",
      "description": "Present valid and invalid university ID cards to the kiosk and verify correct borrower identification or rejection."
    },
    {
      "name": "loanRegistrationTest",
      "requirement_ids": ["LIB-02"],
      "method": "test",
      "description": "Place tagged items on the RFID pad and verify a loan is registered per item and the security tag is deactivated."
    },
    {
      "name": "loanEligibilityTest",
      "requirement_ids": ["LIB-03"],
      "method": "test",
      "description": "Set up borrowers with overdue items and with unpaid fees of 10 EUR, 10.01 EUR and below 10 EUR; verify loans are refused only when overdue items exist or fees exceed 10 EUR."
    },
    {
      "name": "receiptContentDemonstration",
      "requirement_ids": ["LIB-04"],
      "method": "demonstration",
      "description": "Complete a loan and verify the printed or emailed receipt lists all borrowed items with due dates."
    },
    {
      "name": "returnTagReactivationTest",
      "requirement_ids": ["LIB-05"],
      "method": "test",
      "description": "Return items at various times of day and verify acceptance and reactivation of each security tag."
    },
    {
      "name": "gateAlarmTest",
      "requirement_ids": ["LIB-06"],
      "method": "test",
      "description": "Pass items with active and inactive tags through the gate and verify an alarm only for active tags."
    },
    {
      "name": "reminderEmailTest",
      "requirement_ids": ["LIB-07"],
      "method": "test",
      "description": "Create loans with known due dates and verify a reminder email is sent exactly three days before each due date."
    },
    {
      "name": "loanTransactionTimingTest",
      "requirement_ids": ["LIB-08"],
      "method": "test",
      "description": "Time loan transactions of one to five items and verify each completes in less than 30 seconds."
    },
    {
      "name": "portalSsoInspection",
      "requirement_ids": ["LIB-09"],
      "method": "inspection",
      "description": "Inspect the portal authentication flow and attempt to access loan history without SSO login; verify access is denied until SSO authentication succeeds."
    },
    {
      "name": "wcagConformanceAnalysis",
      "requirement_ids": ["LIB-10"],
      "method": "analysis",
      "description": "Audit the kiosk user interface against WCAG 2.1 level AA success criteria and record the conformance result."
    },
    {
      "name": "availabilityAnalysis",
      "requirement_ids": ["LIB-11"],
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
```