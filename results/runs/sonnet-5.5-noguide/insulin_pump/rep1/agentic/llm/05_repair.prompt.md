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
[ERROR syntax] line 343:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 77:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 78:30: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 79:30: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 80:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 81:46: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 92:35: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 93:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 102:37: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 107:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 129:44: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 203:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 209:31: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 215:44: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 221:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 231:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 237:34: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 243:33: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 244:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 250:37: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 77:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 78:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 79:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 80:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 81:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 92:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 93:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 102:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 107:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 129:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 203:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 209:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 215:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 221:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 231:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 237:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 243:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 244:9: An attribute must be typed by attribute definitions.
... and 1 more errors

## Requirement IDs that MUST remain in the model
IP-01, IP-02, IP-03, IP-04, IP-05, IP-06, IP-07, IP-08, IP-09, IP-10, IP-11

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package InsulinPumpModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------- Items ----------
   5 |     item def DeliveryCommand;
   6 |     item def DeliveryFeedback;
   7 |     item def DisplayData;
   8 |     item def BolusRequest;
   9 |     item def AlarmSignal;
  10 |     item def GlucoseReading;
  11 |     item def ReservoirStatus;
  12 |     item def BatteryStatus;
  13 |     item def OcclusionEvent;
  14 |     item def DeliveryPlan;
  15 |     item def DeliveryFaultEvent;
  16 |     item def HaltSignal;
  17 |     item def RemoteCommandFrame;
  18 |     item def AuthenticatedCommand;
  19 |     item def PatientInput;
  20 |     item def PatientOutput;
  21 | 
  22 |     // ---------- Port definitions ----------
  23 |     port def DeliveryCommandPort { out item deliveryCommand : DeliveryCommand; }
  24 |     port def DeliveryFeedbackPort { out item deliveryFeedback : DeliveryFeedback; }
  25 |     port def UiPort {
  26 |         out item displayData : DisplayData;
  27 |         in item bolusRequest : BolusRequest;
  28 |         out item alarmSignal : AlarmSignal;
  29 |     }
  30 |     port def GlucoseDataPort { out item glucoseReading : GlucoseReading; }
  31 |     port def StatusPort {
  32 |         out item reservoirStatus : ReservoirStatus;
  33 |         out item batteryStatus : BatteryStatus;
  34 |         out item occlusionEvent : OcclusionEvent;
  35 |     }
  36 |     port def MonitorPort {
  37 |         out item deliveryPlan : DeliveryPlan;
  38 |         in item deliveryFaultEvent : DeliveryFaultEvent;
  39 |     }
  40 |     port def HaltPort { out item haltSignal : HaltSignal; }
  41 |     port def RemoteCommandPort { out item authenticatedCommand : AuthenticatedCommand; }
  42 |     port def CgmLinkPort { out item glucoseReading : GlucoseReading; }
  43 |     port def RemoteLinkPort { inout item remoteCommandFrame : RemoteCommandFrame; }
  44 |     port def AuthPort {
  45 |         out item remoteCommandFrame : RemoteCommandFrame;
  46 |         in item authenticatedCommand : AuthenticatedCommand;
  47 |     }
  48 |     port def PatientInteractionPort {
  49 |         out item patientInput : PatientInput;
  50 |         in item patientOutput : PatientOutput;
  51 |     }
  52 | 
  53 |     // ---------- Interface definitions ----------
  54 |     interface def DeliveryCommandInterface { end supplier : DeliveryCommandPort; end consumer : ~DeliveryCommandPort; }
  55 |     interface def DeliveryFeedbackInterface { end supplier : DeliveryFeedbackPort; end consumer : ~DeliveryFeedbackPort; }
  56 |     interface def UiInterface { end supplier : UiPort; end consumer : ~UiPort; }
  57 |     interface def GlucoseDataInterface { end supplier : GlucoseDataPort; end consumer : ~GlucoseDataPort; }
  58 |     interface def StatusInterface { end supplier : StatusPort; end consumer : ~StatusPort; }
  59 |     interface def MonitorInterface { end supplier : MonitorPort; end consumer : ~MonitorPort; }
  60 |     interface def HaltInterface { end supplier : HaltPort; end consumer : ~HaltPort; }
  61 |     interface def RemoteCommandInterface { end supplier : RemoteCommandPort; end consumer : ~RemoteCommandPort; }
  62 |     interface def CgmLinkInterface { end supplier : CgmLinkPort; end consumer : ~CgmLinkPort; }
  63 |     interface def RemoteLinkInterface { end supplier : RemoteLinkPort; end consumer : ~RemoteLinkPort; }
  64 |     interface def AuthInterface { end supplier : AuthPort; end consumer : ~AuthPort; }
  65 |     interface def PatientInteractionInterface { end supplier : PatientInteractionPort; end consumer : ~PatientInteractionPort; }
  66 | 
  67 |     // ---------- Part definitions ----------
  68 |     part def PumpController {
  69 |         doc /* Main control software (IEC 62304 class C). */
  70 |         port deliveryCmdPort : DeliveryCommandPort;
  71 |         port uiPort : UiPort;
  72 |         port glucosePort : ~GlucoseDataPort;
  73 |         port statusPort : ~StatusPort;
  74 |         port monitorPort : MonitorPort;
  75 |         port commandPort : ~RemoteCommandPort;
  76 | 
  77 |         attribute basalProfileDuration : Real = 24;      // hour
  78 |         attribute minBolus : Real = 0.05;                // units
  79 |         attribute maxBolus : Real = 25;                  // units
  80 |         attribute suspendThreshold : Real = 70;          // mg/dL
  81 |         attribute depletionWarningLeadTime : Real = 4;   // hour
  82 |     }
  83 | 
  84 |     part def DeliveryMechanism {
  85 |         doc /* Motor, drive and plunger delivering insulin. */
  86 |         port deliveryCmdPort : ~DeliveryCommandPort;
  87 |         port motionPort : DeliveryFeedbackPort;
  88 |         // Dedicated halt port added so the halt connection is type-correct
  89 |         // (architecture assumption: may be introduced in detailed design).
  90 |         port haltPort : ~HaltPort;
  91 | 
  92 |         attribute bolusAccuracy : Real = 5;       // percent
  93 |         attribute accuracyMinBolus : Real = 1;    // unit
  94 |     }
  95 | 
  96 |     part def DeliveryMonitor {
  97 |         doc /* Independent safety monitor limiting single-fault over-delivery. */
  98 |         port feedbackPort : ~DeliveryFeedbackPort;
  99 |         port monitorPort : ~MonitorPort;
 100 |         port haltPort : HaltPort;
 101 | 
 102 |         attribute maxOverDelivery : Real = 0.5;   // units
 103 |     }
 104 | 
 105 |     part def OcclusionDetector {
 106 |         port occlusionOut : StatusPort;
 107 |         attribute maxMissedInsulin : Real = 1;    // unit
 108 |     }
 109 | 
 110 |     part def ReservoirMonitor {
 111 |         port reservoirOut : StatusPort;
 112 |     }
 113 | 
 114 |     part def BatteryMonitor {
 115 |         port batteryOut : StatusPort;
 116 |     }
 117 | 
 118 |     part def UserInterface {
 119 |         port uiPort : ~UiPort;
 120 |         port patientPort : ~PatientInteractionPort;
 121 |     }
 122 | 
 123 |     part def WirelessInterface {
 124 |         port cgmLink : ~CgmLinkPort;
 125 |         port remoteLink : ~RemoteLinkPort;
 126 |         port glucosePort : GlucoseDataPort;
 127 |         port authPort : AuthPort;
 128 | 
 129 |         attribute glucoseReadingInterval : Real = 5;   // minute
 130 |     }
 131 | 
 132 |     part def PairingManager {
 133 |         port authPort : ~AuthPort;
 134 |         port commandPort : RemoteCommandPort;
 135 |     }
 136 | 
 137 |     part def Patient {
 138 |         port patientPort : PatientInteractionPort;
 139 |     }
 140 | 
 141 |     part def Cgm {
 142 |         port cgmLink : CgmLinkPort;
 143 |     }
 144 | 
 145 |     part def PairedDevice {
 146 |         port remoteLink : RemoteLinkPort;
 147 |     }
 148 | 
 149 |     // ---------- System ----------
 150 |     part def InsulinPump {
 151 |         doc /* Wearable insulin infusion pump. Parts patient, cgm and pairedDevice are external actors. */
 152 | 
 153 |         part pumpController : PumpController;
 154 |         part deliveryMechanism : DeliveryMechanism;
 155 |         part deliveryMonitor : DeliveryMonitor;
 156 |         part occlusionDetector : OcclusionDetector;
 157 |         part reservoirMonitor : ReservoirMonitor;
 158 |         part batteryMonitor : BatteryMonitor;
 159 |         part userInterface : UserInterface;
 160 |         part wirelessInterface : WirelessInterface;
 161 |         part pairingManager : PairingManager;
 162 | 
 163 |         // external
 164 |         part patient : Patient;
 165 |         part cgm : Cgm;
 166 |         part pairedDevice : PairedDevice;
 167 | 
 168 |         interface controllerToMechanism : DeliveryCommandInterface
 169 |             connect supplier ::> pumpController.deliveryCmdPort to consumer ::> deliveryMechanism.deliveryCmdPort;
 170 |         interface mechanismToMonitor : DeliveryFeedbackInterface
 171 |             connect supplier ::> deliveryMechanism.motionPort to consumer ::> deliveryMonitor.feedbackPort;
 172 |         interface controllerMonitorLink : MonitorInterface
 173 |             connect supplier ::> pumpController.monitorPort to consumer ::> deliveryMonitor.monitorPort;
 174 |         interface monitorHalt : HaltInterface
 175 |             connect supplier ::> deliveryMonitor.haltPort to consumer ::> deliveryMechanism.haltPort;
 176 |         interface controllerUi : UiInterface
 177 |             connect supplier ::> pumpController.uiPort to consumer ::> userInterface.uiPort;
 178 |         interface wirelessToController : GlucoseDataInterface
 179 |             connect supplier ::> wirelessInterface.glucosePort to consumer ::> pumpController.glucosePort;
 180 |         interface occlusionToController : StatusInterface
 181 |             connect supplier ::> occlusionDetector.occlusionOut to consumer ::> pumpController.statusPort;
 182 |         interface reservoirToController : StatusInterface
 183 |             connect supplier ::> reservoirMonitor.reservoirOut to consumer ::> pumpController.statusPort;
 184 |         interface batteryToController : StatusInterface
 185 |             connect supplier ::> batteryMonitor.batteryOut to consumer ::> pumpController.statusPort;
 186 |         interface wirelessToPairing : AuthInterface
 187 |             connect supplier ::> wirelessInterface.authPort to consumer ::> pairingManager.authPort;
 188 |         interface pairingToController : RemoteCommandInterface
 189 |             connect supplier ::> pairingManager.commandPort to consumer ::> pumpController.commandPort;
 190 |         interface cgmToWireless : CgmLinkInterface
 191 |             connect supplier ::> cgm.cgmLink to consumer ::> wirelessInterface.cgmLink;
 192 |         interface pairedDeviceToWireless : RemoteLinkInterface
 193 |             connect supplier ::> pairedDevice.remoteLink to consumer ::> wirelessInterface.remoteLink;
 194 |         interface patientToUi : PatientInteractionInterface
 195 |             connect supplier ::> patient.patientPort to consumer ::> userInterface.patientPort;
 196 |     }
 197 | 
 198 |     part insulinPump : InsulinPump;
 199 | 
 200 |     // ---------- Requirements ----------
 201 |     requirement <'IP-01'> basalProfile {
 202 |         doc /* The pump shall deliver basal insulin according to a programmable 24-hour profile. */
 203 |         attribute basalProfileDuration : Real;   // hour
 204 |         require constraint { basalProfileDuration == 24 }
 205 |     }
 206 | 
 207 |     requirement <'IP-02'> bolusRange {
 208 |         doc /* The patient shall be able to request a bolus dose between 0.05 and 25 units. */
 209 |         attribute bolusDose : Real;   // units
 210 |         require constraint { bolusDose >= 0.05 and bolusDose <= 25 }
 211 |     }
 212 | 
 213 |     requirement <'IP-03'> glucoseReadingReception {
 214 |         doc /* The pump shall receive glucose readings from the CGM every 5 minutes. */
 215 |         attribute glucoseReadingInterval : Real;   // minute
 216 |         require constraint { glucoseReadingInterval == 5 }
 217 |     }
 218 | 
 219 |     requirement <'IP-04'> lowGlucoseSuspend {
 220 |         doc /* The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL. */
 221 |         attribute suspendThreshold : Real;   // mg/dL
 222 |         require constraint { suspendThreshold == 70 }
 223 |     }
 224 | 
 225 |     requirement <'IP-05'> statusDisplay {
 226 |         doc /* The pump shall display the remaining insulin, the battery status and the last bolus. */
 227 |     }
 228 | 
 229 |     requirement <'IP-06'> occlusionAlarm {
 230 |         doc /* The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed. */
 231 |         attribute missedInsulinAtAlarm : Real;   // unit
 232 |         require constraint { missedInsulinAtAlarm <= 1 }
 233 |     }
 234 | 
 235 |     requirement <'IP-07'> singleFaultOverdelivery {
 236 |         doc /* A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount. */
 237 |         attribute overDelivery : Real;   // units
 238 |         require constraint { overDelivery <= 0.5 }
 239 |     }
 240 | 
 241 |     requirement <'IP-08'> bolusAccuracy {
 242 |         doc /* Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more. */
 243 |         attribute bolusVolume : Real;          // unit
 244 |         attribute accuracyDeviation : Real;    // percent, absolute deviation
 245 |         require constraint { bolusVolume >= 1 implies accuracyDeviation <= 5 }
 246 |     }
 247 | 
 248 |     requirement <'IP-09'> depletionWarning {
 249 |         doc /* The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted. */
 250 |         attribute warningLeadTime : Real;   // hour
 251 |         require constraint { warningLeadTime >= 4 }
 252 |     }
 253 | 
 254 |     requirement <'IP-10'> pairedDevicesOnly {
 255 |         doc /* Only paired devices shall be able to send commands to the pump. */
 256 |     }
 257 | 
 258 |     requirement <'IP-11'> softwareProcess {
 259 |         doc /* The pump software shall be developed according to IEC 62304 class C. */
 260 |     }
 261 | 
 262 |     // ---------- Allocations ----------
 263 |     satisfy basalProfile by insulinPump.pumpController;
 264 |     satisfy bolusRange by insulinPump.pumpController;
 265 |     satisfy glucoseReadingReception by insulinPump.wirelessInterface;
 266 |     satisfy lowGlucoseSuspend by insulinPump.pumpController;
 267 |     satisfy statusDisplay by insulinPump.userInterface;
 268 |     satisfy occlusionAlarm by insulinPump.occlusionDetector;
 269 |     satisfy singleFaultOverdelivery by insulinPump.deliveryMonitor;
 270 |     satisfy bolusAccuracy by insulinPump.deliveryMechanism;
 271 |     satisfy depletionWarning by insulinPump.pumpController;
 272 |     satisfy pairedDevicesOnly by insulinPump.pairingManager;
 273 |     satisfy softwareProcess by insulinPump.pumpController;
 274 |     satisfy softwareProcess by insulinPump.deliveryMonitor;
 275 |     satisfy softwareProcess by insulinPump.pairingManager;
 276 | 
 277 |     // ---------- Verification cases ----------
 278 |     verification basalProfileTest {
 279 |         doc /* Method: test. Program a 24-hour profile and verify delivered rates across the full 24 hours. */
 280 |         subject pumpUnderTest : InsulinPump;
 281 |         objective { verify basalProfile; }
 282 |     }
 283 | 
 284 |     verification bolusRangeTest {
 285 |         doc /* Method: test. Request boluses at 0.05 and 25 units and just outside the range; verify acceptance and rejection. */
 286 |         subject pumpUnderTest : InsulinPump;
 287 |         objective { verify bolusRange; }
 288 |     }
 289 | 
 290 |     verification cgmReceptionTest {
 291 |         doc /* Method: test. Feed simulated CGM readings and verify reception every 5 minutes. */
 292 |         subject pumpUnderTest : InsulinPump;
 293 |         objective { verify glucoseReadingReception; }
 294 |     }
 295 | 
 296 |     verification lowGlucoseSuspendTest {
 297 |         doc /* Method: test. Inject glucose values around 70 mg/dL and verify basal suspension below the threshold. */
 298 |         subject pumpUnderTest : InsulinPump;
 299 |         objective { verify lowGlucoseSuspend; }
 300 |     }
 301 | 
 302 |     verification displayInspection {
 303 |         doc /* Method: demonstration. Demonstrate display of remaining insulin, battery status and last bolus. */
 304 |         subject pumpUnderTest : InsulinPump;
 305 |         objective { verify statusDisplay; }
 306 |     }
 307 | 
 308 |     verification occlusionTest {
 309 |         doc /* Method: test. Create an occlusion at various rates and measure undelivered insulin at alarm time (<= 1 unit). */
 310 |         subject pumpUnderTest : InsulinPump;
 311 |         objective { verify occlusionAlarm; }
 312 |     }
 313 | 
 314 |     verification singleFaultOverdeliveryAnalysis {
 315 |         doc /* Method: analysis. FMEA/FTA plus fault injection testing to show over-delivery <= 0.5 units for any single fault. */
 316 |         subject pumpUnderTest : InsulinPump;
 317 |         objective { verify singleFaultOverdelivery; }
 318 |     }
 319 | 
 320 |     verification bolusAccuracyTest {
 321 |         doc /* Method: test. Gravimetric measurement of bolus volumes of 1 unit or more; verify within ±5 %. */
 322 |         subject pumpUnderTest : InsulinPump;
 323 |         objective { verify bolusAccuracy; }
 324 |     }
 325 | 
 326 |     verification depletionWarningTest {
 327 |         doc /* Method: test. Simulate battery and reservoir drain and verify the warning is raised at least 4 hours before depletion. */
 328 |         subject pumpUnderTest : InsulinPump;
 329 |         objective { verify depletionWarning; }
 330 |     }
 331 | 
 332 |     verification pairingSecurityTest {
 333 |         doc /* Method: test. Send commands from paired and unpaired devices; verify only paired ones are executed. */
 334 |         subject pumpUnderTest : InsulinPump;
 335 |         objective { verify pairedDevicesOnly; }
 336 |     }
 337 | 
 338 |     verification softwareProcessAudit {
 339 |         doc /* Method: inspection. Audit lifecycle documentation, risk management and verification records against IEC 62304 class C. */
 340 |         subject pumpUnderTest : InsulinPump;
 341 |         objective { verify softwareProcess; }
 342 |     }
 343 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

