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
[ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 2:24: no viable alternative at input '::'
[ERROR syntax] line 3:15: no viable alternative at input '::'
[ERROR syntax] line 4:14: no viable alternative at input '::'
[ERROR syntax] line 298:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 95:33: Couldn't resolve reference to Type 'DurationValue'.
[ERROR unresolved_reference] line 95:52: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 107:37: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 123:46: Couldn't resolve reference to Type 'DurationValue'.
[ERROR unresolved_reference] line 123:65: Couldn't resolve reference to Element 'min'.
[ERROR unresolved_reference] line 181:59: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 191:67: Couldn't resolve reference to Element 'min'.
[ERROR semantic] line 95:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 107:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 123:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
LK-1, LK-2, LK-3, LK-4, LK-5, LK-6, LK-7, LK-8

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartDoorLockModel {
   2 |     import ScalarValues::*;
   3 |     import ISQ::*;
   4 |     import SI::*;
   5 | 
   6 |     // ---------- Items ----------
   7 |     item def NfcCredentialExchange;
   8 |     item def BleUnlockCommand;
   9 |     item def CredentialPresentation;
  10 |     item def UnlockCommand;
  11 |     item def LockCommand;
  12 |     item def MechanicalRelease;
  13 |     item def ElectricalPower;
  14 |     item def AccessLogRecord;
  15 |     item def AccessRightsUpdate;
  16 | 
  17 |     // ---------- Port definitions ----------
  18 |     port def NfcRfPort {
  19 |         inout item exchange : NfcCredentialExchange;
  20 |     }
  21 |     port def BleRadioPort {
  22 |         inout item command : BleUnlockCommand;
  23 |     }
  24 |     port def CredentialPort {
  25 |         out item presentation : CredentialPresentation;
  26 |     }
  27 |     port def ActuationPort {
  28 |         out item unlock : UnlockCommand;
  29 |         out item lock : LockCommand;
  30 |     }
  31 |     port def MechanicalPort {
  32 |         out item release : MechanicalRelease;
  33 |     }
  34 |     port def PowerPort {
  35 |         out item power : ElectricalPower;
  36 |     }
  37 |     port def BackhaulPort {
  38 |         inout item logRecord : AccessLogRecord;
  39 |         inout item rightsUpdate : AccessRightsUpdate;
  40 |     }
  41 |     port def CloudLinkPort {
  42 |         inout item logRecord : AccessLogRecord;
  43 |         inout item rightsUpdate : AccessRightsUpdate;
  44 |     }
  45 | 
  46 |     // ---------- Interface definitions ----------
  47 |     interface def NfcRfInterface {
  48 |         end badgeSide : NfcRfPort;
  49 |         end readerSide : NfcRfPort;
  50 |     }
  51 |     interface def BleRadioInterface {
  52 |         end phoneSide : BleRadioPort;
  53 |         end lockSide : BleRadioPort;
  54 |     }
  55 |     interface def CredentialInterface {
  56 |         end source : CredentialPort;
  57 |         end sink : ~CredentialPort;
  58 |     }
  59 |     interface def ActuationInterface {
  60 |         end source : ActuationPort;
  61 |         end sink : ~ActuationPort;
  62 |     }
  63 |     interface def MechanicalInterface {
  64 |         end source : MechanicalPort;
  65 |         end sink : ~MechanicalPort;
  66 |     }
  67 |     interface def PowerInterface {
  68 |         end source : PowerPort;
  69 |         end sink : ~PowerPort;
  70 |     }
  71 |     interface def BackhaulInterface {
  72 |         end lockSide : BackhaulPort;
  73 |         end gatewaySide : BackhaulPort;
  74 |     }
  75 |     interface def CloudLinkInterface {
  76 |         end gatewaySide : CloudLinkPort;
  77 |         end cloudSide : CloudLinkPort;
  78 |     }
  79 | 
  80 |     // ---------- Part definitions ----------
  81 |     part def NfcReader {
  82 |         port rfPort : NfcRfPort;
  83 |         port credentialOut : CredentialPort;
  84 |     }
  85 |     part def BleInterface {
  86 |         port radioPort : BleRadioPort;
  87 |         port credentialOut : CredentialPort;
  88 |     }
  89 |     part def AccessController {
  90 |         port nfcIn : ~CredentialPort;
  91 |         port bleIn : ~CredentialPort;
  92 |         port actuationOut : ActuationPort;
  93 |         port backhaulPort : BackhaulPort;
  94 |         port powerIn : ~PowerPort;
  95 |         attribute relockDelay : DurationValue = 5 [s];
  96 |     }
  97 |     part def LockActuator {
  98 |         port actuationIn : ~ActuationPort;
  99 |         port mechIn : ~MechanicalPort;
 100 |     }
 101 |     part def InsideHandle {
 102 |         port handleIn : ~MechanicalPort;
 103 |         port mechOut : MechanicalPort;
 104 |     }
 105 |     part def PowerSupply {
 106 |         port powerOut : PowerPort;
 107 |         attribute minimumOpenings : Integer = 40000;
 108 |     }
 109 |     part def LockUnit {
 110 |         part nfcReader : NfcReader;
 111 |         part bleInterface : BleInterface;
 112 |         part accessController : AccessController;
 113 |         part lockActuator : LockActuator;
 114 |         part insideHandle : InsideHandle;
 115 |         part powerSupply : PowerSupply;
 116 |     }
 117 |     part def Gateway {
 118 |         port lockSidePort : BackhaulPort;
 119 |         port cloudSidePort : CloudLinkPort;
 120 |     }
 121 |     part def CloudService {
 122 |         port gatewayPort : CloudLinkPort;
 123 |         attribute maxRightsPropagationTime : DurationValue = 1 [min];
 124 |     }
 125 |     part def NfcBadge {
 126 |         port nfcPort : NfcRfPort;
 127 |     }
 128 |     part def Smartphone {
 129 |         port blePort : BleRadioPort;
 130 |     }
 131 |     part def Occupant {
 132 |         port handleOut : MechanicalPort;
 133 |     }
 134 | 
 135 |     part def SmartDoorLockSystem {
 136 |         part lockUnit : LockUnit;
 137 |         part gateway : Gateway;
 138 |         part cloudService : CloudService;
 139 | 
 140 |         // external actors
 141 |         part nfcBadge : NfcBadge;
 142 |         part smartphone : Smartphone;
 143 |         part occupant : Occupant;
 144 | 
 145 |         interface badgeToReader : NfcRfInterface
 146 |             connect badgeSide ::> nfcBadge.nfcPort to readerSide ::> lockUnit.nfcReader.rfPort;
 147 |         interface phoneToBle : BleRadioInterface
 148 |             connect phoneSide ::> smartphone.blePort to lockSide ::> lockUnit.bleInterface.radioPort;
 149 |         interface readerToController : CredentialInterface
 150 |             connect source ::> lockUnit.nfcReader.credentialOut to sink ::> lockUnit.accessController.nfcIn;
 151 |         interface bleToController : CredentialInterface
 152 |             connect source ::> lockUnit.bleInterface.credentialOut to sink ::> lockUnit.accessController.bleIn;
 153 |         interface controllerToActuator : ActuationInterface
 154 |             connect source ::> lockUnit.accessController.actuationOut to sink ::> lockUnit.lockActuator.actuationIn;
 155 |         interface occupantToHandle : MechanicalInterface
 156 |             connect source ::> occupant.handleOut to sink ::> lockUnit.insideHandle.handleIn;
 157 |         interface handleToActuator : MechanicalInterface
 158 |             connect source ::> lockUnit.insideHandle.mechOut to sink ::> lockUnit.lockActuator.mechIn;
 159 |         interface batteryToController : PowerInterface
 160 |             connect source ::> lockUnit.powerSupply.powerOut to sink ::> lockUnit.accessController.powerIn;
 161 |         interface controllerToGateway : BackhaulInterface
 162 |             connect lockSide ::> lockUnit.accessController.backhaulPort to gatewaySide ::> gateway.lockSidePort;
 163 |         interface gatewayToCloud : CloudLinkInterface
 164 |             connect gatewaySide ::> gateway.cloudSidePort to cloudSide ::> cloudService.gatewayPort;
 165 |     }
 166 | 
 167 |     part smartDoorLockSystem : SmartDoorLockSystem;
 168 | 
 169 |     // ---------- Requirements ----------
 170 |     requirement <'LK-1'> nfcOpen {
 171 |         doc /* LK-1: The lock shall open when an authorised NFC badge is presented. */
 172 |     }
 173 | 
 174 |     requirement <'LK-2'> bleOpen {
 175 |         doc /* LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
 176 |     }
 177 | 
 178 |     requirement <'LK-3'> autoRelock {
 179 |         doc /* LK-3: The lock shall relock automatically 5 seconds after opening. */
 180 |         subject controller : AccessController;
 181 |         require constraint { controller.relockDelay == 5 [s] }
 182 |     }
 183 | 
 184 |     requirement <'LK-4'> accessLogging {
 185 |         doc /* LK-4: The lock shall record every access attempt and upload it via the gateway. */
 186 |     }
 187 | 
 188 |     requirement <'LK-5'> rightsUpdateLatency {
 189 |         doc /* LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
 190 |         subject cloud : CloudService;
 191 |         require constraint { cloud.maxRightsPropagationTime <= 1 [min] }
 192 |     }
 193 | 
 194 |     requirement <'LK-6'> batteryLife {
 195 |         doc /* LK-6: The battery shall last for at least 40,000 openings. */
 196 |         subject supply : PowerSupply;
 197 |         require constraint { supply.minimumOpenings >= 40000 }
 198 |     }
 199 | 
 200 |     requirement <'LK-7'> insideOpenable {
 201 |         doc /* LK-7: The door shall always be openable from the inside without a credential. */
 202 |     }
 203 | 
 204 |     requirement <'LK-8'> credentialProtection {
 205 |         doc /* LK-8: Credentials shall be protected against cloning and replay attacks. */
 206 |     }
 207 | 
 208 |     // ---------- Allocations (satisfy) ----------
 209 |     satisfy nfcOpen by smartDoorLockSystem.lockUnit.nfcReader;
 210 |     satisfy nfcOpen by smartDoorLockSystem.lockUnit.accessController;
 211 |     satisfy nfcOpen by smartDoorLockSystem.lockUnit.lockActuator;
 212 | 
 213 |     satisfy bleOpen by smartDoorLockSystem.lockUnit.bleInterface;
 214 |     satisfy bleOpen by smartDoorLockSystem.lockUnit.accessController;
 215 |     satisfy bleOpen by smartDoorLockSystem.lockUnit.lockActuator;
 216 | 
 217 |     satisfy autoRelock by smartDoorLockSystem.lockUnit.accessController;
 218 | 
 219 |     satisfy accessLogging by smartDoorLockSystem.lockUnit.accessController;
 220 |     satisfy accessLogging by smartDoorLockSystem.gateway;
 221 | 
 222 |     satisfy rightsUpdateLatency by smartDoorLockSystem.cloudService;
 223 |     satisfy rightsUpdateLatency by smartDoorLockSystem.gateway;
 224 |     satisfy rightsUpdateLatency by smartDoorLockSystem.lockUnit.accessController;
 225 | 
 226 |     satisfy batteryLife by smartDoorLockSystem.lockUnit.powerSupply;
 227 | 
 228 |     satisfy insideOpenable by smartDoorLockSystem.lockUnit.insideHandle;
 229 | 
 230 |     satisfy credentialProtection by smartDoorLockSystem.lockUnit.accessController;
 231 |     satisfy credentialProtection by smartDoorLockSystem.lockUnit.nfcReader;
 232 |     satisfy credentialProtection by smartDoorLockSystem.lockUnit.bleInterface;
 233 | 
 234 |     // ---------- Verification cases ----------
 235 |     verification def VerifyNfcOpen {
 236 |         doc /* Method: test. Present authorised and unauthorised NFC badges; the lock must open only for authorised ones. */
 237 |         subject sut : SmartDoorLockSystem;
 238 |         objective {
 239 |             verify nfcOpen;
 240 |         }
 241 |     }
 242 | 
 243 |     verification def VerifyBleOpen {
 244 |         doc /* Method: test. Send unlock commands from authorised and unauthorised smartphones over BLE; the lock must open only for authorised ones. */
 245 |         subject sut : SmartDoorLockSystem;
 246 |         objective {
 247 |             verify bleOpen;
 248 |         }
 249 |     }
 250 | 
 251 |     verification def VerifyRelockDelay {
 252 |         doc /* Method: test. Measure the time from opening to relock for both credential types; it must equal 5 s within timer tolerance. */
 253 |         subject sut : SmartDoorLockSystem;
 254 |         objective {
 255 |             verify autoRelock;
 256 |         }
 257 |     }
 258 | 
 259 |     verification def VerifyAccessLogging {
 260 |         doc /* Method: test. Perform granted and denied attempts on both interfaces; every attempt must appear in the cloud log via the gateway, including attempts made while the gateway is offline. */
 261 |         subject sut : SmartDoorLockSystem;
 262 |         objective {
 263 |             verify accessLogging;
 264 |         }
 265 |     }
 266 | 
 267 |     verification def VerifyRightsUpdateLatency {
 268 |         doc /* Method: test. Change or revoke a right in the cloud service and measure the time until the lock applies it; it must be at most 1 minute over repeated trials. */
 269 |         subject sut : SmartDoorLockSystem;
 270 |         objective {
 271 |             verify rightsUpdateLatency;
 272 |         }
 273 |     }
 274 | 
 275 |     verification def VerifyBatteryLife {
 276 |         doc /* Method: analysis. Energy budget analysis supported by per-opening current measurement; show at least 40,000 openings. */
 277 |         subject sut : SmartDoorLockSystem;
 278 |         objective {
 279 |             verify batteryLife;
 280 |         }
 281 |     }
 282 | 
 283 |     verification def VerifyInsideRelease {
 284 |         doc /* Method: demonstration. With the lock locked, with the battery removed and with the controller faulted, check that the door opens from inside using only the handle. */
 285 |         subject sut : SmartDoorLockSystem;
 286 |         objective {
 287 |             verify insideOpenable;
 288 |         }
 289 |     }
 290 | 
 291 |     verification def VerifyCredentialSecurity {
 292 |         doc /* Method: test. Attempt to open with cloned badge or phone credentials and with replayed NFC and BLE exchanges; all must be rejected. Complement with a cryptographic design review. */
 293 |         subject sut : SmartDoorLockSystem;
 294 |         objective {
 295 |             verify credentialProtection;
 296 |         }
 297 |     }
 298 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

