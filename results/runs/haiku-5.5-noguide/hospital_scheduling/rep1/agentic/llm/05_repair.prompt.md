# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 1 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 3:24: no viable alternative at input '::'
[ERROR syntax] line 54:20: no viable alternative at input 'message'
[ERROR syntax] line 302:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 149:43: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 149:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ClinicAppointmentBookingModel {
   2 | 
   3 |     import ScalarValues::*;
   4 | 
   5 |     // ---------------------------------------------------------------
   6 |     // Item definitions
   7 |     // ---------------------------------------------------------------
   8 |     item def BookingRequest;
   9 |     item def TimeSlot;
  10 |     item def Appointment;
  11 |     item def WaitlistEntry;
  12 |     item def SlotBlock;
  13 |     item def Credentials;
  14 |     item def PatientRecord;
  15 |     item def Message;
  16 | 
  17 |     // ---------------------------------------------------------------
  18 |     // Port definitions
  19 |     // ---------------------------------------------------------------
  20 |     port def PatientInteractionPort {
  21 |         inout item bookingRequest : BookingRequest;
  22 |         inout item timeSlot : TimeSlot;
  23 |         inout item appointment : Appointment;
  24 |     }
  25 | 
  26 |     port def AppointmentCommandPort {
  27 |         inout item bookingRequest : BookingRequest;
  28 |         inout item timeSlot : TimeSlot;
  29 |         inout item appointment : Appointment;
  30 |     }
  31 | 
  32 |     port def SlotQueryPort {
  33 |         inout item timeSlot : TimeSlot;
  34 |     }
  35 | 
  36 |     port def SlotBlockPort {
  37 |         inout item slotBlock : SlotBlock;
  38 |     }
  39 | 
  40 |     port def StaffInteractionPort {
  41 |         inout item slotBlock : SlotBlock;
  42 |         inout item credentials : Credentials;
  43 |     }
  44 | 
  45 |     port def AuthPort {
  46 |         inout item credentials : Credentials;
  47 |     }
  48 | 
  49 |     port def ReminderPort {
  50 |         inout item appointment : Appointment;
  51 |     }
  52 | 
  53 |     port def SmsPort {
  54 |         inout item message : Message;
  55 |     }
  56 | 
  57 |     port def WaitlistPort {
  58 |         inout item waitlistEntry : WaitlistEntry;
  59 |     }
  60 | 
  61 |     port def HisPort {
  62 |         inout item appointment : Appointment;
  63 |     }
  64 | 
  65 |     port def PatientDataPort {
  66 |         inout item patientRecord : PatientRecord;
  67 |     }
  68 | 
  69 |     // ---------------------------------------------------------------
  70 |     // Requirements (IDs preserved as short names)
  71 |     // ---------------------------------------------------------------
  72 |     requirement <'R-001'> bookOnlineAppointments {
  73 |         doc /* Patients shall be able to book, reschedule and cancel appointments online. */
  74 |     }
  75 | 
  76 |     requirement <'R-002'> offerOnlyJointlyAvailableSlots {
  77 |         doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
  78 |     }
  79 | 
  80 |     requirement <'R-003'> sendSmsReminder48h {
  81 |         doc /* The system shall send an SMS reminder 48 hours before each appointment. */
  82 |         subject reminderSubject : ReminderService;
  83 |         require constraint { reminderSubject.reminderLeadTimeHours == 48 }
  84 |     }
  85 | 
  86 |     requirement <'R-004'> staffBlockTimeSlots {
  87 |         doc /* Clinic staff shall be able to block time slots for holidays and training. */
  88 |     }
  89 | 
  90 |     requirement <'R-005'> transferConfirmedAppointmentsToHis {
  91 |         doc /* Confirmed appointments shall be transferred to the hospital information system. */
  92 |     }
  93 | 
  94 |     requirement <'R-006'> offerFreedSlotToWaitlist {
  95 |         doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
  96 |     }
  97 | 
  98 |     requirement <'R-007'> bookingPagesLoadQuickly {
  99 |         doc /* The booking pages should load quickly even at peak times. */
 100 |     }
 101 | 
 102 |     requirement <'R-008'> processPatientDataGdpr {
 103 |         doc /* Patient data shall be processed in accordance with the GDPR. */
 104 |     }
 105 | 
 106 |     requirement <'R-009'> staffTwoFactorLogin {
 107 |         doc /* Staff users shall log in with two-factor authentication. */
 108 |     }
 109 | 
 110 |     requirement <'R-010'> highAvailability {
 111 |         doc /* The system should be highly available. */
 112 |     }
 113 | 
 114 |     // ---------------------------------------------------------------
 115 |     // Component part definitions
 116 |     // ---------------------------------------------------------------
 117 |     part def PatientBookingPortal {
 118 |         port patientInteraction : ~PatientInteractionPort;
 119 |         port appointmentCommand : AppointmentCommandPort;
 120 |     }
 121 | 
 122 |     part def AppointmentManager {
 123 |         port commandIn : ~AppointmentCommandPort;
 124 |         port slotRequest : SlotQueryPort;
 125 |         port hisTransfer : HisPort;
 126 |         port waitlistRequest : WaitlistPort;
 127 |         port reminderSchedule : ReminderPort;
 128 |         port patientData : PatientDataPort;
 129 |     }
 130 | 
 131 |     part def SlotAvailabilityService {
 132 |         port slotService : ~SlotQueryPort;
 133 |         port blockInput : ~SlotBlockPort;
 134 |     }
 135 | 
 136 |     part def StaffConsole {
 137 |         port staffInteraction : ~StaffInteractionPort;
 138 |         port blockCommand : SlotBlockPort;
 139 |         port authRequest : AuthPort;
 140 |     }
 141 | 
 142 |     part def StaffAuthenticationService {
 143 |         port authService : ~AuthPort;
 144 |     }
 145 | 
 146 |     part def ReminderService {
 147 |         port reminderIn : ~ReminderPort;
 148 |         port smsOut : SmsPort;
 149 |         attribute reminderLeadTimeHours : Real = 48; // hours, relative to appointment start
 150 |     }
 151 | 
 152 |     part def WaitingListService {
 153 |         port waitlistIn : ~WaitlistPort;
 154 |         port offerSms : SmsPort;
 155 |     }
 156 | 
 157 |     part def HisIntegrationGateway {
 158 |         port hisTransfer : ~HisPort;
 159 |         port hisOut : HisPort;
 160 |     }
 161 | 
 162 |     part def PatientDataStore {
 163 |         port dataAccess : ~PatientDataPort;
 164 |     }
 165 | 
 166 |     part def PlatformRuntime {
 167 |     }
 168 | 
 169 |     // ---------------------------------------------------------------
 170 |     // External actor and system part definitions
 171 |     // ---------------------------------------------------------------
 172 |     part def Patient {
 173 |         port patientUi : PatientInteractionPort;
 174 |     }
 175 | 
 176 |     part def ClinicStaff {
 177 |         port staffUi : StaffInteractionPort;
 178 |     }
 179 | 
 180 |     part def HospitalInformationSystem {
 181 |         port hisIn : ~HisPort;
 182 |     }
 183 | 
 184 |     part def SmsProvider {
 185 |         port smsIn : ~SmsPort;
 186 |     }
 187 | 
 188 |     part def ClinicAppointmentBookingSystem {
 189 |         part patientBookingPortal : PatientBookingPortal;
 190 |         part appointmentManager : AppointmentManager;
 191 |         part slotAvailabilityService : SlotAvailabilityService;
 192 |         part staffConsole : StaffConsole;
 193 |         part staffAuthenticationService : StaffAuthenticationService;
 194 |         part reminderService : ReminderService;
 195 |         part waitingListService : WaitingListService;
 196 |         part hisIntegrationGateway : HisIntegrationGateway;
 197 |         part patientDataStore : PatientDataStore;
 198 |         part platformRuntime : PlatformRuntime;
 199 | 
 200 |         connect patientBookingPortal.appointmentCommand to appointmentManager.commandIn;
 201 |         connect appointmentManager.slotRequest to slotAvailabilityService.slotService;
 202 |         connect staffConsole.authRequest to staffAuthenticationService.authService;
 203 |         connect staffConsole.blockCommand to slotAvailabilityService.blockInput;
 204 |         connect appointmentManager.reminderSchedule to reminderService.reminderIn;
 205 |         connect appointmentManager.waitlistRequest to waitingListService.waitlistIn;
 206 |         connect appointmentManager.hisTransfer to hisIntegrationGateway.hisTransfer;
 207 |         connect appointmentManager.patientData to patientDataStore.dataAccess;
 208 |     }
 209 | 
 210 |     // ---------------------------------------------------------------
 211 |     // System context: system, actors, external connections, allocations
 212 |     // ---------------------------------------------------------------
 213 |     part def ClinicBookingContext {
 214 |         part clinicSystem : ClinicAppointmentBookingSystem;
 215 |         part patient : Patient;
 216 |         part clinicStaff : ClinicStaff;
 217 |         part hospitalInformationSystem : HospitalInformationSystem;
 218 |         part smsProvider : SmsProvider;
 219 | 
 220 |         connect patient.patientUi to clinicSystem.patientBookingPortal.patientInteraction;
 221 |         connect clinicStaff.staffUi to clinicSystem.staffConsole.staffInteraction;
 222 |         connect clinicSystem.hisIntegrationGateway.hisOut to hospitalInformationSystem.hisIn;
 223 |         connect clinicSystem.reminderService.smsOut to smsProvider.smsIn;
 224 |         connect clinicSystem.waitingListService.offerSms to smsProvider.smsIn;
 225 | 
 226 |         satisfy bookOnlineAppointments by clinicSystem.appointmentManager;
 227 |         satisfy bookOnlineAppointments by clinicSystem.patientBookingPortal;
 228 |         satisfy offerOnlyJointlyAvailableSlots by clinicSystem.slotAvailabilityService;
 229 |         satisfy sendSmsReminder48h by clinicSystem.reminderService;
 230 |         satisfy staffBlockTimeSlots by clinicSystem.staffConsole;
 231 |         satisfy staffBlockTimeSlots by clinicSystem.slotAvailabilityService;
 232 |         satisfy transferConfirmedAppointmentsToHis by clinicSystem.hisIntegrationGateway;
 233 |         satisfy offerFreedSlotToWaitlist by clinicSystem.waitingListService;
 234 |         satisfy bookingPagesLoadQuickly by clinicSystem.patientBookingPortal;
 235 |         satisfy processPatientDataGdpr by clinicSystem.patientDataStore;
 236 |         satisfy staffTwoFactorLogin by clinicSystem.staffAuthenticationService;
 237 |         satisfy highAvailability by clinicSystem.platformRuntime;
 238 |     }
 239 | 
 240 |     // ---------------------------------------------------------------
 241 |     // Verification cases
 242 |     // ---------------------------------------------------------------
 243 |     verification verifyOnlineBookingLifecycle {
 244 |         doc /* Method: test. End-to-end tests of booking, rescheduling and cancelling an appointment through the portal. */
 245 |         subject sut : ClinicAppointmentBookingSystem;
 246 |         objective { verify bookOnlineAppointments; }
 247 |     }
 248 | 
 249 |     verification verifySlotIntersection {
 250 |         doc /* Method: test. Test cases where clinician or room is busy, confirming no slot is offered unless both are free. */
 251 |         subject sut : ClinicAppointmentBookingSystem;
 252 |         objective { verify offerOnlyJointlyAvailableSlots; }
 253 |     }
 254 | 
 255 |     verification verifyReminderLeadTime {
 256 |         doc /* Method: test. Schedule appointments and confirm SMS dispatch occurs 48 hours before each appointment. */
 257 |         subject sut : ClinicAppointmentBookingSystem;
 258 |         objective { verify sendSmsReminder48h; }
 259 |     }
 260 | 
 261 |     verification verifyStaffSlotBlocking {
 262 |         doc /* Method: demonstration. Staff block holiday and training periods and confirm the blocked slots are not offered to patients. */
 263 |         subject sut : ClinicAppointmentBookingSystem;
 264 |         objective { verify staffBlockTimeSlots; }
 265 |     }
 266 | 
 267 |     verification verifyHisTransfer {
 268 |         doc /* Method: test. Confirm every confirmed appointment reaches the HIS interface with correct content. */
 269 |         subject sut : ClinicAppointmentBookingSystem;
 270 |         objective { verify transferConfirmedAppointmentsToHis; }
 271 |     }
 272 | 
 273 |     verification verifyWaitingListOffer {
 274 |         doc /* Method: test. Cancel an appointment with waiting patients and confirm the freed slot is offered to them. */
 275 |         subject sut : ClinicAppointmentBookingSystem;
 276 |         objective { verify offerFreedSlotToWaitlist; }
 277 |     }
 278 | 
 279 |     verification verifyBookingPageLoadTime {
 280 |         doc /* Method: test. Load testing at projected peak concurrency, measuring booking page load time against the agreed target. */
 281 |         subject sut : ClinicAppointmentBookingSystem;
 282 |         objective { verify bookingPagesLoadQuickly; }
 283 |     }
 284 | 
 285 |     verification verifyGdprCompliance {
 286 |         doc /* Method: inspection. Review of data processing records, lawful basis, retention, access control and data subject rights handling. */
 287 |         subject sut : ClinicAppointmentBookingSystem;
 288 |         objective { verify processPatientDataGdpr; }
 289 |     }
 290 | 
 291 |     verification verifyTwoFactorStaffLogin {
 292 |         doc /* Method: test. Confirm staff login fails without the second factor and succeeds with both factors. */
 293 |         subject sut : ClinicAppointmentBookingSystem;
 294 |         objective { verify staffTwoFactorLogin; }
 295 |     }
 296 | 
 297 |     verification verifyHighAvailability {
 298 |         doc /* Method: analysis. Availability modelling of the redundant deployment and failover, checked against an agreed availability target. */
 299 |         subject sut : ClinicAppointmentBookingSystem;
 300 |         objective { verify highAvailability; }
 301 |     }
 302 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

