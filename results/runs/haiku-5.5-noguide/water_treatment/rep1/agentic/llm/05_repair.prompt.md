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
[ERROR syntax] line 131:30: missing 'to' at 'from'
[ERROR syntax] line 131:35: no viable alternative at input 'waterFlowMeter'
[ERROR syntax] line 131:49: no viable alternative at input '.'
[ERROR syntax] line 131:58: no viable alternative at input 'to'
[ERROR syntax] line 131:77: no viable alternative at input '.'
[ERROR syntax] line 132:34: missing 'to' at 'from'
[ERROR syntax] line 132:39: no viable alternative at input 'chlorineAnalyser'
[ERROR syntax] line 132:55: no viable alternative at input '.'
[ERROR syntax] line 132:68: no viable alternative at input 'to'
[ERROR syntax] line 132:87: no viable alternative at input '.'
[ERROR syntax] line 133:33: missing 'to' at 'from'
[ERROR syntax] line 133:38: no viable alternative at input 'chlorineAnalyser'
[ERROR syntax] line 133:54: no viable alternative at input '.'
[ERROR syntax] line 133:67: no viable alternative at input 'to'
[ERROR syntax] line 133:82: no viable alternative at input '.'
[ERROR syntax] line 134:33: missing 'to' at 'from'
[ERROR syntax] line 134:38: no viable alternative at input 'chlorineAnalyser'
[ERROR syntax] line 134:54: no viable alternative at input '.'
[ERROR syntax] line 134:67: no viable alternative at input 'to'
[ERROR syntax] line 134:82: no viable alternative at input '.'
[ERROR syntax] line 135:35: missing 'to' at 'from'
[ERROR syntax] line 135:40: no viable alternative at input 'chlorineAnalyser'
[ERROR syntax] line 135:56: no viable alternative at input '.'
[ERROR syntax] line 135:69: no viable alternative at input 'to'
[ERROR syntax] line 135:91: no viable alternative at input '.'
[ERROR syntax] line 136:30: missing 'to' at 'from'
[ERROR syntax] line 136:35: no viable alternative at input 'tankLevelSensor'
[ERROR syntax] line 136:50: no viable alternative at input '.'
[ERROR syntax] line 136:60: no viable alternative at input 'to'
[ERROR syntax] line 136:75: no viable alternative at input '.'
[ERROR syntax] line 137:28: missing 'to' at 'from'
[ERROR syntax] line 137:33: no viable alternative at input 'dosingController'
[ERROR syntax] line 137:49: no viable alternative at input '.'
[ERROR syntax] line 137:58: no viable alternative at input 'to'
[ERROR syntax] line 137:77: no viable alternative at input '.'
[ERROR syntax] line 138:30: missing 'to' at 'from'
[ERROR syntax] line 138:35: no viable alternative at input 'alarmMonitor'
[ERROR syntax] line 138:47: no viable alternative at input '.'
[ERROR syntax] line 138:57: no viable alternative at input 'to'
[ERROR syntax] line 138:72: no viable alternative at input '.'
... and 68 more errors

## Requirement IDs that MUST remain in the model
WT-1, WT-2, WT-3, WT-4, WT-5, WT-6, WT-7, WT-8, WT-9, WT-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ChlorinationControlSystemModel {
   2 | 
   3 |     private import ScalarValues::*;
   4 | 
   5 |     // ---------- Items ----------
   6 |     item def WaterFlowValue;
   7 |     item def ChlorineValue;
   8 |     item def TankLevelValue;
   9 |     item def DoseCommand;
  10 |     item def ModeCommand;
  11 |     item def AlarmEvent;
  12 |     item def OperatorInput;
  13 |     item def ScadaTelemetry;
  14 |     item def RemoteSession;
  15 |     item def AccessSession;
  16 | 
  17 |     attribute def DurationValue :> Real;
  18 | 
  19 |     // ---------- Port definitions ----------
  20 |     port def FlowSignalPort { item flowValue : WaterFlowValue; }
  21 |     port def ChlorineSignalPort { item chlorineValue : ChlorineValue; }
  22 |     port def TankLevelSignalPort { item tankLevelValue : TankLevelValue; }
  23 |     port def DoseCommandPort { item doseCommand : DoseCommand; }
  24 |     port def ModeSelectPort { item modeCommand : ModeCommand; }
  25 |     port def AlarmPort { item alarmEvent : AlarmEvent; }
  26 |     port def ScadaLinkPort { item scadaTelemetry : ScadaTelemetry; }
  27 |     port def OperatorInterfacePort { item operatorInput : OperatorInput; }
  28 |     port def RemoteAccessPort { item remoteSession : RemoteSession; }
  29 |     port def ControllerAccessPort { item accessSession : AccessSession; }
  30 | 
  31 |     // ---------- System-internal part definitions ----------
  32 |     part def DosingController {
  33 |         attribute residualSetpoint : Real = 0.3;      // mg/L
  34 |         attribute zeroFlowThreshold : Real = 0;       // m3/h
  35 | 
  36 |         in port flowIn : FlowSignalPort;
  37 |         in port residualIn : ChlorineSignalPort;
  38 |         out port doseOut : DoseCommandPort;
  39 |         in port modeIn : ModeSelectPort;
  40 |         inout port accessIn : ControllerAccessPort;
  41 |     }
  42 | 
  43 |     part def ChlorineAnalyser {
  44 |         attribute measurementAccuracy : Real = 0.02;  // +/- mg/L
  45 | 
  46 |         out port residualOut : ChlorineSignalPort;
  47 |     }
  48 | 
  49 |     part def AlarmMonitor {
  50 |         attribute lowerAlarmLimit : Real = 0.1;       // mg/L
  51 |         attribute upperAlarmLimit : Real = 0.6;       // mg/L
  52 |         attribute alarmDelay : DurationValue = 5;     // min
  53 |         attribute tankLevelWarningLimit : Real = 15;  // %
  54 | 
  55 |         in port residualIn : ChlorineSignalPort;
  56 |         in port levelIn : TankLevelSignalPort;
  57 |         out port alarmOut : AlarmPort;
  58 |     }
  59 | 
  60 |     part def LocalHmi {
  61 |         out port modeOut : ModeSelectPort;
  62 |         in port alarmIn : AlarmPort;
  63 |         inout port operatorLink : OperatorInterfacePort;
  64 |     }
  65 | 
  66 |     part def ScadaGateway {
  67 |         in port valueIn : ChlorineSignalPort;
  68 |         in port alarmIn : AlarmPort;
  69 |         inout port scadaLink : ScadaLinkPort;
  70 |     }
  71 | 
  72 |     part def RemoteAccessGuard {
  73 |         attribute securityLevel : Integer = 2;        // IEC 62443 SL
  74 | 
  75 |         inout port remoteLink : RemoteAccessPort;
  76 |         inout port controllerLink : ControllerAccessPort;
  77 |     }
  78 | 
  79 |     part def ChlorineRecordStore {
  80 |         attribute retentionPeriod : Integer = 3;      // years
  81 | 
  82 |         in port recordIn : ChlorineSignalPort;
  83 |     }
  84 | 
  85 |     // ---------- External part definitions ----------
  86 |     part def WaterFlowMeter {
  87 |         out port flowOut : FlowSignalPort;
  88 |     }
  89 | 
  90 |     part def HypochloriteTankLevelSensor {
  91 |         out port levelOut : TankLevelSignalPort;
  92 |     }
  93 | 
  94 |     part def HypochloritePump {
  95 |         in port doseIn : DoseCommandPort;
  96 |     }
  97 | 
  98 |     part def UtilityScadaSystem {
  99 |         inout port scadaLink : ScadaLinkPort;
 100 |     }
 101 | 
 102 |     part def Operator {
 103 |         inout port operatorLink : OperatorInterfacePort;
 104 |     }
 105 | 
 106 |     part def RemoteEngineer {
 107 |         inout port remoteLink : RemoteAccessPort;
 108 |     }
 109 | 
 110 |     // ---------- System ----------
 111 |     part def ChlorinationControlSystem {
 112 | 
 113 |         // Internal parts (inside the system boundary)
 114 |         part dosingController : DosingController;
 115 |         part chlorineAnalyser : ChlorineAnalyser;
 116 |         part alarmMonitor : AlarmMonitor;
 117 |         part localHmi : LocalHmi;
 118 |         part scadaGateway : ScadaGateway;
 119 |         part remoteAccessGuard : RemoteAccessGuard;
 120 |         part chlorineRecordStore : ChlorineRecordStore;
 121 | 
 122 |         // External parts (outside the system boundary)
 123 |         ref part waterFlowMeter : WaterFlowMeter;
 124 |         ref part tankLevelSensor : HypochloriteTankLevelSensor;
 125 |         ref part hypochloritePump : HypochloritePump;
 126 |         ref part utilityScadaSystem : UtilityScadaSystem;
 127 |         ref part operator : Operator;
 128 |         ref part remoteEngineer : RemoteEngineer;
 129 | 
 130 |         // Connections
 131 |         connect flowToDosing from waterFlowMeter.flowOut to dosingController.flowIn;
 132 |         connect residualToDosing from chlorineAnalyser.residualOut to dosingController.residualIn;
 133 |         connect residualToAlarm from chlorineAnalyser.residualOut to alarmMonitor.residualIn;
 134 |         connect residualToScada from chlorineAnalyser.residualOut to scadaGateway.valueIn;
 135 |         connect residualToRecords from chlorineAnalyser.residualOut to chlorineRecordStore.recordIn;
 136 |         connect levelToAlarm from tankLevelSensor.levelOut to alarmMonitor.levelIn;
 137 |         connect doseToPump from dosingController.doseOut to hypochloritePump.doseIn;
 138 |         connect alarmToScada from alarmMonitor.alarmOut to scadaGateway.alarmIn;
 139 |         connect alarmToHmi from alarmMonitor.alarmOut to localHmi.alarmIn;
 140 |         connect modeToDosing from localHmi.modeOut to dosingController.modeIn;
 141 |         connect scadaLinkConn from scadaGateway.scadaLink to utilityScadaSystem.scadaLink;
 142 |         connect remoteToGuard from remoteEngineer.remoteLink to remoteAccessGuard.remoteLink;
 143 |         connect guardToController from remoteAccessGuard.controllerLink to dosingController.accessIn;
 144 |         connect operatorToHmi from operator.operatorLink to localHmi.operatorLink;
 145 |     }
 146 | 
 147 |     part chlorinationControlSystem : ChlorinationControlSystem;
 148 | 
 149 |     // ---------- Requirements ----------
 150 |     requirement <'WT-1'> WT1_ProportionalDosing {
 151 |         doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
 152 |     }
 153 | 
 154 |     requirement <'WT-2'> WT2_ResidualSetpointControl {
 155 |         doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
 156 |         subject sut : ChlorinationControlSystem;
 157 |         require constraint { sut.dosingController.residualSetpoint == 0.3 }
 158 |     }
 159 | 
 160 |     requirement <'WT-3'> WT3_ResidualAlarm {
 161 |         doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
 162 |         subject sut : ChlorinationControlSystem;
 163 |         require constraint {
 164 |             sut.alarmMonitor.lowerAlarmLimit == 0.1 and
 165 |             sut.alarmMonitor.upperAlarmLimit == 0.6 and
 166 |             sut.alarmMonitor.alarmDelay == 5
 167 |         }
 168 |     }
 169 | 
 170 |     requirement <'WT-4'> WT4_TankLevelWarning {
 171 |         doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
 172 |         subject sut : ChlorinationControlSystem;
 173 |         require constraint { sut.alarmMonitor.tankLevelWarningLimit == 15 }
 174 |     }
 175 | 
 176 |     requirement <'WT-5'> WT5_ScadaTransmission {
 177 |         doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
 178 |     }
 179 | 
 180 |     requirement <'WT-6'> WT6_ModeSwitching {
 181 |         doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
 182 |     }
 183 | 
 184 |     requirement <'WT-7'> WT7_ZeroFlowStop {
 185 |         doc /* Dosing shall stop automatically when the water flow is zero. */
 186 |         subject sut : ChlorinationControlSystem;
 187 |         require constraint { sut.dosingController.zeroFlowThreshold == 0 }
 188 |     }
 189 | 
 190 |     requirement <'WT-8'> WT8_AnalyserAccuracy {
 191 |         doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
 192 |         subject sut : ChlorinationControlSystem;
 193 |         require constraint { sut.chlorineAnalyser.measurementAccuracy == 0.02 }
 194 |     }
 195 | 
 196 |     requirement <'WT-9'> WT9_RemoteAccessSecurity {
 197 |         doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
 198 |         subject sut : ChlorinationControlSystem;
 199 |         require constraint { sut.remoteAccessGuard.securityLevel == 2 }
 200 |     }
 201 | 
 202 |     requirement <'WT-10'> WT10_RecordRetention {
 203 |         doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
 204 |         subject sut : ChlorinationControlSystem;
 205 |         require constraint { sut.chlorineRecordStore.retentionPeriod >= 3 }
 206 |     }
 207 | 
 208 |     // ---------- Satisfy (allocations) ----------
 209 |     satisfy WT1_ProportionalDosing by chlorinationControlSystem.dosingController;
 210 |     satisfy WT2_ResidualSetpointControl by chlorinationControlSystem.dosingController;
 211 |     satisfy WT3_ResidualAlarm by chlorinationControlSystem.alarmMonitor;
 212 |     satisfy WT4_TankLevelWarning by chlorinationControlSystem.alarmMonitor;
 213 |     satisfy WT5_ScadaTransmission by chlorinationControlSystem.scadaGateway;
 214 |     satisfy WT6_ModeSwitching by chlorinationControlSystem.localHmi;
 215 |     satisfy WT7_ZeroFlowStop by chlorinationControlSystem.dosingController;
 216 |     satisfy WT8_AnalyserAccuracy by chlorinationControlSystem.chlorineAnalyser;
 217 |     satisfy WT9_RemoteAccessSecurity by chlorinationControlSystem.remoteAccessGuard;
 218 |     satisfy WT10_RecordRetention by chlorinationControlSystem.chlorineRecordStore;
 219 | 
 220 |     // ---------- Verification cases ----------
 221 |     verification verifyProportionalDosing {
 222 |         doc /* Method: test. Step the simulated flow over its range and confirm the dose command tracks flow proportionally. */
 223 |         subject sut : ChlorinationControlSystem;
 224 |         objective { verify WT1_ProportionalDosing; }
 225 |     }
 226 | 
 227 |     verification verifyResidualSetpointControl {
 228 |         doc /* Method: test. Run closed-loop tests with a simulated chlorine demand and confirm the outlet residual converges to 0.3 mg/L. */
 229 |         subject sut : ChlorinationControlSystem;
 230 |         objective { verify WT2_ResidualSetpointControl; }
 231 |     }
 232 | 
 233 |     verification verifyResidualAlarm {
 234 |         doc /* Method: test. Inject residual values below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes and confirm alarm activation only beyond 5 minutes. */
 235 |         subject sut : ChlorinationControlSystem;
 236 |         objective { verify WT3_ResidualAlarm; }
 237 |     }
 238 | 
 239 |     verification verifyTankLevelWarning {
 240 |         doc /* Method: test. Lower the simulated tank level through 15 % and confirm the operator warning is raised. */
 241 |         subject sut : ChlorinationControlSystem;
 242 |         objective { verify WT4_TankLevelWarning; }
 243 |     }
 244 | 
 245 |     verification verifyScadaTransmission {
 246 |         doc /* Method: demonstration. Connect to a SCADA test client and observe received values and alarms during simulated events. */
 247 |         subject sut : ChlorinationControlSystem;
 248 |         objective { verify WT5_ScadaTransmission; }
 249 |     }
 250 | 
 251 |     verification verifyModeSwitching {
 252 |         doc /* Method: demonstration. Operate the local HMI to switch between automatic and manual dosing and observe the resulting controller behaviour. */
 253 |         subject sut : ChlorinationControlSystem;
 254 |         objective { verify WT6_ModeSwitching; }
 255 |     }
 256 | 
 257 |     verification verifyZeroFlowStop {
 258 |         doc /* Method: test. Set simulated flow to zero in automatic mode and confirm the dose command is stopped. */
 259 |         subject sut : ChlorinationControlSystem;
 260 |         objective { verify WT7_ZeroFlowStop; }
 261 |     }
 262 | 
 263 |     verification verifyAnalyserAccuracy {
 264 |         doc /* Method: test. Compare analyser readings with certified reference standards across the range and confirm deviation within ±0.02 mg/L. */
 265 |         subject sut : ChlorinationControlSystem;
 266 |         objective { verify WT8_AnalyserAccuracy; }
 267 |     }
 268 | 
 269 |     verification analyseRemoteAccessSecurity {
 270 |         doc /* Method: analysis. Assess the remote access design and its controls against IEC 62443 security level 2 requirements. */
 271 |         subject sut : ChlorinationControlSystem;
 272 |         objective { verify WT9_RemoteAccessSecurity; }
 273 |     }
 274 | 
 275 |     verification inspectRecordRetention {
 276 |         doc /* Method: inspection. Inspect the record store configuration and confirm chlorine records are retained for at least 3 years. */
 277 |         subject sut : ChlorinationControlSystem;
 278 |         objective { verify WT10_RecordRetention; }
 279 |     }
 280 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

