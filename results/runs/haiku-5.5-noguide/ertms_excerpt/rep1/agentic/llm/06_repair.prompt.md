# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 2 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 3:24: no viable alternative at input '::'
[ERROR syntax] line 358:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 72:40: Couldn't resolve reference to Type 'Boolean'.
[ERROR unresolved_reference] line 73:46: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 74:32: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 89:44: Couldn't resolve reference to Type 'Boolean'.
[ERROR unresolved_reference] line 105:43: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 114:45: Couldn't resolve reference to Type 'Boolean'.
[ERROR semantic] line 72:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 73:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 74:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 89:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 105:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 114:9: An attribute must be typed by attribute definitions.

## Previous attempts
- attempt 1: 31 -> 15 errors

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
  26 |         ref item integrityStatus : TrainIntegrityStatus;
  27 |     }
  28 | 
  29 |     port def DmiPort {
  30 |         ref item driverConfirmation : DriverConfirmation;
  31 |         ref item displayMessage : DisplayMessage;
  32 |     }
  33 | 
  34 |     port def HandoverEventPort {
  35 |         ref item handoverEvent : HandoverEvent;
  36 |     }
  37 | 
  38 |     port def RadioLinkPort {
  39 |         ref item integrityStatus : TrainIntegrityStatus;
  40 |         ref item trainData : TrainData;
  41 |         ref item performanceRestriction : PerformanceRestriction;
  42 |         ref item movementAuthority : MovementAuthority;
  43 |         ref item targetLocation : TargetLocation;
  44 |         ref item handoverCommand : HandoverCommand;
  45 |     }
  46 | 
  47 |     port def RadioControlPort {
  48 |         ref item radioChannelState : RadioChannelState;
  49 |     }
  50 | 
  51 |     port def SpeedPort {
  52 |         ref item trainSpeed : TrainSpeed;
  53 |     }
  54 | 
  55 |     port def BrakeCommandPort {
  56 |         ref item brakeCommand : BrakeCommand;
  57 |         ref item brakingEstimate : BrakingEstimate;
  58 |     }
  59 | 
  60 |     // ---------------------------------------------------------------
  61 |     // Interface definition (trackside air interface)
  62 |     // ---------------------------------------------------------------
  63 |     interface def RbcRadioInterface {
  64 |         end port onboardEnd : RadioLinkPort;
  65 |         end port tracksideEnd : RadioLinkPort;
  66 |     }
  67 | 
  68 |     // ---------------------------------------------------------------
  69 |     // Internal ETCS on-board components
  70 |     // ---------------------------------------------------------------
  71 |     part def TrainIntegrityManager {
  72 |         attribute integrityConfirmed : Boolean;
  73 |         attribute stationarySpeedThreshold : Real = 0; // km/h
  74 |         attribute trainSpeed : Real; // km/h
  75 | 
  76 |         in port integrityIn : TrainIntegrityPort;
  77 |         in port driverConfirmIn : DmiPort;
  78 |         in port speedIn : SpeedPort;
  79 |         out port integrityOut : RadioLinkPort;
  80 |     }
  81 | 
  82 |     part def TrainDataReporter {
  83 |         in port driverConfirmIn : DmiPort;
  84 |         in port handoverEventIn : HandoverEventPort;
  85 |         out port trainDataOut : RadioLinkPort;
  86 |     }
  87 | 
  88 |     part def MovementAuthorityManager {
  89 |         attribute targetLocationAccepted : Boolean;
  90 |         item activeTargetLocation : TargetLocation;
  91 | 
  92 |         in port maIn : RadioLinkPort;
  93 |         out port maOut : RadioLinkPort;
  94 |         in port brakingEstimateIn : BrakeCommandPort;
  95 |         in port speedIn : SpeedPort;
  96 |     }
  97 | 
  98 |     part def RbcHandoverController {
  99 |         in port handoverCommandIn : RadioLinkPort;
 100 |         out port handoverEventOut : HandoverEventPort;
 101 |         out port radioSelectOut : RadioControlPort;
 102 |     }
 103 | 
 104 |     part def RadioChannelManager {
 105 |         attribute operationalRadioCount : Integer;
 106 | 
 107 |         in port uplinkIn : RadioLinkPort;
 108 |         out port downlinkOut : RadioLinkPort;
 109 |         in port radioControl : RadioControlPort;
 110 |         inout port rbcLink : RadioLinkPort;
 111 |     }
 112 | 
 113 |     part def TrainSupervisionFailureMonitor {
 114 |         attribute emergencyBrakeCommanded : Boolean;
 115 | 
 116 |         out port brakeCmdOut : BrakeCommandPort;
 117 |         out port failureDisplayOut : DmiPort;
 118 |         out port restrictionOut : RadioLinkPort;
 119 |     }
 120 | 
 121 |     part def DriverMachineInterface {
 122 |         inout port driverIo : DmiPort;
 123 |         in port displayIn : DmiPort;
 124 |         out port confirmOut : DmiPort;
 125 |     }
 126 | 
 127 |     // ---------------------------------------------------------------
 128 |     // System: ETCS on-board equipment (internal architecture)
 129 |     // ---------------------------------------------------------------
 130 |     part def EtcsOnboardEquipment {
 131 |         part trainIntegrityManager : TrainIntegrityManager;
 132 |         part trainDataReporter : TrainDataReporter;
 133 |         part movementAuthorityManager : MovementAuthorityManager;
 134 |         part rbcHandoverController : RbcHandoverController;
 135 |         part radioChannelManager : RadioChannelManager;
 136 |         part trainSupervisionFailureMonitor : TrainSupervisionFailureMonitor;
 137 |         part driverMachineInterface : DriverMachineInterface;
 138 | 
 139 |         connect driverMachineInterface.confirmOut to trainIntegrityManager.driverConfirmIn;
 140 |         connect driverMachineInterface.confirmOut to trainDataReporter.driverConfirmIn;
 141 |         connect trainIntegrityManager.integrityOut to radioChannelManager.uplinkIn;
 142 |         connect trainDataReporter.trainDataOut to radioChannelManager.uplinkIn;
 143 |         connect trainSupervisionFailureMonitor.restrictionOut to radioChannelManager.uplinkIn;
 144 |         connect movementAuthorityManager.maOut to radioChannelManager.uplinkIn;
 145 |         connect radioChannelManager.downlinkOut to movementAuthorityManager.maIn;
 146 |         connect radioChannelManager.downlinkOut to rbcHandoverController.handoverCommandIn;
 147 |         connect rbcHandoverController.radioSelectOut to radioChannelManager.radioControl;
 148 |         connect rbcHandoverController.handoverEventOut to trainDataReporter.handoverEventIn;
 149 |         connect trainSupervisionFailureMonitor.failureDisplayOut to driverMachineInterface.displayIn;
 150 |     }
 151 | 
 152 |     // ---------------------------------------------------------------
 153 |     // External actors and systems (outside the ETCS on-board boundary)
 154 |     // ---------------------------------------------------------------
 155 |     part def TrainIntegrityDetectionSystem {
 156 |         out port integrityOut : TrainIntegrityPort;
 157 |     }
 158 | 
 159 |     part def SpeedSensor {
 160 |         out port speedOut : SpeedPort;
 161 |     }
 162 | 
 163 |     part def BrakeSystem {
 164 |         inout port brakeLink : BrakeCommandPort;
 165 |     }
 166 | 
 167 |     part def Driver {
 168 |         inout port cabIo : DmiPort;
 169 |     }
 170 | 
 171 |     part def RbcTrackside {
 172 |         inout port rbcLink : RadioLinkPort;
 173 |     }
 174 | 
 175 |     // ---------------------------------------------------------------
 176 |     // Context: on-board equipment with its environment
 177 |     // ---------------------------------------------------------------
 178 |     part def EtcsOnboardContext {
 179 |         part etcsOnboardEquipment : EtcsOnboardEquipment;
 180 |         part trainIntegrityDetectionSystem : TrainIntegrityDetectionSystem;
 181 |         part speedSensor : SpeedSensor;
 182 |         part brakeSystem : BrakeSystem;
 183 |         part driver : Driver;
 184 |         part rbcTrackside : RbcTrackside;
 185 | 
 186 |         connect trainIntegrityDetectionSystem.integrityOut to etcsOnboardEquipment.trainIntegrityManager.integrityIn;
 187 |         connect driver.cabIo to etcsOnboardEquipment.driverMachineInterface.driverIo;
 188 |         connect speedSensor.speedOut to etcsOnboardEquipment.trainIntegrityManager.speedIn;
 189 |         connect speedSensor.speedOut to etcsOnboardEquipment.movementAuthorityManager.speedIn;
 190 |         connect etcsOnboardEquipment.trainSupervisionFailureMonitor.brakeCmdOut to brakeSystem.brakeLink;
 191 |         connect brakeSystem.brakeLink to etcsOnboardEquipment.movementAuthorityManager.brakingEstimateIn;
 192 |         interface rbcRadioLink : RbcRadioInterface
 193 |             connect etcsOnboardEquipment.radioChannelManager.rbcLink to rbcTrackside.rbcLink;
 194 |     }
 195 | 
 196 |     part etcsSystem : EtcsOnboardContext;
 197 | 
 198 |     // ---------------------------------------------------------------
 199 |     // Requirements (identifiers preserved as short names)
 200 |     // ---------------------------------------------------------------
 201 |     requirement <'4.9.5.1'> integrityReporting {
 202 |         doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
 203 |     }
 204 | 
 205 |     requirement <'4.9.5.4'> driverIntegrityConfirmation {
 206 |         doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
 207 |         subject trainIntegrityManager : TrainIntegrityManager;
 208 |         require constraint stationaryConfirmation {
 209 |             trainIntegrityManager.trainSpeed <= trainIntegrityManager.stationarySpeedThreshold
 210 |         }
 211 |     }
 212 | 
 213 |     requirement <'4.9.9.1'> trainDataReporting {
 214 |         doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
 215 |     }
 216 | 
 217 |     requirement <'4.9.10.1'> maCooperativeRevocation {
 218 |         doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
 219 |     }
 220 | 
 221 |     requirement <'4.9.10.2'> maRevocationNewTarget {
 222 |         doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
 223 |     }
 224 | 
 225 |     requirement <'4.9.10.3'> targetLocationAcceptanceCheck {
 226 |         doc /* The new target location shall be checked for acceptance by the on board. */
 227 |     }
 228 | 
 229 |     requirement <'4.9.10.4'> targetLocationRejection {
 230 |         doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
 231 |     }
 232 | 
 233 |     requirement <'4.9.12.1'> automaticRbcHandover {
 234 |         doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
 235 |     }
 236 | 
 237 |     requirement <'4.9.12.2'> twoRadioHandoverNoPenalty {
 238 |         doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
 239 |     }
 240 | 
 241 |     requirement <'4.9.12.3'> singleRadioHandover {
 242 |         doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
 243 |     }
 244 | 
 245 |     requirement <'5.2.1.1'> trainborneFailureEmergencyBrake {
 246 |         doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
 247 |         subject trainSupervisionFailureMonitor : TrainSupervisionFailureMonitor;
 248 |         require constraint emergencyBrakeOnFailure {
 249 |             trainSupervisionFailureMonitor.emergencyBrakeCommanded == true
 250 |         }
 251 |     }
 252 | 
 253 |     requirement <'5.2.1.2a'> failureDmiDisplay {
 254 |         doc /* The occurrence of a failure shall be displayed on the DMI. */
 255 |     }
 256 | 
 257 |     requirement <'5.2.1.2c'> failureRestrictionToRbc {
 258 |         doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
 259 |     }
 260 | 
 261 |     // ---------------------------------------------------------------
 262 |     // Requirement allocations (satisfy)
 263 |     // ---------------------------------------------------------------
 264 |     satisfy integrityReporting by etcsSystem.etcsOnboardEquipment.trainIntegrityManager;
 265 |     satisfy driverIntegrityConfirmation by etcsSystem.etcsOnboardEquipment.trainIntegrityManager;
 266 |     satisfy trainDataReporting by etcsSystem.etcsOnboardEquipment.trainDataReporter;
 267 |     satisfy maCooperativeRevocation by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 268 |     satisfy maRevocationNewTarget by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 269 |     satisfy targetLocationAcceptanceCheck by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 270 |     satisfy targetLocationRejection by etcsSystem.etcsOnboardEquipment.movementAuthorityManager;
 271 |     satisfy automaticRbcHandover by etcsSystem.etcsOnboardEquipment.rbcHandoverController;
 272 |     satisfy twoRadioHandoverNoPenalty by etcsSystem.etcsOnboardEquipment.radioChannelManager;
 273 |     satisfy singleRadioHandover by etcsSystem.etcsOnboardEquipment.radioChannelManager;
 274 |     satisfy trainborneFailureEmergencyBrake by etcsSystem.etcsOnboardEquipment.trainSupervisionFailureMonitor;
 275 |     satisfy failureDmiDisplay by etcsSystem.etcsOnboardEquipment.driverMachineInterface;
 276 |     satisfy failureRestrictionToRbc by etcsSystem.etcsOnboardEquipment.trainSupervisionFailureMonitor;
 277 | 
 278 |     // ---------------------------------------------------------------
 279 |     // Verification cases
 280 |     // ---------------------------------------------------------------
 281 |     verification integrityReportingTest {
 282 |         doc /* Method: test. Inject an integrity status from the external detection system and verify it is transmitted to the RBC. */
 283 |         subject sut : EtcsOnboardEquipment;
 284 |         objective { verify integrityReporting; }
 285 |     }
 286 | 
 287 |     verification stationaryConfirmationTest {
 288 |         doc /* Method: test. Attempt driver integrity confirmation at speeds above and at zero; verify it is accepted only when stationary. */
 289 |         subject sut : EtcsOnboardEquipment;
 290 |         objective { verify driverIntegrityConfirmation; }
 291 |     }
 292 | 
 293 |     verification trainDataTriggerDemonstration {
 294 |         doc /* Method: demonstration. Demonstrate train data transmission after driver confirmation and on RBC area entry. */
 295 |         subject sut : EtcsOnboardEquipment;
 296 |         objective { verify trainDataReporting; }
 297 |     }
 298 | 
 299 |     verification revocationCooperativeTest {
 300 |         doc /* Method: test. Verify a previously issued Movement Authority is revoked through RBC-train exchange. */
 301 |         subject sut : EtcsOnboardEquipment;
 302 |         objective { verify maCooperativeRevocation; }
 303 |     }
 304 | 
 305 |     verification revocationNewTargetTest {
 306 |         doc /* Method: test. Verify the revocation proceeds to a new target location proposed by the RBC. */
 307 |         subject sut : EtcsOnboardEquipment;
 308 |         objective { verify maRevocationNewTarget; }
 309 |     }
 310 | 
 311 |     verification targetAcceptanceAnalysis {
 312 |         doc /* Method: analysis. Analyse the stop-feasibility check logic against braking model and speed inputs. */
 313 |         subject sut : EtcsOnboardEquipment;
 314 |         objective { verify targetLocationAcceptanceCheck; }
 315 |     }
 316 | 
 317 |     verification targetRejectionTest {
 318 |         doc /* Method: test. Propose an infeasible target and verify rejection with the old target retained. */
 319 |         subject sut : EtcsOnboardEquipment;
 320 |         objective { verify targetLocationRejection; }
 321 |     }
 322 | 
 323 |     verification automaticHandoverDemonstration {
 324 |         doc /* Method: demonstration. Demonstrate RBC-to-RBC transition across area boundaries with no driver action. */
 325 |         subject sut : EtcsOnboardEquipment;
 326 |         objective { verify automaticRbcHandover; }
 327 |     }
 328 | 
 329 |     verification twoRadioPerformanceAnalysis {
 330 |         doc /* Method: analysis. Verify with two operational radios that handover causes no change in spacing or speed. */
 331 |         subject sut : EtcsOnboardEquipment;
 332 |         objective { verify twoRadioHandoverNoPenalty; }
 333 |     }
 334 | 
 335 |     verification singleRadioHandoverTest {
 336 |         doc /* Method: test. Verify with one operational radio that handover completes successfully, accepting any penalty. */
 337 |         subject sut : EtcsOnboardEquipment;
 338 |         objective { verify singleRadioHandover; }
 339 |     }
 340 | 
 341 |     verification failureBrakeAnalysis {
 342 |         doc /* Method: analysis. FMEA-based analysis that supervision-compromising failures lead to immediate brake command. */
 343 |         subject sut : EtcsOnboardEquipment;
 344 |         objective { verify trainborneFailureEmergencyBrake; }
 345 |     }
 346 | 
 347 |     verification failureDisplayInspection {
 348 |         doc /* Method: inspection. Inspect the DMI to confirm failure occurrences are displayed. */
 349 |         subject sut : EtcsOnboardEquipment;
 350 |         objective { verify failureDmiDisplay; }
 351 |     }
 352 | 
 353 |     verification restrictionTransmissionTest {
 354 |         doc /* Method: test. Inject a failure and verify the performance restriction is transmitted to the RBC where communication is available. */
 355 |         subject sut : EtcsOnboardEquipment;
 356 |         objective { verify failureRestrictionToRbc; }
 357 |     }
 358 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

