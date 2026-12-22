# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| LIB-01 | The kiosk shall identify the borrower by reading the university ID card. | functional | SelfServiceSystem::kiosk | loanFunctionalTest | linked | linked | - |
| LIB-02 | The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag. | functional | SelfServiceSystem::kiosk; SelfServiceSystem::loanService | loanFunctionalTest | linked | linked | - |
| LIB-03 | The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR. | functional | SelfServiceSystem::loanService | loanFunctionalTest | linked | linked | - |
| LIB-04 | The kiosk shall print or email a receipt listing all borrowed items and their due dates. | functional | SelfServiceSystem::kiosk | loanFunctionalTest | linked | linked | - |
| LIB-05 | The return machine shall accept returned items at any time and reactivate their security tags. | functional | SelfServiceSystem::returnMachine | returnAndAlarmTest | linked | linked | - |
| LIB-06 | The security gate shall raise an alarm when an item with an active security tag passes through it. | functional | SelfServiceSystem::securityGate | returnAndAlarmTest | linked | linked | - |
| LIB-07 | The system shall send a reminder email three days before the due date of each loan. | functional | SelfServiceSystem::reminderService | returnAndAlarmTest | linked | linked | - |
| LIB-08 | A complete loan transaction of up to five items shall take less than 30 seconds. | functional | SelfServiceSystem::kiosk | nonFunctionalTest | linked | linked | - |
| LIB-09 | Borrowers shall authenticate via the university SSO service before viewing their loan history. | functional | SelfServiceSystem::loanService; SelfServiceSystem::ssoService | nonFunctionalTest | linked | linked | - |
| LIB-10 | The kiosk user interface shall conform to WCAG 2.1 level AA. | functional | SelfServiceSystem::kiosk | nonFunctionalTest | linked | linked | - |
| LIB-11 | The self-service system shall be available during all library opening hours. | functional | librarySelfService | nonFunctionalTest | linked | linked | - |
