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
[ERROR syntax] line 291:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 74:33: Couldn't resolve reference to Type 'TimeValue'.
[ERROR unresolved_reference] line 74:48: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 90:41: Couldn't resolve reference to Type 'TimeValue'.
[ERROR unresolved_reference] line 90:57: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 107:33: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 212:63: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 224:75: Couldn't resolve reference to Element 's'.
[ERROR semantic] line 74:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 90:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 107:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
LK-1, LK-2, LK-3, LK-4, LK-5, LK-6, LK-7, LK-8

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartLockModel {
   2 |     import ScalarValues::*;
   3 |     import ISQ::*;
   4 |     import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def NfcFrame;
   8 |     item def BleFrame;
   9 |     item def CredentialPresentation;
  10 |     item def UnlockCommand;
  11 |     item def AccessRights;
  12 |     item def OpenGrant;
  13 |     item def OpenCommand;
  14 |     item def MechanicalRelease;
  15 |     item def PowerFeed;
  16 |     item def AccessEvent;
  17 |     item def AccessRecord;
  18 | 
  19 |     // ---------------- Port definitions ----------------
  20 |     port def NfcPort {
  21 |         inout item nfcFrame : NfcFrame;
  22 |     }
  23 |     port def BlePort {
  24 |         inout item bleFrame : BleFrame;
  25 |     }
  26 |     port def CredentialPort {
  27 |         inout item credentialPresentation : CredentialPresentation;
  28 |         inout item unlockCommand : UnlockCommand;
  29 |     }
  30 |     port def ControlPort {
  31 |         inout item openGrant : OpenGrant;
  32 |     }
  33 |     port def ActuationPort {
  34 |         inout item openCommand : OpenCommand;
  35 |     }
  36 |     port def ReleasePort {
  37 |         inout item mechanicalRelease : MechanicalRelease;
  38 |     }
  39 |     port def PowerPort {
  40 |         inout item powerFeed : PowerFeed;
  41 |     }
  42 |     port def LogPort {
  43 |         inout item accessEvent : AccessEvent;
  44 |         inout item accessRecord : AccessRecord;
  45 |     }
  46 |     port def RightsPort {
  47 |         inout item accessRights : AccessRights;
  48 |     }
  49 |     port def GatewayPort {
  50 |         inout item accessRecord : AccessRecord;
  51 |         inout item accessRights : AccessRights;
  52 |     }
  53 | 
  54 |     // ---------------- Part definitions (internal) ----------------
  55 |     part def NfcReader {
  56 |         inout port nfcLink : NfcPort;
  57 |         out port credentialOut : CredentialPort;
  58 |     }
  59 | 
  60 |     part def BleReceiver {
  61 |         inout port bleLink : BlePort;
  62 |         out port unlockOut : CredentialPort;
  63 |     }
  64 | 
  65 |     part def CredentialVerifier {
  66 |         in port credentialIn : CredentialPort;
  67 |         in port unlockIn : CredentialPort;
  68 |         in port rightsIn : RightsPort;
  69 |         out port grantOut : ControlPort;
  70 |         out port eventOut : LogPort;
  71 |     }
  72 | 
  73 |     part def LockController {
  74 |         attribute relockDelay : TimeValue = 5 [s];
  75 |         in port grantIn : ControlPort;
  76 |         out port openOut : ActuationPort;
  77 |     }
  78 | 
  79 |     part def LockActuator {
  80 |         in port openIn : ActuationPort;
  81 |         in port releaseIn : ReleasePort;
  82 |         in port powerIn : PowerPort;
  83 |     }
  84 | 
  85 |     part def InsideRelease {
  86 |         out port releaseOut : ReleasePort;
  87 |     }
  88 | 
  89 |     part def AccessRightsStore {
  90 |         attribute rightsUpdateLatency : TimeValue = 60 [s];
  91 |         in port rightsIn : RightsPort;
  92 |         out port rightsOut : RightsPort;
  93 |     }
  94 | 
  95 |     part def AccessLogger {
  96 |         in port eventIn : LogPort;
  97 |         out port recordOut : LogPort;
  98 |     }
  99 | 
 100 |     part def GatewayLink {
 101 |         in port recordIn : LogPort;
 102 |         inout port uplinkOut : GatewayPort;
 103 |         out port rightsOut : RightsPort;
 104 |     }
 105 | 
 106 |     part def BatteryPack {
 107 |         attribute openingLife : Integer = 40000;
 108 |         out port powerOut : PowerPort;
 109 |     }
 110 | 
 111 |     // ---------------- Part definitions (external) ----------------
 112 |     part def NfcBadge {
 113 |         inout port radioPort : NfcPort;
 114 |     }
 115 | 
 116 |     part def Smartphone {
 117 |         inout port blePort : BlePort;
 118 |     }
 119 | 
 120 |     part def Gateway {
 121 |         inout port lockPort : GatewayPort;
 122 |         inout port cloudPort : GatewayPort;
 123 |     }
 124 | 
 125 |     part def CloudAccessService {
 126 |         inout port gatewayPort : GatewayPort;
 127 |     }
 128 | 
 129 |     // ---------------- System ----------------
 130 |     part def SmartLockSystem {
 131 |         part nfcReader : NfcReader;
 132 |         part bleReceiver : BleReceiver;
 133 |         part credentialVerifier : CredentialVerifier;
 134 |         part lockController : LockController;
 135 |         part lockActuator : LockActuator;
 136 |         part insideRelease : InsideRelease;
 137 |         part accessRightsStore : AccessRightsStore;
 138 |         part accessLogger : AccessLogger;
 139 |         part gatewayLink : GatewayLink;
 140 |         part batteryPack : BatteryPack;
 141 | 
 142 |         connect nfcReader.credentialOut to credentialVerifier.credentialIn;
 143 |         connect bleReceiver.unlockOut to credentialVerifier.unlockIn;
 144 |         connect credentialVerifier.grantOut to lockController.grantIn;
 145 |         connect lockController.openOut to lockActuator.openIn;
 146 |         connect insideRelease.releaseOut to lockActuator.releaseIn;
 147 |         connect batteryPack.powerOut to lockActuator.powerIn;
 148 |         connect credentialVerifier.eventOut to accessLogger.eventIn;
 149 |         connect accessLogger.recordOut to gatewayLink.recordIn;
 150 |         connect gatewayLink.rightsOut to accessRightsStore.rightsIn;
 151 |         connect accessRightsStore.rightsOut to credentialVerifier.rightsIn;
 152 |     }
 153 | 
 154 |     // ---------------- System context (boundary + allocations) ----------------
 155 |     part def SmartLockContext {
 156 |         part smartLock : SmartLockSystem;
 157 |         part nfcBadge : NfcBadge;
 158 |         part smartphone : Smartphone;
 159 |         part gateway : Gateway;
 160 |         part cloudAccessService : CloudAccessService;
 161 | 
 162 |         connect nfcBadge.radioPort to smartLock.nfcReader.nfcLink;
 163 |         connect smartphone.blePort to smartLock.bleReceiver.bleLink;
 164 |         connect smartLock.gatewayLink.uplinkOut to gateway.lockPort;
 165 |         connect gateway.cloudPort to cloudAccessService.gatewayPort;
 166 | 
 167 |         // LK-1 allocations
 168 |         satisfy LK1_NfcUnlock by smartLock.nfcReader;
 169 |         satisfy LK1_NfcUnlock by smartLock.credentialVerifier;
 170 |         satisfy LK1_NfcUnlock by smartLock.lockActuator;
 171 | 
 172 |         // LK-2 allocations
 173 |         satisfy LK2_BleUnlock by smartLock.bleReceiver;
 174 |         satisfy LK2_BleUnlock by smartLock.credentialVerifier;
 175 |         satisfy LK2_BleUnlock by smartLock.lockActuator;
 176 | 
 177 |         // LK-3 allocation
 178 |         satisfy LK3_RelockDelay by smartLock.lockController;
 179 | 
 180 |         // LK-4 allocations
 181 |         satisfy LK4_AccessRecordUpload by smartLock.accessLogger;
 182 |         satisfy LK4_AccessRecordUpload by smartLock.gatewayLink;
 183 | 
 184 |         // LK-5 allocations
 185 |         satisfy LK5_RightsUpdateLatency by smartLock.accessRightsStore;
 186 |         satisfy LK5_RightsUpdateLatency by smartLock.gatewayLink;
 187 | 
 188 |         // LK-6 allocation
 189 |         satisfy LK6_BatteryOpenings by smartLock.batteryPack;
 190 | 
 191 |         // LK-7 allocation
 192 |         satisfy LK7_InsideOpenWithoutCredential by smartLock.insideRelease;
 193 | 
 194 |         // LK-8 allocation
 195 |         satisfy LK8_CredentialProtection by smartLock.credentialVerifier;
 196 |     }
 197 | 
 198 |     // ---------------- Requirements ----------------
 199 |     requirement <'LK-1'> LK1_NfcUnlock {
 200 |         doc /* LK-1: The lock shall open when an authorised NFC badge is presented. */
 201 |         subject sut : SmartLockSystem;
 202 |     }
 203 | 
 204 |     requirement <'LK-2'> LK2_BleUnlock {
 205 |         doc /* LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
 206 |         subject sut : SmartLockSystem;
 207 |     }
 208 | 
 209 |     requirement <'LK-3'> LK3_RelockDelay {
 210 |         doc /* LK-3: The lock shall relock automatically 5 seconds after opening. */
 211 |         subject lockController : LockController;
 212 |         require constraint { lockController.relockDelay == 5 [s] }
 213 |     }
 214 | 
 215 |     requirement <'LK-4'> LK4_AccessRecordUpload {
 216 |         doc /* LK-4: The lock shall record every access attempt and upload it via the gateway. */
 217 |         subject sut : SmartLockSystem;
 218 |     }
 219 | 
 220 |     requirement <'LK-5'> LK5_RightsUpdateLatency {
 221 |         doc /* LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
 222 |         subject accessRightsStore : AccessRightsStore;
 223 |         // 1 minute expressed in seconds
 224 |         require constraint { accessRightsStore.rightsUpdateLatency <= 60 [s] }
 225 |     }
 226 | 
 227 |     requirement <'LK-6'> LK6_BatteryOpenings {
 228 |         doc /* LK-6: The battery shall last for at least 40,000 openings. */
 229 |         subject batteryPack : BatteryPack;
 230 |         require constraint { batteryPack.openingLife >= 40000 }
 231 |     }
 232 | 
 233 |     requirement <'LK-7'> LK7_InsideOpenWithoutCredential {
 234 |         doc /* LK-7: The door shall always be openable from the inside without a credential. */
 235 |         subject sut : SmartLockSystem;
 236 |     }
 237 | 
 238 |     requirement <'LK-8'> LK8_CredentialProtection {
 239 |         doc /* LK-8: Credentials shall be protected against cloning and replay attacks. */
 240 |         subject sut : SmartLockSystem;
 241 |     }
 242 | 
 243 |     // ---------------- Verification cases ----------------
 244 |     verification nfcBadgeAuthorisationTest {
 245 |         doc /* Method: test. Present authorised and unauthorised badges at the reader and confirm the lock opens only for authorised badges. */
 246 |         subject sut : SmartLockSystem;
 247 |         objective { verify LK1_NfcUnlock; }
 248 |     }
 249 | 
 250 |     verification bleUnlockCommandTest {
 251 |         doc /* Method: test. Send unlock commands from authorised and unauthorised smartphones over BLE and confirm the lock responds correctly. */
 252 |         subject sut : SmartLockSystem;
 253 |         objective { verify LK2_BleUnlock; }
 254 |     }
 255 | 
 256 |     verification relockDelayMeasurement {
 257 |         doc /* Method: test. Measure the time from opening to automatic relock and confirm it is 5 seconds. */
 258 |         subject sut : SmartLockSystem;
 259 |         objective { verify LK3_RelockDelay; }
 260 |     }
 261 | 
 262 |     verification accessRecordUploadTest {
 263 |         doc /* Method: test. Generate granted and denied attempts and confirm each record appears at the cloud service via the gateway. */
 264 |         subject sut : SmartLockSystem;
 265 |         objective { verify LK4_AccessRecordUpload; }
 266 |     }
 267 | 
 268 |     verification rightsUpdateLatencyTest {
 269 |         doc /* Method: test. Change access rights in the cloud and measure the time until the lock enforces the change; it must be no more than 1 minute. */
 270 |         subject sut : SmartLockSystem;
 271 |         objective { verify LK5_RightsUpdateLatency; }
 272 |     }
 273 | 
 274 |     verification batteryEnduranceTest {
 275 |         doc /* Method: test. Run an accelerated open/close cycle until end of life and confirm at least 40,000 openings, or use an analysis of battery capacity and energy per opening. */
 276 |         subject sut : SmartLockSystem;
 277 |         objective { verify LK6_BatteryOpenings; }
 278 |     }
 279 | 
 280 |     verification insideReleaseDemonstration {
 281 |         doc /* Method: demonstration. Demonstrate opening from the inside with no credential, with the electronics unpowered and with a flat battery. */
 282 |         subject sut : SmartLockSystem;
 283 |         objective { verify LK7_InsideOpenWithoutCredential; }
 284 |     }
 285 | 
 286 |     verification credentialSecurityAnalysis {
 287 |         doc /* Method: analysis. Analyse the credential protocol for cloning and replay resistance, and test replayed and cloned credentials against the verifier. */
 288 |         subject sut : SmartLockSystem;
 289 |         objective { verify LK8_CredentialProtection; }
 290 |     }
 291 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

