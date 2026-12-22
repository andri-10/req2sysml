# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- LIB-01: The kiosk shall identify the borrower by reading the university ID card.
- LIB-02: The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.
- LIB-03: The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.
- LIB-04: The kiosk shall print or email a receipt listing all borrowed items and their due dates.
- LIB-05: The return machine shall accept returned items at any time and reactivate their security tags.
- LIB-06: The security gate shall raise an alarm when an item with an active security tag passes through it.
- LIB-07: The system shall send a reminder email three days before the due date of each loan.
- LIB-08: A complete loan transaction of up to five items shall take less than 30 seconds.
- LIB-09: Borrowers shall authenticate via the university SSO service before viewing their loan history.
- LIB-10: The kiosk user interface shall conform to WCAG 2.1 level AA.
- LIB-11: The self-service system shall be available during all library opening hours.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

