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
[ERROR syntax] line 315:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 67:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 83:44: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 103:32: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 104:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 116:35: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 121:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 122:36: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 67:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 83:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 103:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 104:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 116:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 121:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 122:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
EVC-001, EVC-002, EVC-003, EVC-004, EVC-005, EVC-006, EVC-007, EVC-008, EVC-009, EVC-010, EVC-011, EVC-012, EVC-013

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package DcChargingStationModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ===== Items =====
   5 |     item def AuthRequest;
   6 |     item def StopCommand;
   7 |     item def RemoteStartCommand;
   8 |     item def SessionEvent;
   9 |     item def MeterValue;
  10 |     item def ChargeParameters;
  11 |     item def VehicleStatus;
  12 |     item def PowerSetpoint;
  13 |     item def ContactorCommand;
  14 |     item def DisplayContent;
  15 |     item def FaultSignal;
  16 |     item def OcppMessage;
  17 |     item def Iso15118Message;
  18 |     item def DcPower;
  19 | 
  20 |     // ===== Port definitions =====
  21 |     port def AuthPort { out item authRequest : AuthRequest; }
  22 |     port def StopCommandPort { out item stopCommand : StopCommand; }
  23 |     port def SessionDataPort {
  24 |         inout item remoteStartCommand : RemoteStartCommand;
  25 |         inout item sessionEvent : SessionEvent;
  26 |         inout item meterValue : MeterValue;
  27 |     }
  28 |     port def ChargeParamPort {
  29 |         inout item chargeParameters : ChargeParameters;
  30 |         inout item vehicleStatus : VehicleStatus;
  31 |     }
  32 |     port def PowerControlPort {
  33 |         out item powerSetpoint : PowerSetpoint;
  34 |         out item contactorCommand : ContactorCommand;
  35 |     }
  36 |     port def MeterDataPort { out item meterValue : MeterValue; }
  37 |     port def DisplayDataPort { out item displayContent : DisplayContent; }
  38 |     port def FaultSignalPort { out item faultSignal : FaultSignal; }
  39 |     port def CpoLinkPort { inout item ocppMessage : OcppMessage; }
  40 |     port def VehicleLinkPort { inout item iso15118Message : Iso15118Message; }
  41 |     port def DcPowerPort { out item dcPower : DcPower; }
  42 | 
  43 |     // ===== Interface definitions =====
  44 |     interface def AuthInterface { end source : AuthPort; end target : ~AuthPort; }
  45 |     interface def StopCommandInterface { end source : StopCommandPort; end target : ~StopCommandPort; }
  46 |     interface def SessionDataInterface { end a : SessionDataPort; end b : SessionDataPort; }
  47 |     interface def ChargeParamInterface { end a : ChargeParamPort; end b : ChargeParamPort; }
  48 |     interface def PowerControlInterface { end source : PowerControlPort; end target : ~PowerControlPort; }
  49 |     interface def MeterDataInterface { end source : MeterDataPort; end target : ~MeterDataPort; }
  50 |     interface def DisplayDataInterface { end source : DisplayDataPort; end target : ~DisplayDataPort; }
  51 |     interface def FaultSignalInterface { end source : FaultSignalPort; end target : ~FaultSignalPort; }
  52 |     interface def CpoLinkInterface { end a : CpoLinkPort; end b : CpoLinkPort; }
  53 |     interface def VehicleLinkInterface { end a : VehicleLinkPort; end b : VehicleLinkPort; }
  54 |     interface def DcPowerInterface { end source : DcPowerPort; end target : ~DcPowerPort; }
  55 | 
  56 |     // ===== Part definitions =====
  57 |     part def StationController {
  58 |         doc /* Coordinates session lifecycle: authorisation decision, start/stop sequencing, parameter handoff, session data aggregation and availability supervision. */
  59 |         port authIn : ~AuthPort;
  60 |         port stopIn : ~StopCommandPort;
  61 |         port backendPort : SessionDataPort;
  62 |         port vehiclePort : ChargeParamPort;
  63 |         port powerCtrl : PowerControlPort;
  64 |         port meterIn : ~MeterDataPort;
  65 |         port displayOut : DisplayDataPort;
  66 |         port faultIn : ~FaultSignalPort;
  67 |         attribute availabilityTarget : Real = 97; // percent per calendar year (EVC-010)
  68 |     }
  69 | 
  70 |     part def RfidReader {
  71 |         doc /* Reads RFID cards for authorisation and for stopping a session. */
  72 |         port authOut : AuthPort;
  73 |     }
  74 | 
  75 |     part def StopButton {
  76 |         doc /* Physical button the user presses to stop energy transfer. */
  77 |         port stopOut : StopCommandPort;
  78 |     }
  79 | 
  80 |     part def UserDisplay {
  81 |         doc /* Shows state of charge, delivered energy, elapsed time and user instructions in English and German. */
  82 |         port displayIn : ~DisplayDataPort;
  83 |         attribute supportedLanguageCount : Integer = 2;
  84 |     }
  85 | 
  86 |     part def BackendGateway {
  87 |         doc /* OCPP 2.0.1 client over TLS with client certificates. */
  88 |         port controllerPort : SessionDataPort;
  89 |         port cpoLink : CpoLinkPort;
  90 |     }
  91 | 
  92 |     part def VehicleCommController {
  93 |         doc /* ISO 15118-2 communication and charging parameter negotiation. */
  94 |         port controllerPort : ChargeParamPort;
  95 |         port vehicleLink : VehicleLinkPort;
  96 |     }
  97 | 
  98 |     part def PowerModule {
  99 |         doc /* AC/DC conversion and output contactors delivering up to 150 kW DC. */
 100 |         port ctrlIn : ~PowerControlPort;
 101 |         port faultCmdIn : ~FaultSignalPort;
 102 |         port dcOut : DcPowerPort;
 103 |         attribute maxDcPower : Real = 150;          // kW (EVC-003)
 104 |         attribute faultInterruptTime : Real = 100;  // ms (EVC-008)
 105 |     }
 106 | 
 107 |     part def InsulationMonitor {
 108 |         doc /* Monitors DC insulation resistance and raises a fault signal on insulation fault. */
 109 |         port faultToPower : FaultSignalPort;
 110 |         port faultToController : FaultSignalPort;
 111 |     }
 112 | 
 113 |     part def EnergyMeter {
 114 |         doc /* MID class B compliant meter measuring energy delivered per session. */
 115 |         port meterOut : MeterDataPort;
 116 |         attribute accuracyClass : String = "MID class B";
 117 |     }
 118 | 
 119 |     part def EnclosureThermal {
 120 |         doc /* Enclosure and thermal management for the ambient operating range. */
 121 |         attribute minAmbientTemp : Real = -25; // degC (EVC-011)
 122 |         attribute maxAmbientTemp : Real = 45;  // degC (EVC-011)
 123 |     }
 124 | 
 125 |     part def CpoBackend {
 126 |         doc /* External CPO back-end system. */
 127 |         port stationLink : CpoLinkPort;
 128 |     }
 129 | 
 130 |     part def ElectricVehicle {
 131 |         doc /* External vehicle being charged. */
 132 |         port stationLink : VehicleLinkPort;
 133 |         port dcIn : ~DcPowerPort;
 134 |     }
 135 | 
 136 |     part def DcChargingStation {
 137 |         doc /* DC fast-charging station delivering up to 150 kW. */
 138 |         part stationController : StationController;
 139 |         part rfidReader : RfidReader;
 140 |         part stopButton : StopButton;
 141 |         part userDisplay : UserDisplay;
 142 |         part backendGateway : BackendGateway;
 143 |         part vehicleCommController : VehicleCommController;
 144 |         part powerModule : PowerModule;
 145 |         part insulationMonitor : InsulationMonitor;
 146 |         part energyMeter : EnergyMeter;
 147 |         part enclosureThermal : EnclosureThermal;
 148 | 
 149 |         interface rfidToController : AuthInterface
 150 |             connect source ::> rfidReader.authOut to target ::> stationController.authIn;
 151 |         interface stopButtonToController : StopCommandInterface
 152 |             connect source ::> stopButton.stopOut to target ::> stationController.stopIn;
 153 |         interface controllerToGateway : SessionDataInterface
 154 |             connect a ::> stationController.backendPort to b ::> backendGateway.controllerPort;
 155 |         interface controllerToVehicleComm : ChargeParamInterface
 156 |             connect a ::> stationController.vehiclePort to b ::> vehicleCommController.controllerPort;
 157 |         interface controllerToPower : PowerControlInterface
 158 |             connect source ::> stationController.powerCtrl to target ::> powerModule.ctrlIn;
 159 |         interface meterToController : MeterDataInterface
 160 |             connect source ::> energyMeter.meterOut to target ::> stationController.meterIn;
 161 |         interface controllerToDisplay : DisplayDataInterface
 162 |             connect source ::> stationController.displayOut to target ::> userDisplay.displayIn;
 163 |         interface faultToPowerModule : FaultSignalInterface
 164 |             connect source ::> insulationMonitor.faultToPower to target ::> powerModule.faultCmdIn;
 165 |         interface faultToStationController : FaultSignalInterface
 166 |             connect source ::> insulationMonitor.faultToController to target ::> stationController.faultIn;
 167 |     }
 168 | 
 169 |     // ===== System and environment =====
 170 |     part dcChargingStation : DcChargingStation;
 171 |     part cpoBackend : CpoBackend;
 172 |     part electricVehicle : ElectricVehicle;
 173 | 
 174 |     part operationalContext {
 175 |         interface gatewayToCpo : CpoLinkInterface
 176 |             connect a ::> dcChargingStation.backendGateway.cpoLink to b ::> cpoBackend.stationLink;
 177 |         interface vehicleCommToVehicle : VehicleLinkInterface
 178 |             connect a ::> dcChargingStation.vehicleCommController.vehicleLink to b ::> electricVehicle.stationLink;
 179 |         interface powerToVehicle : DcPowerInterface
 180 |             connect source ::> dcChargingStation.powerModule.dcOut to target ::> electricVehicle.dcIn;
 181 |     }
 182 | 
 183 |     // ===== Requirements =====
 184 |     requirement <'EVC-001'> authorisation {
 185 |         doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
 186 |     }
 187 |     requirement <'EVC-002'> parameterNegotiation {
 188 |         doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
 189 |     }
 190 |     requirement <'EVC-003'> dcChargingPower {
 191 |         doc /* The station shall deliver DC charging power of up to 150 kW. */
 192 |         subject powerModule : PowerModule;
 193 |         require constraint { powerModule.maxDcPower <= 150 }
 194 |     }
 195 |     requirement <'EVC-004'> sessionEnergyMeasurement {
 196 |         doc /* The station shall measure the energy delivered in each session. */
 197 |     }
 198 |     requirement <'EVC-005'> displayChargingInfo {
 199 |         doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
 200 |     }
 201 |     requirement <'EVC-006'> backendReporting {
 202 |         doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
 203 |     }
 204 |     requirement <'EVC-007'> sessionStop {
 205 |         doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
 206 |     }
 207 |     requirement <'EVC-008'> insulationFaultInterruption {
 208 |         doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
 209 |         subject powerModule : PowerModule;
 210 |         require constraint { powerModule.faultInterruptTime <= 100 }
 211 |     }
 212 |     requirement <'EVC-009'> meterCompliance {
 213 |         doc /* The energy meter shall be calibration-law compliant (MID class B). */
 214 |     }
 215 |     requirement <'EVC-010'> availability {
 216 |         doc /* The station shall achieve an availability of at least 97 % per calendar year. */
 217 |         subject stationController : StationController;
 218 |         require constraint { stationController.availabilityTarget >= 97 }
 219 |     }
 220 |     requirement <'EVC-011'> ambientTemperatureRange {
 221 |         doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
 222 |         subject enclosureThermal : EnclosureThermal;
 223 |         require constraint { enclosureThermal.minAmbientTemp >= -25 }
 224 |         require constraint { enclosureThermal.maxAmbientTemp <= 45 }
 225 |     }
 226 |     requirement <'EVC-012'> backendTls {
 227 |         doc /* Communication with the CPO back-end shall use TLS with client certificates. */
 228 |     }
 229 |     requirement <'EVC-013'> displayLanguages {
 230 |         doc /* User instructions on the display shall be available in at least English and German. */
 231 |     }
 232 | 
 233 |     // ===== Allocations (satisfy) =====
 234 |     satisfy authorisation by dcChargingStation.stationController;
 235 |     satisfy authorisation by dcChargingStation.rfidReader;
 236 |     satisfy parameterNegotiation by dcChargingStation.vehicleCommController;
 237 |     satisfy dcChargingPower by dcChargingStation.powerModule;
 238 |     satisfy sessionEnergyMeasurement by dcChargingStation.energyMeter;
 239 |     satisfy displayChargingInfo by dcChargingStation.userDisplay;
 240 |     satisfy backendReporting by dcChargingStation.backendGateway;
 241 |     satisfy sessionStop by dcChargingStation.stationController;
 242 |     satisfy sessionStop by dcChargingStation.stopButton;
 243 |     satisfy insulationFaultInterruption by dcChargingStation.insulationMonitor;
 244 |     satisfy insulationFaultInterruption by dcChargingStation.powerModule;
 245 |     satisfy meterCompliance by dcChargingStation.energyMeter;
 246 |     satisfy availability by dcChargingStation.stationController;
 247 |     satisfy ambientTemperatureRange by dcChargingStation.enclosureThermal;
 248 |     satisfy backendTls by dcChargingStation.backendGateway;
 249 |     satisfy displayLanguages by dcChargingStation.userDisplay;
 250 | 
 251 |     // ===== Verification cases =====
 252 |     verification def AuthorisationTest {
 253 |         doc /* Method: test. Start sessions using an RFID card and using a remote start command from a simulated CPO back-end. */
 254 |         subject testSubject : DcChargingStation;
 255 |         objective { verify authorisation; }
 256 |     }
 257 |     verification def Iso15118Conformance {
 258 |         doc /* Method: test. ISO 15118-2 conformance tests with a vehicle simulator, confirming negotiation precedes energy transfer. */
 259 |         subject testSubject : DcChargingStation;
 260 |         objective { verify parameterNegotiation; }
 261 |     }
 262 |     verification def MaxPowerTest {
 263 |         doc /* Method: test. Measure DC output at full load with an electronic load; verify 150 kW is delivered and not exceeded. */
 264 |         subject testSubject : DcChargingStation;
 265 |         objective { verify dcChargingPower; }
 266 |     }
 267 |     verification def SessionEnergyMeasurementTest {
 268 |         doc /* Method: test. Compare per-session energy against a reference meter. */
 269 |         subject testSubject : DcChargingStation;
 270 |         objective { verify sessionEnergyMeasurement; }
 271 |     }
 272 |     verification def DisplayContentDemo {
 273 |         doc /* Method: demonstration. Show SoC, energy and elapsed time during a session, and instructions in English and German. */
 274 |         subject testSubject : DcChargingStation;
 275 |         objective {
 276 |             verify displayChargingInfo;
 277 |             verify displayLanguages;
 278 |         }
 279 |     }
 280 |     verification def OcppReportingTest {
 281 |         doc /* Method: test. Verify session start, stop and meter value messages against an OCPP 2.0.1 test server. */
 282 |         subject testSubject : DcChargingStation;
 283 |         objective { verify backendReporting; }
 284 |     }
 285 |     verification def StopTriggerTest {
 286 |         doc /* Method: test. Stop sessions by re-presenting the card and by pressing the stop button; verify energy transfer ends. */
 287 |         subject testSubject : DcChargingStation;
 288 |         objective { verify sessionStop; }
 289 |     }
 290 |     verification def InsulationFaultResponseTest {
 291 |         doc /* Method: test. Inject an insulation fault and measure time to interruption (<= 100 ms). */
 292 |         subject testSubject : DcChargingStation;
 293 |         objective { verify insulationFaultInterruption; }
 294 |     }
 295 |     verification def MeterCertificateInspection {
 296 |         doc /* Method: inspection. Inspect MID class B conformity certificate and meter markings. */
 297 |         subject testSubject : DcChargingStation;
 298 |         objective { verify meterCompliance; }
 299 |     }
 300 |     verification def AvailabilityAnalysis {
 301 |         doc /* Method: analysis. Reliability and MTBF/MTTR analysis showing at least 97 % annual availability, backed by field data. */
 302 |         subject testSubject : DcChargingStation;
 303 |         objective { verify availability; }
 304 |     }
 305 |     verification def ClimateChamberTest {
 306 |         doc /* Method: test. Operate the station in a climatic chamber from -25 to 45 degC. */
 307 |         subject testSubject : DcChargingStation;
 308 |         objective { verify ambientTemperatureRange; }
 309 |     }
 310 |     verification def TlsSecurityTest {
 311 |         doc /* Method: test. Verify the TLS handshake requires client certificates and rejects connections without valid ones. */
 312 |         subject testSubject : DcChargingStation;
 313 |         objective { verify backendTls; }
 314 |     }
 315 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

