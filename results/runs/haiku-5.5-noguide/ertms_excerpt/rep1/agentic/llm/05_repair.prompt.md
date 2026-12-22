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
[ERROR syntax] line 355:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 69:40: Couldn't resolve reference to Type 'ScalarValues::Boolean'.
[ERROR unresolved_reference] line 70:46: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 71:32: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 86:44: Couldn't resolve reference to Type 'ScalarValues::Boolean'.
[ERROR unresolved_reference] line 102:43: Couldn't resolve reference to Type 'ScalarValues::Integer'.
[ERROR unresolved_reference] line 111:45: Couldn't resolve reference to Type 'ScalarValues::Boolean'.
[ERROR semantic] line 26:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 30:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 31:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 35:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 39:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 40:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 41:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 42:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 43:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 44:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 48:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 52:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 56:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 57:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 63:5: Must have at least two related elements
[ERROR semantic] line 69:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 70:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 71:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 86:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 87:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 102:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 111:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
4.9.5.1, 4.9.5.4, 4.9.9.1, 4.9.10.1, 4.9.10.2, 4.9.10.3, 4.9.10.4, 4.9.12.1, 4.9.12.2, 4.9.12.3, 5.2.1.1, 5.2.1.2a, 5.2.1.2c

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package EtcsOnboardEquipmentModel {
   2 | 
   3 |     import ScalarValues::*;
   4 | 
   5 |     // ---------------------------------------------------------------
   6 |     // Items
   7 |     // ---------------------------------------------------------------
   8 |     item def TrainIntegrityStatus;
   9 |     item def DriverConfirmation;
  10 |     item def TrainSpeed;
  11 |     item def TrainData;
  12 |     item def HandoverEvent;
  13 |     item def MovementAuthority;
  14 |     item def TargetLocation;
  15 |     item def BrakingEstimate;
  16 |     item def BrakeCommand;
  17 |     item def PerformanceRestriction;
  18 |     item def HandoverCommand;
  19 |     item def RadioChannelState;
  20 |     item def DisplayMessage;
  21 | 
  22 |     // ---------------------------------------------------------------
  23 |     // Port definitions (direction is given on port usages)
  24 |     // ---------------------------------------------------------------
  25 |     port def TrainIntegrityPort {
  26 |         item integrityStatus : TrainIntegrityStatus;
  27 |     }
  28 | 
  29 |     port def DmiPort {
  30 |         item driverConfirmation : DriverConfirmation;
  31 |         item displayMessage : DisplayMessage;
  32 |     }
  33 | 
  34 |     port def HandoverEventPort {
  35 |         item handoverEvent : HandoverEvent;
  36 |     }
  37 | 
  38 |     port def RadioLinkPort {
  39 |         item integrityStatus : TrainIntegrityStatus;
  40 |         item trainData : TrainData;
  41 |         item performanceRestriction : PerformanceRestriction;
  42 |         item movementAuthority : MovementAuthority;
  43 |         item targetLocation : TargetLocation;
  44 |         item handoverCommand : HandoverCommand;
  45 |     }
  46 | 
  47 |     port def RadioControlPort {
  48 |         item radioChannelState : RadioChannelState;
  49 |     }
  50 | 
  51 |     port def SpeedPort {
  52 |         item trainSpeed : TrainSpeed;
  53 |     }
  54 | 
  55 |     port def BrakeCommandPort {
  56 |         item brakeCommand : BrakeCommand;
  57 |         item brakingEstimate : BrakingEstimate;
  58 |     }
  59 | 
  60 |     // ---------------------------------------------------------------
  61 |     // Interface definition (trackside air interface)
  62 |     // ---------------------------------------------------------------
  63 |     interface def RbcRadioInterface;
  64 | 
  65 |     // ---------------------------------------------------------------
  66 |     // Internal ETCS on-board components
  67 |     // ---------------------------------------------------------------
  68 |     part def TrainIntegrityManager {
  69 |         attribute integrityConfirmed : ScalarValues::Boolean;
  70 |         attribute stationarySpeedThreshold : ScalarValues::Real = 0; // km/h
  71 |         attribute trainSpeed : ScalarValues::Real; // km/h
  72 | 
  73 |         in port integrityIn : TrainIntegrityPort;
  74 |         in port driverConfirmIn : DmiPort;
  75 |         in port speedIn : SpeedPort;
  76 |         out port integrityOut : RadioLinkPort;
  77 |     }
  78 | 
  79 |     part def TrainDataReporter {
  80 |         in port driverConfirmIn : DmiPort;
  81 |         in port handoverEventIn : HandoverEventPort;
  82 |         out port trainDataOut : RadioLinkPort;
  83 |     }
  84 | 
  85 |     part def MovementAuthorityManager {
  86 |         attribute targetLocationAccepted : ScalarValues::Boolean;
  87 |         attribute activeTargetLocation : TargetLocation;
  88 | 
  89 |         in port maIn : RadioLinkPort;
  90 |         out port maOut : RadioLinkPort;
  91 |         in port brakingEstimateIn : BrakeCommandPort;
  92 |         in port speedIn : SpeedPort;
  93 |     }
  94 | 
  95 |     part def RbcHandoverController {
  96 |         in port handoverCommandIn : RadioLinkPort;
  97 |         out port handoverEventOut : HandoverEventPort;
  98 |         out port radioSelectOut : RadioControlPort;
  99 |     }
 100 | 
 101 |     part def RadioChannelManager {
 102 |         attribute operationalRadioCount : ScalarValues::Integer;
 103 | 
 104 |         in port uplinkIn : RadioLinkPort;
 105 |         out port downlinkOut : RadioLinkPort;
 106 |         in port radioControl : RadioControlPort;
 107 |         inout port rbcLink : RadioLinkPort;
 108 |     }
 109 | 
 110 |     part def TrainSupervisionFailureMonitor {
 111 |         attribute emergencyBrakeCommanded : ScalarValues::Boolean;
 112 | 
 113 |         out port brakeCmdOut : BrakeCommandPort;
 114 |         out port failureDisplayOut : DmiPort;
 115 |         out port restrictionOut : RadioLinkPort;
 116 |     }
 117 | 
 118 |     part def DriverMachineInterface {
 119 |         inout port driverIo : DmiPort;
 120 |         in port displayIn : DmiPort;
 121 |         out port confirmOut : DmiPort;
 122 |     }
 123 | 
 124 |     // ---------------------------------------------------------------
 125 |     // System: ETCS on-board equipment (internal architecture)
 126 |     // ---------------------------------------------------------------
 127 |     part def EtcsOnboardEquipment {
 128 |         part trainIntegrityManager : TrainIntegrityManager;
 129 |         part trainDataReporter : TrainDataReporter;
 130 |         part movementAuthorityManager : MovementAuthorityManager;
 131 |         part rbcHandoverController : RbcHandoverController;
 132 |         part radioChannelManager : RadioChannelManager;
 133 |         part trainSupervisionFailureMonitor : TrainSupervisionFailureMonitor;
 134 |         part driverMachineInterface : DriverMachineInterface;
 135 | 
 136 |         connect driverMachineInterface.confirmOut to trainIntegrityManager.driverConfirmIn;
 137 |         connect driverMachineInterface.confirmOut to trainDataReporter.driverConfirmIn;
 138 |         connect trainIntegrityManager.integrityOut to radioChannelManager.uplinkIn;
 139 |         connect trainDataReporter.trainDataOut to radioChannelManager.uplinkIn;
 140 |         connect trainSupervisionFailureMonitor.restrictionOut to radioChannelManager.uplinkIn;
 141 |         connect movementAuthorityManager.maOut to radioChannelManager.uplinkIn;
 142 |         connect radioChannelManager.downlinkOut to movementAuthorityManager.maIn;
 143 |         connect radioChannelManager.downlinkOut to rbcHandoverController.handoverCommandIn;
 144 |         connect rbcHandoverController.radioSelectOut to radioChannelManager.radioControl;
 145 |         connect rbcHandoverController.handoverEventOut to trainDataReporter.handoverEventIn;
 146 |         connect trainSupervisionFailureMonitor.failureDisplayOut to driverMachineInterface.displayIn;
 147 |     }
 148 | 
 149 |     // ---------------------------------------------------------------
 150 |     // External actors and systems (outside the ETCS on-board boundary)
 151 |     // ---------------------------------------------------------------
 152 |     part def TrainIntegrityDetectionSystem {
 153 |         out port integrityOut : TrainIntegrityPort;
 154 |     }
 155 | 
 156 |     part def SpeedSensor {
 157 |         out port speedOut : SpeedPort;
 158 |     }
 159 | 
 160 |     part def BrakeSystem {
 161 |         inout port brakeLink : BrakeCommandPort;
 162 |     }
 163 | 
 164 |     part def Driver {
 165 |         inout port cabIo : DmiPort;
 166 |     }
 167 | 
 168 |     part def RbcTrackside {
 169 |         inout port rbcLink : RadioLinkPort;
 170 |     }
 171 | 
 172 |     // ---------------------------------------------------------------
 173 |     // Context: on-board equipment with its environment
 174 |     // ---------------------------------------------------------------
 175 |     part def EtcsOnboardContext {
 176 |         part etcsOnboardEquipment : EtcsOnboardEquipment;
 177 |         part trainIntegrityDetectionSystem : TrainIntegrityDetectionSystem;
 178 |         part speedSensor : SpeedSensor;
 179 |         part brakeSystem : BrakeSystem;
 180 |         part driver : Driver;
 181 |         part rbcTrackside : RbcTrackside;
 182 | 
 183 |         connect trainIntegrityDetectionSystem.integrityOut to etcsOnboardEquipment.trainIntegrityManager.integrityIn;
 184 |         connect driver.cabIo to etcsOnboardEquipment.driverMachineInterface.driverIo;
 185 |         connect speedSensor.speedOut to etcsOnboardEquipment.trainIntegrityManager.speedIn;
 186 |         connect speedSensor.speedOut to etcsOnboardEquipment.movementAuthorityManager.speedIn;
 187 |         connect etcsOnboardEquipment.trainSupervisionFailureMonitor.brakeCmdOut to brakeSystem.brakeLink;
 188 |         connect brakeSystem.brakeLink to etcsOnboardEquipment.movementAuthorityManager.brakingEstimateIn;
 189 |         interface rbcRadioLink : RbcRadioInterface
 190 |             connect etcsOnboardEquipment.radioChannelManager.rbcLink to rbcTrackside.rbcLink;
 191 |     }
 192 | 
 193 |     part etcsSystem : EtcsOnboardContext;
 194 | 
 195 |     // ---------------------------------------------------------------
 196 |     // Requirements (identifiers preserved as short names)
 197 |     // ---------------------------------------------------------------
 198 |     requirement <'4.9.5.1'> integrityReporting {
 199 |         doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
 200 |     }
 201 | 
 202 |     requirement <'4.9.5.4'> driverIntegrityConfirmation {
 203 |         doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
 204 |         subject trainIntegrityManager : TrainIntegrityManager;
 205 |         require constraint stationaryConfirmation {
 206 |             trainIntegrityManager.trainSpeed <= trainIntegrityManager.stationarySpeedThreshold
 207 |         }
 208 |     }
 209 | 
 210 |     requirement <'4.9.9.1'> trainDataReporting {
 211 |         doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
 212 |     }
 213 | 
 214 |     requirement <'4.9.10.1'> maCooperativeRevocation {
 215 |         doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
 216 |     }
 217 | 
 218 |     requirement <'4.9.10.2'> maRevocationNewTarget {
 219 |         doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
 220 |     }
 221 | 
 222 |     requirement <'4.9.10.3'> targetLocationAcceptanceCheck {
 223 |         doc /* The new target location shall be checked for acceptance by the on board. */
 224 |     }
 225 | 
 226 |     requirement <'4.9.10.4'> targetLocationRejection {
 227 |         doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
 228 |     }
 229 | 
 230 |     requirement <'4.9.12.1'> automaticRbcHandover {
 231 |         doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
 232 |     }
 233 | 
 234 |     requirement <'4.9.12.2'> twoRadioHandoverNoPenalty {
 235 |         doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
 236 |     }
 237 | 
 238 |     requirement <'4.9.12.3'> singleRadioHandover {
 239 |         doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
 240 |     }
 241 | 
 242 |     requirement <'5.2.1.1'> trainborneFailureEmergencyBrake {
 243 |         doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
 244 |         subject trainSupervisionFailureMonitor : TrainSupervisionFailureMonitor;
 245 |         require constraint emergencyBrakeOnFailure {
 246 |             trainSupervisionFailureMonitor.emergencyBrakeCommanded == true
 247 |         }
 248 |     }
 249 | 
 250 |     requirement <'5.2.1.2a'> failureDmiDisplay {
 251 |         doc /* The occurrence of a failure shall be displayed on the DMI. */
 252 |     }
 253 | 
 254 |     requirement <'5.2.1.2c'> failureRestrictionToRbc {
 255 |         doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
 256 |     }
 257 | 
 258 |     // ---------------------------------------------------------------
 259 |     // Requirement allocations (satisfy)
 260 |     // ---------------------------------------------------------------
 261 |     satisfy integrityReporting by etcsSystem.etcsOnboardEquipment.trainIntegrityManager;
 262 |     satisfy driverIntegrityConfirmation by etcsSystem.etcsOnboardEquipment.trainIntegrityManager;
 263 |     satisfy trainDataReporting by etcsSystem.etcsOnboardEquipment.trainDataReporter;
 264 |     satisfy maCooperativeRevocation by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 265 |     satisfy maRevocationNewTarget by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 266 |     satisfy targetLocationAcceptanceCheck by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 267 |     satisfy targetLocationRejection by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 268 |     satisfy automaticRbcHandover by etcsSystem.etcsOnboardEquipment.rbcHandoverController;
 269 |     satisfy twoRadioHandoverNoPenalty by etcsSystem.etcsOnboardEquipment.radioChannelManager;
 270 |     satisfy singleRadioHandover by etcsSystem.etcsOnboardEquipment.radioChannelManager;
 271 |     satisfy trainborneFailureEmergencyBrake by etcsSystem.etcsOnboardEquipment.trainSupervisionFailureMonitor;
 272 |     satisfy failureDmiDisplay by etcsSystem.etcsOnboardEquipment.driverMachineInterface;
 273 |     satisfy failureRestrictionToRbc by etcsSystem.etcsOnboardEquipment.trainSupervisionFailureMonitor;
 274 | 
 275 |     // ---------------------------------------------------------------
 276 |     // Verification cases
 277 |     // ---------------------------------------------------------------
 278 |     verification integrityReportingTest {
 279 |         doc /* Method: test. Inject an integrity status from the external detection system and verify it is transmitted to the RBC. */
 280 |         subject sut : EtcsOnboardEquipment;
 281 |         objective { verify integrityReporting; }
 282 |     }
 283 | 
 284 |     verification stationaryConfirmationTest {
 285 |         doc /* Method: test. Attempt driver integrity confirmation at speeds above and at zero; verify it is accepted only when stationary. */
 286 |         subject sut : EtcsOnboardEquipment;
 287 |         objective { verify driverIntegrityConfirmation; }
 288 |     }
 289 | 
 290 |     verification trainDataTriggerDemonstration {
 291 |         doc /* Method: demonstration. Demonstrate train data transmission after driver confirmation and on RBC area entry. */
 292 |         subject sut : EtcsOnboardEquipment;
 293 |         objective { verify trainDataReporting; }
 294 |     }
 295 | 
 296 |     verification revocationCooperativeTest {
 297 |         doc /* Method: test. Verify a previously issued Movement Authority is revoked through RBC-train exchange. */
 298 |         subject sut : EtcsOnboardEquipment;
 299 |         objective { verify maCooperativeRevocation; }
 300 |     }
 301 | 
 302 |     verification revocationNewTargetTest {
 303 |         doc /* Method: test. Verify the revocation proceeds to a new target location proposed by the RBC. */
 304 |         subject sut : EtcsOnboardEquipment;
 305 |         objective { verify maRevocationNewTarget; }
 306 |     }
 307 | 
 308 |     verification targetAcceptanceAnalysis {
 309 |         doc /* Method: analysis. Analyse the stop-feasibility check logic against braking model and speed inputs. */
 310 |         subject sut : EtcsOnboardEquipment;
 311 |         objective { verify targetLocationAcceptanceCheck; }
 312 |     }
 313 | 
 314 |     verification targetRejectionTest {
 315 |         doc /* Method: test. Propose an infeasible target and verify rejection with the old target retained. */
 316 |         subject sut : EtcsOnboardEquipment;
 317 |         objective { verify targetLocationRejection; }
 318 |     }
 319 | 
 320 |     verification automaticHandoverDemonstration {
 321 |         doc /* Method: demonstration. Demonstrate RBC-to-RBC transition across area boundaries with no driver action. */
 322 |         subject sut : EtcsOnboardEquipment;
 323 |         objective { verify automaticRbcHandover; }
 324 |     }
 325 | 
 326 |     verification twoRadioPerformanceAnalysis {
 327 |         doc /* Method: analysis. Verify with two operational radios that handover causes no change in spacing or speed. */
 328 |         subject sut : EtcsOnboardEquipment;
 329 |         objective { verify twoRadioHandoverNoPenalty; }
 330 |     }
 331 | 
 332 |     verification singleRadioHandoverTest {
 333 |         doc /* Method: test. Verify with one operational radio that handover completes successfully, accepting any penalty. */
 334 |         subject sut : EtcsOnboardEquipment;
 335 |         objective { verify singleRadioHandover; }
 336 |     }
 337 | 
 338 |     verification failureBrakeAnalysis {
 339 |         doc /* Method: analysis. FMEA-based analysis that supervision-compromising failures lead to immediate brake command. */
 340 |         subject sut : EtcsOnboardEquipment;
 341 |         objective { verify trainborneFailureEmergencyBrake; }
 342 |     }
 343 | 
 344 |     verification failureDisplayInspection {
 345 |         doc /* Method: inspection. Inspect the DMI to confirm failure occurrences are displayed. */
 346 |         subject sut : EtcsOnboardEquipment;
 347 |         objective { verify failureDmiDisplay; }
 348 |     }
 349 | 
 350 |     verification restrictionTransmissionTest {
 351 |         doc /* Method: test. Inject a failure and verify the performance restriction is transmitted to the RBC where communication is available. */
 352 |         subject sut : EtcsOnboardEquipment;
 353 |         objective { verify failureRestrictionToRbc; }
 354 |     }
 355 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

