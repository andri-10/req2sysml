```sysml
package LibrarySelfServiceModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def BorrowerIdentity;
    item def RfidItemRead;
    item def SecurityTagState;
    item def LoanRecord;
    item def Receipt;
    item def Alarm;
    item def Reminder;
    item def EmailMessage;
    item def AuthToken;

    // ---------------- Port definitions ----------------
    port def CardReadPort {
        out item identity : BorrowerIdentity;
    }
    port def RfidPadPort {
        inout item read : RfidItemRead;
        inout item tagState : SecurityTagState;
    }
    port def ReturnItemPort {
        in item read : RfidItemRead;
    }
    port def LoanServicePort {
        inout item record : LoanRecord;
        inout item identity : BorrowerIdentity;
    }
    port def ReceiptPort {
        out item receipt : Receipt;
    }
    port def GateSensorPort {
        in item tagState : SecurityTagState;
    }
    port def AlarmPort {
        out item alarm : Alarm;
    }
    port def ReminderPort {
        out item reminder : Reminder;
    }
    port def EmailPort {
        out item email : EmailMessage;
    }
    port def SsoPort {
        inout item token : AuthToken;
    }

    // ---------------- Structure ----------------
    part def Borrower {
        port cardPresentation : CardReadPort;
    }

    part def LoanKiosk {
        port borrowerCardPort : ~CardReadPort;
        port itemPadPort : RfidPadPort;
        port loanRequestPort : LoanServicePort;
        port receiptPort : ReceiptPort;

        attribute maxItemsPerTransaction : Integer = 5;
        attribute transactionTimeLimit : DurationValue = 30 [s];
        attribute accessibilityLevel : String = "WCAG 2.1 AA";
    }

    part def ReturnMachine {
        port returnItemPort : ReturnItemPort;
        port loanReturnPort : LoanServicePort;
    }

    part def SecurityGate {
        port tagSensorPort : GateSensorPort;
        port alarmPort : AlarmPort;
    }

    part def LoanService {
        port loanServicePort : LoanServicePort;
        port historyPort : LoanServicePort;
        port reminderPort : ReminderPort;

        attribute unpaidFeeThreshold : Real = 10;
        attribute availabilityScope : String = "library opening hours";
    }

    part def NotificationService {
        port reminderPort : ~ReminderPort;
        port receiptPort : ~ReceiptPort;
        port emailPort : EmailPort;

        attribute reminderLeadTime : DurationValue = 3 [day];
    }

    part def SelfServicePortal {
        port ssoPort : SsoPort;
        port historyPort : LoanServicePort;
    }

    part def UniversitySsoService {
        port ssoPort : ~SsoPort;
    }

    part def EmailServer {
        port emailPort : ~EmailPort;
    }

    part def LibrarySelfService {
        part loanKiosk : LoanKiosk;
        part returnMachine : ReturnMachine;
        part securityGate : SecurityGate;
        part loanService : LoanService;
        part notificationService : NotificationService;
        part selfServicePortal : SelfServicePortal;

        connect loanKiosk.loanRequestPort to loanService.loanServicePort;
        connect returnMachine.loanReturnPort to loanService.loanServicePort;
        connect loanKiosk.receiptPort to notificationService.receiptPort;
        connect loanService.reminderPort to notificationService.reminderPort;
        connect selfServicePortal.historyPort to loanService.historyPort;
    }

    part librarySelfService : LibrarySelfService;

    // ---------------- Requirements ----------------
    requirement <'LIB-01'> cardIdentification {
        doc /* The kiosk shall identify the borrower by reading the university ID card. */
    }

    requirement <'LIB-02'> loanRegistration {
        doc /* The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag. */
    }

    requirement <'LIB-03'> loanEligibility {
        doc /* The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR. */
        subject loanService : LoanService;
        attribute feeLimit : Real = 10;
        require constraint { loanService.unpaidFeeThreshold >= feeLimit }
    }

    requirement <'LIB-04'> receiptIssuance {
        doc /* The kiosk shall print or email a receipt listing all borrowed items and their due dates. */
    }

    requirement <'LIB-05'> returnAndReactivation {
        doc /* The return machine shall accept returned items at any time and reactivate their security tags. */
    }

    requirement <'LIB-06'> gateAlarm {
        doc /* The security gate shall raise an alarm when an item with an active security tag passes through it. */
    }

    requirement <'LIB-07'> reminderEmail {
        doc /* The system shall send a reminder email three days before the due date of each loan. */
        subject notificationService : NotificationService;
        attribute leadTime : DurationValue = 3 [day];
        require constraint { notificationService.reminderLeadTime == leadTime }
    }

    requirement <'LIB-08'> loanTransactionPerformance {
        doc /* A complete loan transaction of up to five items shall take less than 30 seconds. */
        subject loanKiosk : LoanKiosk;
        attribute maxTime : DurationValue = 30 [s];
        attribute maxItems : Integer = 5;
        require constraint { loanKiosk.transactionTimeLimit < maxTime }
        require constraint { loanKiosk.maxItemsPerTransaction <= maxItems }
    }

    requirement <'LIB-09'> portalSsoAuthentication {
        doc /* Borrowers shall authenticate via the university SSO service before viewing their loan history. */
    }

    requirement <'LIB-10'> kioskWcagConformance {
        doc /* The kiosk user interface shall conform to WCAG 2.1 level AA. */
    }

    requirement <'LIB-11'> selfServiceAvailability {
        doc /* The self-service system shall be available during all library opening hours. */
    }

    // ---------------- Satisfaction ----------------
    satisfy cardIdentification by librarySelfService.loanKiosk;
    satisfy loanRegistration by librarySelfService.loanKiosk;
    satisfy loanEligibility by librarySelfService.loanService;
    satisfy receiptIssuance by librarySelfService.loanKiosk;
    satisfy returnAndReactivation by librarySelfService.returnMachine;
    satisfy gateAlarm by librarySelfService.securityGate;
    satisfy reminderEmail by librarySelfService.notificationService;
    satisfy loanTransactionPerformance by librarySelfService.loanKiosk;
    satisfy portalSsoAuthentication by librarySelfService.selfServicePortal;
    satisfy kioskWcagConformance by librarySelfService.loanKiosk;
    satisfy selfServiceAvailability by librarySelfService.loanService;

    // ---------------- Verification ----------------
    verification cardIdentificationTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify cardIdentification;
        }
    }

    verification loanRegistrationTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify loanRegistration;
        }
    }

    verification loanEligibilityTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify loanEligibility;
        }
    }

    verification receiptContentDemonstration {
        subject testSubject : LibrarySelfService;
        objective {
            verify receiptIssuance;
        }
    }

    verification returnTagReactivationTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify returnAndReactivation;
        }
    }

    verification gateAlarmTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify gateAlarm;
        }
    }

    verification reminderEmailTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify reminderEmail;
        }
    }

    verification loanTransactionTimingTest {
        subject testSubject : LibrarySelfService;
        objective {
            verify loanTransactionPerformance;
        }
    }

    verification portalSsoInspection {
        subject testSubject : LibrarySelfService;
        objective {
            verify portalSsoAuthentication;
        }
    }

    verification wcagConformanceAnalysis {
        subject testSubject : LibrarySelfService;
        objective {
            verify kioskWcagConformance;
        }
    }

    verification availabilityAnalysis {
        subject testSubject : LibrarySelfService;
        objective {
            verify selfServiceAvailability;
        }
    }
}
```