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
[ERROR syntax] line 207:13: no viable alternative at input '<'
[ERROR syntax] line 207:25: no viable alternative at input 'by'
[ERROR syntax] line 207:52: no viable alternative at input '.'
[ERROR syntax] line 208:13: no viable alternative at input '<'
[ERROR syntax] line 208:25: no viable alternative at input 'by'
[ERROR syntax] line 208:52: no viable alternative at input '.'
[ERROR syntax] line 209:13: no viable alternative at input '<'
[ERROR syntax] line 209:25: no viable alternative at input 'by'
[ERROR syntax] line 209:52: no viable alternative at input '.'
[ERROR syntax] line 210:13: no viable alternative at input '<'
[ERROR syntax] line 210:26: no viable alternative at input 'by'
[ERROR syntax] line 210:53: no viable alternative at input '.'
[ERROR syntax] line 211:13: no viable alternative at input '<'
[ERROR syntax] line 211:26: no viable alternative at input 'by'
[ERROR syntax] line 211:53: no viable alternative at input '.'
[ERROR syntax] line 212:13: no viable alternative at input '<'
[ERROR syntax] line 212:26: no viable alternative at input 'by'
[ERROR syntax] line 212:53: no viable alternative at input '.'
[ERROR syntax] line 213:13: no viable alternative at input '<'
[ERROR syntax] line 213:26: no viable alternative at input 'by'
[ERROR syntax] line 213:53: no viable alternative at input '.'
[ERROR syntax] line 214:13: no viable alternative at input '<'
[ERROR syntax] line 214:26: no viable alternative at input 'by'
[ERROR syntax] line 214:53: no viable alternative at input '.'
[ERROR syntax] line 215:13: no viable alternative at input '<'
[ERROR syntax] line 215:26: no viable alternative at input 'by'
[ERROR syntax] line 215:53: no viable alternative at input '.'
[ERROR syntax] line 216:13: no viable alternative at input '<'
[ERROR syntax] line 216:26: no viable alternative at input 'by'
[ERROR syntax] line 216:53: no viable alternative at input '.'
[ERROR syntax] line 217:13: no viable alternative at input '<'
[ERROR syntax] line 217:25: no viable alternative at input 'by'
[ERROR syntax] line 217:52: no viable alternative at input '.'
[ERROR syntax] line 218:13: no viable alternative at input '<'
[ERROR syntax] line 218:26: no viable alternative at input 'by'
[ERROR syntax] line 218:53: no viable alternative at input '.'
[ERROR syntax] line 219:13: no viable alternative at input '<'
[ERROR syntax] line 219:26: no viable alternative at input 'by'
[ERROR syntax] line 219:53: no viable alternative at input '.'
[ERROR syntax] line 225:9: no viable alternative at input 'objective'
... and 1 more errors

## Requirement IDs that MUST remain in the model
4.9.5.1, 4.9.5.4, 4.9.9.1, 4.9.10.1, 4.9.10.2, 4.9.10.3, 4.9.10.4, 4.9.12.1, 4.9.12.2, 4.9.12.3, 5.2.1.1, 5.2.1.2a, 5.2.1.2c

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package EtcsRbcSupervisionSystem {
   2 | 
   3 |     // ===== Items =====
   4 |     item def TrainIntegrityStatus;
   5 |     item def DriverInput;
   6 |     item def DisplayInfo;
   7 |     item def FailureIndication;
   8 |     item def OnboardToTracksideMessage;
   9 |     item def TracksideToOnboardMessage;
  10 |     item def EmergencyBrakeCommand;
  11 |     item def HandoverMessage;
  12 | 
  13 |     // ===== Port definitions =====
  14 |     port def IntegrityPort {
  15 |         out item integrityStatus : TrainIntegrityStatus;
  16 |     }
  17 |     port def DmiPort {
  18 |         inout item driverInput : DriverInput;
  19 |         inout item displayInfo : DisplayInfo;
  20 |         inout item failureIndication : FailureIndication;
  21 |     }
  22 |     port def DriverInterfacePort {
  23 |         inout item driverInput : DriverInput;
  24 |         inout item displayInfo : DisplayInfo;
  25 |     }
  26 |     port def RadioMessagePort {
  27 |         inout item onboardToTrackside : OnboardToTracksideMessage;
  28 |         inout item tracksideToOnboard : TracksideToOnboardMessage;
  29 |     }
  30 |     port def RadioLinkPort {
  31 |         inout item onboardToTrackside : OnboardToTracksideMessage;
  32 |         inout item tracksideToOnboard : TracksideToOnboardMessage;
  33 |     }
  34 |     port def BrakeCommandPort {
  35 |         out item brakeCommand : EmergencyBrakeCommand;
  36 |     }
  37 |     port def RbcHandoverPort {
  38 |         inout item handoverMessage : HandoverMessage;
  39 |     }
  40 | 
  41 |     // ===== Interface definitions =====
  42 |     interface def IntegrityInterface {
  43 |         end supplier : IntegrityPort;
  44 |         end consumer : ~IntegrityPort;
  45 |     }
  46 |     interface def DmiInterface {
  47 |         end supervisorEnd : DmiPort;
  48 |         end dmiEnd : ~DmiPort;
  49 |     }
  50 |     interface def DriverInterface {
  51 |         end driverEnd : DriverInterfacePort;
  52 |         end dmiEnd : ~DriverInterfacePort;
  53 |     }
  54 |     interface def RadioMessageInterface {
  55 |         end supervisorEnd : RadioMessagePort;
  56 |         end radioEnd : ~RadioMessagePort;
  57 |     }
  58 |     interface def RadioLinkInterface {
  59 |         end onboardEnd : RadioLinkPort;
  60 |         end tracksideEnd : ~RadioLinkPort;
  61 |     }
  62 |     interface def BrakeCommandInterface {
  63 |         end commandSource : BrakeCommandPort;
  64 |         end commandSink : ~BrakeCommandPort;
  65 |     }
  66 |     interface def RbcHandoverInterface {
  67 |         end rbcEnd : RbcHandoverPort;
  68 |         end neighbourEnd : ~RbcHandoverPort;
  69 |     }
  70 | 
  71 |     // ===== Part definitions =====
  72 |     part def OnboardSupervisor {
  73 |         port integrityIn : ~IntegrityPort;
  74 |         port dmiPort : DmiPort;
  75 |         port radioPort : RadioMessagePort;
  76 |         port brakePort : BrakeCommandPort;
  77 |         attribute trainStationary : ScalarValues::Boolean;
  78 |         attribute canStopAtProposedTarget : ScalarValues::Boolean;
  79 |         attribute operationalRadioCount : ScalarValues::Integer;
  80 |     }
  81 |     part def TrainIntegrityInterface {
  82 |         port externalIntegrityIn : ~IntegrityPort;
  83 |         port integrityOut : IntegrityPort;
  84 |     }
  85 |     part def OnboardRadioUnit {
  86 |         port supervisorPort : ~RadioMessagePort;
  87 |         port trackPort : RadioLinkPort;
  88 |         attribute numberOfRadios : ScalarValues::Integer;
  89 |     }
  90 |     part def DmiUnit {
  91 |         port supervisorPort : ~DmiPort;
  92 |         port driverPort : DriverInterfacePort;
  93 |     }
  94 |     part def BrakeInterfaceUnit {
  95 |         port commandIn : ~BrakeCommandPort;
  96 |         port trainBrakeOut : BrakeCommandPort;
  97 |     }
  98 |     part def RbcServer {
  99 |         port radioLink : ~RadioLinkPort;
 100 |         port neighbourRbcPort : RbcHandoverPort;
 101 |     }
 102 |     part def Driver {
 103 |         port dmiPort : ~DriverInterfacePort;
 104 |     }
 105 |     part def ExternalIntegritySystem {
 106 |         port integrityOut : IntegrityPort;
 107 |     }
 108 |     part def TrainBrakeSystem {
 109 |         port brakeIn : ~BrakeCommandPort;
 110 |     }
 111 |     part def NeighbourRbc {
 112 |         port handoverPort : ~RbcHandoverPort;
 113 |     }
 114 | 
 115 |     // ===== Requirements =====
 116 |     requirement <'4.9.5.1'> externalIntegritySending {
 117 |         doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
 118 |     }
 119 |     requirement <'4.9.5.4'> manualIntegrityConfirmation {
 120 |         doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
 121 |         attribute trainStationary : ScalarValues::Boolean;
 122 |         require constraint { trainStationary == true }
 123 |     }
 124 |     requirement <'4.9.9.1'> trainDataSending {
 125 |         doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
 126 |     }
 127 |     requirement <'4.9.10.1'> cooperativeMaRevocation {
 128 |         doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
 129 |     }
 130 |     requirement <'4.9.10.2'> revocationToNewTarget {
 131 |         doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
 132 |     }
 133 |     requirement <'4.9.10.3'> newTargetAcceptanceCheck {
 134 |         doc /* The new target location shall be checked for acceptance by the on board. */
 135 |     }
 136 |     requirement <'4.9.10.4'> rejectUnreachableTarget {
 137 |         doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
 138 |         attribute canStopAtProposedTarget : ScalarValues::Boolean;
 139 |     }
 140 |     requirement <'4.9.12.1'> automaticRbcTransition {
 141 |         doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
 142 |     }
 143 |     requirement <'4.9.12.2'> noPenaltyTwoRadios {
 144 |         doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
 145 |         attribute operationalRadioCount : ScalarValues::Integer;
 146 |     }
 147 |     requirement <'4.9.12.3'> possiblePenaltyOneRadio {
 148 |         doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
 149 |         attribute operationalRadioCount : ScalarValues::Integer;
 150 |     }
 151 |     requirement <'5.2.1.1'> failureBrakeReaction {
 152 |         doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
 153 |     }
 154 |     requirement <'5.2.1.2a'> failureDisplay {
 155 |         doc /* The occurrence of a failure shall be displayed on the DMI. */
 156 |     }
 157 |     requirement <'5.2.1.2c'> performanceRestrictionReport {
 158 |         doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
 159 |     }
 160 | 
 161 |     // ===== System =====
 162 |     part etcsRbcSupervisionSystem {
 163 |         part onboardSupervisor : OnboardSupervisor;
 164 |         part trainIntegrityInterface : TrainIntegrityInterface;
 165 |         part onboardRadioUnit : OnboardRadioUnit;
 166 |         part dmiUnit : DmiUnit;
 167 |         part brakeInterface : BrakeInterfaceUnit;
 168 |         part rbcServer : RbcServer;
 169 | 
 170 |         // External actors
 171 |         part driver : Driver;
 172 |         part externalIntegritySystem : ExternalIntegritySystem;
 173 |         part trainBrakeSystem : TrainBrakeSystem;
 174 |         part neighbourRbc : NeighbourRbc;
 175 | 
 176 |         // Connections
 177 |         interface externalIntegrityToInterface : IntegrityInterface
 178 |             connect supplier ::> externalIntegritySystem.integrityOut
 179 |             to consumer ::> trainIntegrityInterface.externalIntegrityIn;
 180 |         interface integrityToSupervisor : IntegrityInterface
 181 |             connect supplier ::> trainIntegrityInterface.integrityOut
 182 |             to consumer ::> onboardSupervisor.integrityIn;
 183 |         interface supervisorToDmi : DmiInterface
 184 |             connect supervisorEnd ::> onboardSupervisor.dmiPort
 185 |             to dmiEnd ::> dmiUnit.supervisorPort;
 186 |         interface driverToDmi : DriverInterface
 187 |             connect driverEnd ::> driver.dmiPort
 188 |             to dmiEnd ::> dmiUnit.driverPort;
 189 |         interface supervisorToRadio : RadioMessageInterface
 190 |             connect supervisorEnd ::> onboardSupervisor.radioPort
 191 |             to radioEnd ::> onboardRadioUnit.supervisorPort;
 192 |         interface radioToRbc : RadioLinkInterface
 193 |             connect onboardEnd ::> onboardRadioUnit.trackPort
 194 |             to tracksideEnd ::> rbcServer.radioLink;
 195 |         interface supervisorToBrakeInterface : BrakeCommandInterface
 196 |             connect commandSource ::> onboardSupervisor.brakePort
 197 |             to commandSink ::> brakeInterface.commandIn;
 198 |         interface brakeInterfaceToTrainBrake : BrakeCommandInterface
 199 |             connect commandSource ::> brakeInterface.trainBrakeOut
 200 |             to commandSink ::> trainBrakeSystem.brakeIn;
 201 |         interface rbcToNeighbourRbc : RbcHandoverInterface
 202 |             connect rbcEnd ::> rbcServer.neighbourRbcPort
 203 |             to neighbourEnd ::> neighbourRbc.handoverPort;
 204 |     }
 205 | 
 206 |     // ===== Allocations =====
 207 |     satisfy <'4.9.5.1'> by etcsRbcSupervisionSystem.trainIntegrityInterface;
 208 |     satisfy <'4.9.5.4'> by etcsRbcSupervisionSystem.onboardSupervisor;
 209 |     satisfy <'4.9.9.1'> by etcsRbcSupervisionSystem.onboardSupervisor;
 210 |     satisfy <'4.9.10.1'> by etcsRbcSupervisionSystem.rbcServer;
 211 |     satisfy <'4.9.10.2'> by etcsRbcSupervisionSystem.rbcServer;
 212 |     satisfy <'4.9.10.3'> by etcsRbcSupervisionSystem.onboardSupervisor;
 213 |     satisfy <'4.9.10.4'> by etcsRbcSupervisionSystem.onboardSupervisor;
 214 |     satisfy <'4.9.12.1'> by etcsRbcSupervisionSystem.rbcServer;
 215 |     satisfy <'4.9.12.2'> by etcsRbcSupervisionSystem.onboardRadioUnit;
 216 |     satisfy <'4.9.12.3'> by etcsRbcSupervisionSystem.onboardRadioUnit;
 217 |     satisfy <'5.2.1.1'> by etcsRbcSupervisionSystem.onboardSupervisor;
 218 |     satisfy <'5.2.1.2a'> by etcsRbcSupervisionSystem.dmiUnit;
 219 |     satisfy <'5.2.1.2c'> by etcsRbcSupervisionSystem.onboardSupervisor;
 220 | 
 221 |     // ===== Verification =====
 222 |     verification def externalIntegrityForwardingTest {
 223 |         doc /* Inject external integrity status and verify it reaches the RBC. Method: test */
 224 |         subject sut : OnboardSupervisor;
 225 |         objective { verify <'4.9.5.1'>; }
 226 |     }
 227 |     verification def manualIntegrityConfirmationTest {
 228 |         doc /* Confirm integrity at standstill (accepted) and while moving (rejected). Method: test */
 229 |         subject sut : OnboardSupervisor;
 230 |         objective { verify <'4.9.5.4'>; }
 231 |     }
 232 |     verification def trainDataSendingTest {
 233 |         doc /* Verify train data sent after driver confirmation and upon RBC area entry. Method: test */
 234 |         subject sut : OnboardSupervisor;
 235 |         objective { verify <'4.9.9.1'>; }
 236 |     }
 237 |     verification def maRevocationTest {
 238 |         doc /* RBC proposes new target; verify acceptance when stoppable and rejection with old target retained otherwise. Method: test */
 239 |         subject sut : OnboardSupervisor;
 240 |         objective {
 241 |             verify <'4.9.10.1'>;
 242 |             verify <'4.9.10.2'>;
 243 |             verify <'4.9.10.3'>;
 244 |             verify <'4.9.10.4'>;
 245 |         }
 246 |     }
 247 |     verification def rbcHandoverTest {
 248 |         doc /* Cross an RBC boundary and verify no driver intervention. Method: demonstration */
 249 |         subject sut : RbcServer;
 250 |         objective { verify <'4.9.12.1'>; }
 251 |     }
 252 |     verification def handoverPerformanceAnalysis {
 253 |         doc /* Analyse spacing/speed impact of handover with two radios versus one radio. Method: analysis */
 254 |         subject sut : OnboardRadioUnit;
 255 |         objective {
 256 |             verify <'4.9.12.2'>;
 257 |             verify <'4.9.12.3'>;
 258 |         }
 259 |     }
 260 |     verification def failureBrakeTest {
 261 |         doc /* Inject safety-relevant failure and verify immediate brake command and stop. Method: test */
 262 |         subject sut : OnboardSupervisor;
 263 |         objective { verify <'5.2.1.1'>; }
 264 |     }
 265 |     verification def failureDisplayTest {
 266 |         doc /* Inject failure and verify DMI indication. Method: test */
 267 |         subject sut : DmiUnit;
 268 |         objective { verify <'5.2.1.2a'>; }
 269 |     }
 270 |     verification def performanceRestrictionReportTest {
 271 |         doc /* Inject degraded-performance failure and verify report to the RBC. Method: test */
 272 |         subject sut : OnboardSupervisor;
 273 |         objective { verify <'5.2.1.2c'>; }
 274 |     }
 275 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

