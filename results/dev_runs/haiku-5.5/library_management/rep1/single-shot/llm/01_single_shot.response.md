```sysml
package LibrarySelfServiceModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def IdCard;
    item def LoanRecord;
    item def SsoAssertion;

    // ---------------- Ports ----------------
    port def CardReaderPort {
        out item card : IdCard;
    }
    port def LoanPort {
        out item loan : LoanRecord;
    }
    port def SsoPort {
        out item assertion : SsoAssertion;
    }

    // ---------------- Structure ----------------
    part def LibraryKiosk {
        port cardReader : CardReaderPort;
        port loanOut : LoanPort;
        attribute transactionTime : DurationValue;
    }

    part def ReturnMachine {
        port returnOut : LoanPort;
    }

    part def SecurityGate {
    }

    part def LoanService {
        port kioskIn : ~LoanPort;
        port returnIn : ~LoanPort;
        port reminderOut : LoanPort;
        port ssoIn : ~SsoPort;
    }

    part def ReminderService {
        port reminderIn : ~LoanPort;
    }

    part def SsoService {
        port ssoOut : SsoPort;
    }

    part def SelfServiceSystem {
        part kiosk : LibraryKiosk;
        part returnMachine : ReturnMachine;
        part securityGate : SecurityGate;
        part loanService : LoanService;
        part reminderService : ReminderService;
        part ssoService : SsoService;

        connect kiosk.loanOut to loanService.kioskIn;
        connect returnMachine.returnOut to loanService.returnIn;
        connect loanService.reminderOut to reminderService.reminderIn;
        connect loanService.ssoIn to ssoService.ssoOut;
    }

    part librarySelfService : SelfServiceSystem;

    // ---------------- Requirements ----------------
    requirement <'LIB-01'> identifyBorrower {
        doc /* The kiosk shall identify the borrower by reading the university ID card. */
    }

    requirement <'LIB-02'> registerLoan {
        doc /* The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag. */
    }

    requirement <'LIB-03'> refuseLoanForOverdueOrFees {
        doc /* The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR. */
    }

    requirement <'LIB-04'> receiptForLoan {
        doc /* The kiosk shall print or email a receipt listing all borrowed items and their due dates. */
    }

    requirement <'LIB-05'> acceptReturn {
        doc /* The return machine shall accept returned items at any time and reactivate their security tags. */
    }

    requirement <'LIB-06'> securityGateAlarm {
        doc /* The security gate shall raise an alarm when an item with an active security tag passes through it. */
    }

    requirement <'LIB-07'> dueDateReminder {
        doc /* The system shall send a reminder email three days before the due date of each loan. */
    }

    requirement <'LIB-08'> transactionLatency {
        doc /* A complete loan transaction of up to five items shall take less than 30 seconds. */
        subject kiosk : LibraryKiosk;
        attribute maxTransactionTime : DurationValue = 30 [s];
        require constraint { kiosk.transactionTime < maxTransactionTime }
    }

    requirement <'LIB-09'> ssoAuthentication {
        doc /* Borrowers shall authenticate via the university SSO service before viewing their loan history. */
    }

    requirement <'LIB-10'> wcagConformance {
        doc /* The kiosk user interface shall conform to WCAG 2.1 level AA. */
    }

    requirement <'LIB-11'> availability {
        doc /* The self-service system shall be available during all library opening hours. */
    }

    // ---------------- Satisfaction ----------------
    satisfy identifyBorrower by librarySelfService.kiosk;

    satisfy registerLoan by librarySelfService.kiosk;
    satisfy registerLoan by librarySelfService.loanService;

    satisfy refuseLoanForOverdueOrFees by librarySelfService.loanService;

    satisfy receiptForLoan by librarySelfService.kiosk;

    satisfy acceptReturn by librarySelfService.returnMachine;

    satisfy securityGateAlarm by librarySelfService.securityGate;

    satisfy dueDateReminder by librarySelfService.reminderService;

    satisfy transactionLatency by librarySelfService.kiosk;

    satisfy ssoAuthentication by librarySelfService.loanService;
    satisfy ssoAuthentication by librarySelfService.ssoService;

    satisfy wcagConformance by librarySelfService.kiosk;

    satisfy availability by librarySelfService;

    // ---------------- Verification ----------------
    verification loanFunctionalTest {
        subject testSubject : SelfServiceSystem;
        objective {
            verify identifyBorrower;
            verify registerLoan;
            verify refuseLoanForOverdueOrFees;
            verify receiptForLoan;
        }
    }

    verification returnAndAlarmTest {
        subject testSubject : SelfServiceSystem;
        objective {
            verify acceptReturn;
            verify securityGateAlarm;
            verify dueDateReminder;
        }
    }

    verification nonFunctionalTest {
        subject testSubject : SelfServiceSystem;
        objective {
            verify transactionLatency;
            verify ssoAuthentication;
            verify wcagConformance;
            verify availability;
        }
    }
}
```