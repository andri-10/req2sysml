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
[ERROR syntax] line 306:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 54:41: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 74:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 75:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 83:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 84:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 85:32: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 86:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 98:37: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 112:35: Couldn't resolve reference to Type 'Integer'.
[ERROR semantic] line 54:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 74:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 75:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 83:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 84:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 85:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 86:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 98:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 112:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
WT-1, WT-2, WT-3, WT-4, WT-5, WT-6, WT-7, WT-8, WT-9, WT-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ChlorineDosingModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------- Items ----------
   5 |     item def FlowValue;
   6 |     item def ChlorineValue;
   7 |     item def TankLevelValue;
   8 |     item def DoseRateCommand;
   9 |     item def ModeSelection;
  10 |     item def ManualDoseRate;
  11 |     item def DosingStatus;
  12 |     item def AlarmEvent;
  13 |     item def ScadaTelemetry;
  14 |     item def RemoteSession;
  15 | 
  16 |     // ---------- Port definitions ----------
  17 |     port def FlowSignalPort { out item flowValue : FlowValue; }
  18 |     port def ChlorineSignalPort { out item chlorineValue : ChlorineValue; }
  19 |     port def LevelSignalPort { out item tankLevelValue : TankLevelValue; }
  20 |     port def PumpCommandPort { out item doseRateCommand : DoseRateCommand; }
  21 |     port def OperatorInterfacePort {
  22 |         out item modeSelection : ModeSelection;
  23 |         out item manualDoseRate : ManualDoseRate;
  24 |     }
  25 |     port def ProcessDataPort {
  26 |         out item flowValue : FlowValue;
  27 |         out item chlorineValue : ChlorineValue;
  28 |         out item dosingStatus : DosingStatus;
  29 |     }
  30 |     port def AlarmPort { out item alarmEvent : AlarmEvent; }
  31 |     port def ScadaLinkPort { out item scadaTelemetry : ScadaTelemetry; }
  32 |     port def RemoteAccessPort { inout item remoteSession : RemoteSession; }
  33 | 
  34 |     // ---------- Interface definitions ----------
  35 |     interface def FlowSignalInterface { end src : FlowSignalPort; end dst : ~FlowSignalPort; }
  36 |     interface def ChlorineSignalInterface { end src : ChlorineSignalPort; end dst : ~ChlorineSignalPort; }
  37 |     interface def LevelSignalInterface { end src : LevelSignalPort; end dst : ~LevelSignalPort; }
  38 |     interface def PumpCommandInterface { end src : PumpCommandPort; end dst : ~PumpCommandPort; }
  39 |     interface def OperatorInterface { end src : OperatorInterfacePort; end dst : ~OperatorInterfacePort; }
  40 |     interface def ProcessDataInterface { end src : ProcessDataPort; end dst : ~ProcessDataPort; }
  41 |     interface def AlarmInterface { end src : AlarmPort; end dst : ~AlarmPort; }
  42 |     interface def ScadaLinkInterface { end src : ScadaLinkPort; end dst : ~ScadaLinkPort; }
  43 |     interface def RemoteAccessInterface { end src : RemoteAccessPort; end dst : ~RemoteAccessPort; }
  44 | 
  45 |     // ---------- Part definitions ----------
  46 |     part def FlowMeter {
  47 |         doc /* Measures the water flow in the treatment line and provides it to the controller. */
  48 |         port flowSignalOut : FlowSignalPort;
  49 |     }
  50 | 
  51 |     part def ChlorineAnalyser {
  52 |         doc /* Measures residual free chlorine at the outlet. */
  53 |         port chlorineSignalOut : ChlorineSignalPort;
  54 |         attribute measurementAccuracy : Real = 0.02;  // mg/L (WT-8)
  55 |     }
  56 | 
  57 |     part def TankLevelSensor {
  58 |         doc /* Measures the fill level of the hypochlorite tank. */
  59 |         port levelSignalOut : LevelSignalPort;
  60 |     }
  61 | 
  62 |     part def DosingPump {
  63 |         doc /* Metering pump that injects hypochlorite at the commanded rate. */
  64 |         port pumpCommandIn : ~PumpCommandPort;
  65 |     }
  66 | 
  67 |     part def DosingController {
  68 |         doc /* PLC implementing flow-proportional dosing, residual trim, zero-flow stop and auto/manual handling. */
  69 |         port flowIn : ~FlowSignalPort;
  70 |         port chlorineIn : ~ChlorineSignalPort;
  71 |         port pumpCommandOut : PumpCommandPort;
  72 |         port modeIn : ~OperatorInterfacePort;
  73 |         port processDataOut : ProcessDataPort;
  74 |         attribute chlorineSetpoint : Real = 0.3;   // mg/L (WT-2)
  75 |         attribute zeroFlowThreshold : Real = 0;    // WT-7
  76 |     }
  77 | 
  78 |     part def AlarmManager {
  79 |         doc /* Evaluates residual chlorine and tank level against limits and issues alarms and warnings. */
  80 |         port chlorineIn : ~ChlorineSignalPort;
  81 |         port levelIn : ~LevelSignalPort;
  82 |         port alarmOut : AlarmPort;
  83 |         attribute lowChlorineLimit : Real = 0.1;   // mg/L (WT-3)
  84 |         attribute highChlorineLimit : Real = 0.6;  // mg/L (WT-3)
  85 |         attribute alarmDelay : Real = 5;           // minutes (WT-3)
  86 |         attribute lowTankLevelLimit : Real = 15;   // percent (WT-4)
  87 |     }
  88 | 
  89 |     part def LocalHmi {
  90 |         doc /* Local operator panel for auto/manual selection and presentation of alarms and warnings. */
  91 |         port operatorCommandOut : OperatorInterfacePort;
  92 |         port alarmIn : ~AlarmPort;
  93 |     }
  94 | 
  95 |     part def DataHistorian {
  96 |         doc /* Stores time-stamped chlorine values for regulatory retention. */
  97 |         port processDataIn : ~ProcessDataPort;
  98 |         attribute retentionPeriod : Real = 3;      // years (WT-10)
  99 |     }
 100 | 
 101 |     part def ScadaGateway {
 102 |         doc /* Forwards measured values and alarms to the utility SCADA. */
 103 |         port processDataIn : ~ProcessDataPort;
 104 |         port alarmIn : ~AlarmPort;
 105 |         port scadaLinkOut : ScadaLinkPort;
 106 |     }
 107 | 
 108 |     part def RemoteAccessGateway {
 109 |         doc /* Secured entry point for remote access to the controller, IEC 62443 SL2. */
 110 |         port remoteLink : ~RemoteAccessPort;
 111 |         port controllerAccessOut : OperatorInterfacePort;
 112 |         attribute securityLevel : Integer = 2;     // WT-9
 113 |     }
 114 | 
 115 |     part def UtilityScada {
 116 |         doc /* External utility SCADA system receiving telemetry and alarms. */
 117 |         port scadaLinkIn : ~ScadaLinkPort;
 118 |     }
 119 | 
 120 |     part def RemoteEngineer {
 121 |         doc /* External remote user accessing the controller. */
 122 |         port remoteLinkOut : RemoteAccessPort;
 123 |     }
 124 | 
 125 |     part def ChlorineDosingSystem {
 126 |         doc /* Local control system dosing sodium hypochlorite into a water treatment line. */
 127 | 
 128 |         part flowMeter : FlowMeter;
 129 |         part chlorineAnalyser : ChlorineAnalyser;
 130 |         part tankLevelSensor : TankLevelSensor;
 131 |         part dosingPump : DosingPump;
 132 |         part dosingController : DosingController;
 133 |         part alarmManager : AlarmManager;
 134 |         part localHmi : LocalHmi;
 135 |         part dataHistorian : DataHistorian;
 136 |         part scadaGateway : ScadaGateway;
 137 |         part remoteAccessGateway : RemoteAccessGateway;
 138 | 
 139 |         interface flowToController : FlowSignalInterface
 140 |             connect src ::> flowMeter.flowSignalOut to dst ::> dosingController.flowIn;
 141 |         interface chlorineToController : ChlorineSignalInterface
 142 |             connect src ::> chlorineAnalyser.chlorineSignalOut to dst ::> dosingController.chlorineIn;
 143 |         interface chlorineToAlarms : ChlorineSignalInterface
 144 |             connect src ::> chlorineAnalyser.chlorineSignalOut to dst ::> alarmManager.chlorineIn;
 145 |         interface levelToAlarms : LevelSignalInterface
 146 |             connect src ::> tankLevelSensor.levelSignalOut to dst ::> alarmManager.levelIn;
 147 |         interface controllerToPump : PumpCommandInterface
 148 |             connect src ::> dosingController.pumpCommandOut to dst ::> dosingPump.pumpCommandIn;
 149 |         interface hmiToController : OperatorInterface
 150 |             connect src ::> localHmi.operatorCommandOut to dst ::> dosingController.modeIn;
 151 |         interface remoteToController : OperatorInterface
 152 |             connect src ::> remoteAccessGateway.controllerAccessOut to dst ::> dosingController.modeIn;
 153 |         interface alarmsToHmi : AlarmInterface
 154 |             connect src ::> alarmManager.alarmOut to dst ::> localHmi.alarmIn;
 155 |         interface alarmsToGateway : AlarmInterface
 156 |             connect src ::> alarmManager.alarmOut to dst ::> scadaGateway.alarmIn;
 157 |         interface dataToGateway : ProcessDataInterface
 158 |             connect src ::> dosingController.processDataOut to dst ::> scadaGateway.processDataIn;
 159 |         interface dataToHistorian : ProcessDataInterface
 160 |             connect src ::> dosingController.processDataOut to dst ::> dataHistorian.processDataIn;
 161 |     }
 162 | 
 163 |     // ---------- System and external actors ----------
 164 |     part chlorineDosingSystem : ChlorineDosingSystem;
 165 |     part utilityScada : UtilityScada;
 166 |     part remoteEngineer : RemoteEngineer;
 167 | 
 168 |     interface gatewayToScada : ScadaLinkInterface
 169 |         connect src ::> chlorineDosingSystem.scadaGateway.scadaLinkOut to dst ::> utilityScada.scadaLinkIn;
 170 |     interface remoteSessionLink : RemoteAccessInterface
 171 |         connect src ::> remoteEngineer.remoteLinkOut to dst ::> chlorineDosingSystem.remoteAccessGateway.remoteLink;
 172 | 
 173 |     // ---------- Requirements ----------
 174 |     requirement <'WT-1'> flowProportionalDosing {
 175 |         doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
 176 |     }
 177 | 
 178 |     requirement <'WT-2'> residualChlorineControl {
 179 |         doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
 180 |         subject controller : DosingController;
 181 |         require constraint { controller.chlorineSetpoint == 0.3 }
 182 |     }
 183 | 
 184 |     requirement <'WT-3'> residualChlorineAlarm {
 185 |         doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
 186 |         subject alarms : AlarmManager;
 187 |         require constraint { alarms.lowChlorineLimit == 0.1 }
 188 |         require constraint { alarms.highChlorineLimit == 0.6 }
 189 |         require constraint { alarms.alarmDelay == 5 }
 190 |     }
 191 | 
 192 |     requirement <'WT-4'> tankLowLevelWarning {
 193 |         doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
 194 |         subject alarms : AlarmManager;
 195 |         require constraint { alarms.lowTankLevelLimit == 15 }
 196 |     }
 197 | 
 198 |     requirement <'WT-5'> scadaTransmission {
 199 |         doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
 200 |     }
 201 | 
 202 |     requirement <'WT-6'> autoManualSwitch {
 203 |         doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
 204 |     }
 205 | 
 206 |     requirement <'WT-7'> zeroFlowDosingStop {
 207 |         doc /* Dosing shall stop automatically when the water flow is zero. */
 208 |         subject controller : DosingController;
 209 |         require constraint { controller.zeroFlowThreshold == 0 }
 210 |     }
 211 | 
 212 |     requirement <'WT-8'> analyserAccuracy {
 213 |         doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
 214 |         subject analyser : ChlorineAnalyser;
 215 |         require constraint { analyser.measurementAccuracy <= 0.02 }
 216 |     }
 217 | 
 218 |     requirement <'WT-9'> remoteAccessSecurity {
 219 |         doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
 220 |         subject gateway : RemoteAccessGateway;
 221 |         require constraint { gateway.securityLevel == 2 }
 222 |     }
 223 | 
 224 |     requirement <'WT-10'> chlorineRecordRetention {
 225 |         doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
 226 |         subject historian : DataHistorian;
 227 |         require constraint { historian.retentionPeriod >= 3 }
 228 |     }
 229 | 
 230 |     // ---------- Allocations ----------
 231 |     satisfy flowProportionalDosing by chlorineDosingSystem.dosingController;
 232 |     satisfy flowProportionalDosing by chlorineDosingSystem.flowMeter;
 233 |     satisfy flowProportionalDosing by chlorineDosingSystem.dosingPump;
 234 |     satisfy residualChlorineControl by chlorineDosingSystem.dosingController;
 235 |     satisfy residualChlorineAlarm by chlorineDosingSystem.alarmManager;
 236 |     satisfy tankLowLevelWarning by chlorineDosingSystem.alarmManager;
 237 |     satisfy tankLowLevelWarning by chlorineDosingSystem.tankLevelSensor;
 238 |     satisfy scadaTransmission by chlorineDosingSystem.scadaGateway;
 239 |     satisfy autoManualSwitch by chlorineDosingSystem.localHmi;
 240 |     satisfy autoManualSwitch by chlorineDosingSystem.dosingController;
 241 |     satisfy zeroFlowDosingStop by chlorineDosingSystem.dosingController;
 242 |     satisfy analyserAccuracy by chlorineDosingSystem.chlorineAnalyser;
 243 |     satisfy remoteAccessSecurity by chlorineDosingSystem.remoteAccessGateway;
 244 |     satisfy chlorineRecordRetention by chlorineDosingSystem.dataHistorian;
 245 | 
 246 |     // ---------- Verification ----------
 247 |     verification def VerifyFlowProportionalDosing {
 248 |         doc /* Method: test. Step the simulated flow and check the pump command scales proportionally. */
 249 |         subject sut : ChlorineDosingSystem;
 250 |         objective { verify flowProportionalDosing; }
 251 |     }
 252 | 
 253 |     verification def VerifyResidualTrim {
 254 |         doc /* Method: test. Disturb the process and confirm residual settles at 0.3 mg/L. */
 255 |         subject sut : ChlorineDosingSystem;
 256 |         objective { verify residualChlorineControl; }
 257 |     }
 258 | 
 259 |     verification def VerifyChlorineAlarms {
 260 |         doc /* Method: test. Inject values below 0.1 and above 0.6 mg/L; confirm alarm only after more than 5 minutes. */
 261 |         subject sut : ChlorineDosingSystem;
 262 |         objective { verify residualChlorineAlarm; }
 263 |     }
 264 | 
 265 |     verification def VerifyTankLowWarning {
 266 |         doc /* Method: test. Simulate tank level crossing 15 % and confirm the operator warning. */
 267 |         subject sut : ChlorineDosingSystem;
 268 |         objective { verify tankLowLevelWarning; }
 269 |     }
 270 | 
 271 |     verification def VerifyScadaTransmission {
 272 |         doc /* Method: test. Confirm values and alarms arrive at a SCADA test endpoint. */
 273 |         subject sut : ChlorineDosingSystem;
 274 |         objective { verify scadaTransmission; }
 275 |     }
 276 | 
 277 |     verification def VerifyModeSwitch {
 278 |         doc /* Method: demonstration. Operator switches between automatic and manual on the local HMI and dosing follows. */
 279 |         subject sut : ChlorineDosingSystem;
 280 |         objective { verify autoManualSwitch; }
 281 |     }
 282 | 
 283 |     verification def VerifyZeroFlowStop {
 284 |         doc /* Method: test. Set flow to zero in auto mode and confirm dosing stops. */
 285 |         subject sut : ChlorineDosingSystem;
 286 |         objective { verify zeroFlowDosingStop; }
 287 |     }
 288 | 
 289 |     verification def VerifyAnalyserAccuracy {
 290 |         doc /* Method: test. Calibrate against reference standards and confirm error within ±0.02 mg/L. */
 291 |         subject sut : ChlorineDosingSystem;
 292 |         objective { verify analyserAccuracy; }
 293 |     }
 294 | 
 295 |     verification def VerifyRemoteAccessSecurity {
 296 |         doc /* Method: analysis. Assess the remote access path against IEC 62443-3-3 SL2, supported by penetration testing. */
 297 |         subject sut : ChlorineDosingSystem;
 298 |         objective { verify remoteAccessSecurity; }
 299 |     }
 300 | 
 301 |     verification def VerifyRecordRetention {
 302 |         doc /* Method: inspection. Inspect historian configuration and storage sizing for at least 3 years of retention. */
 303 |         subject sut : ChlorineDosingSystem;
 304 |         objective { verify chlorineRecordRetention; }
 305 |     }
 306 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

