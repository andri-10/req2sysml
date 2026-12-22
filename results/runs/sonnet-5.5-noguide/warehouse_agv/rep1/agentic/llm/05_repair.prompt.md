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
[ERROR semantic] line 294:9: A usage must be typed by definitions.

## Requirement IDs that MUST remain in the model
AGV-01, AGV-02, AGV-03, AGV-04, AGV-05, AGV-06, AGV-07, AGV-08, AGV-09, AGV-10, AGV-11

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package AgvFleetSystem {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ===== Items =====
   7 |     item def TransportOrder;
   8 |     item def OrderCompletion;
   9 |     item def TransportAssignment;
  10 |     item def RouteRequest;
  11 |     item def RouteReservation;
  12 |     item def AgvStatus;
  13 |     item def LinkState;
  14 |     item def MotionCommand;
  15 |     item def LiftCommand;
  16 |     item def StopCommand;
  17 |     item def ChargeRequest;
  18 |     item def ElectricalEnergy;
  19 | 
  20 |     // ===== Port definitions =====
  21 |     port def WmsInterfacePort {
  22 |         inout item transportOrder : TransportOrder;
  23 |         inout item orderCompletion : OrderCompletion;
  24 |     }
  25 |     port def FleetLinkPort {
  26 |         inout item transportAssignment : TransportAssignment;
  27 |         inout item routeReservation : RouteReservation;
  28 |         inout item agvStatus : AgvStatus;
  29 |     }
  30 |     port def RouteCoordinationPort {
  31 |         inout item routeRequest : RouteRequest;
  32 |         inout item routeReservation : RouteReservation;
  33 |     }
  34 |     port def AgvMissionPort {
  35 |         inout item transportAssignment : TransportAssignment;
  36 |         inout item routeReservation : RouteReservation;
  37 |         inout item agvStatus : AgvStatus;
  38 |     }
  39 |     port def LinkStatePort {
  40 |         out item linkState : LinkState;
  41 |     }
  42 |     port def MotionCommandPort {
  43 |         out item motionCommand : MotionCommand;
  44 |     }
  45 |     port def LiftCommandPort {
  46 |         out item liftCommand : LiftCommand;
  47 |     }
  48 |     port def ChargeRequestPort {
  49 |         out item chargeRequest : ChargeRequest;
  50 |     }
  51 |     port def SafetyStopPort {
  52 |         out item stopCommand : StopCommand;
  53 |     }
  54 |     port def ChargingPort {
  55 |         inout item electricalEnergy : ElectricalEnergy;
  56 |     }
  57 | 
  58 |     // ===== Interface definitions =====
  59 |     interface def WmsOrderInterface {
  60 |         end port wmsSide : WmsInterfacePort;
  61 |         end port fleetSide : WmsInterfacePort;
  62 |     }
  63 |     interface def FleetWirelessInterface {
  64 |         end port fleetSide : FleetLinkPort;
  65 |         end port agvSide : FleetLinkPort;
  66 |     }
  67 |     interface def RouteCoordinationInterface {
  68 |         end port orderSide : RouteCoordinationPort;
  69 |         end port trafficSide : RouteCoordinationPort;
  70 |     }
  71 |     interface def AgvInternalInterface {
  72 |         end port sourceSide;
  73 |         end port targetSide;
  74 |     }
  75 |     interface def ChargingInterface {
  76 |         end port agvSide : ChargingPort;
  77 |         end port stationSide : ChargingPort;
  78 |     }
  79 | 
  80 |     // ===== Part definitions =====
  81 |     part def Wms {
  82 |         port fleetInterface : WmsInterfacePort;
  83 |     }
  84 | 
  85 |     part def OrderManager {
  86 |         port wmsInterface : WmsInterfacePort;
  87 |         port trafficLink : RouteCoordinationPort;
  88 |     }
  89 | 
  90 |     part def TrafficManager {
  91 |         port orderLink : RouteCoordinationPort;
  92 |     }
  93 | 
  94 |     part def FleetManager {
  95 |         port agvLink : FleetLinkPort;
  96 |         attribute requiredThroughput : Real = 120; // pallet movements per hour (AGV-09)
  97 |         part orderManager : OrderManager;
  98 |         part trafficManager : TrafficManager;
  99 |     }
 100 | 
 101 |     part def AgvCommUnit {
 102 |         port fleetLink : FleetLinkPort;
 103 |         port missionLink : AgvMissionPort;
 104 |         port linkStateOut : LinkStatePort;
 105 |     }
 106 | 
 107 |     part def NavigationUnit {
 108 |         port missionLink : AgvMissionPort;
 109 |         port motionCmdOut : MotionCommandPort;
 110 |         port liftCmdOut : LiftCommandPort;
 111 |         port chargeRequestIn : ~ChargeRequestPort;
 112 |         attribute dropOffPositionTolerance : Real = 10; // mm (AGV-10)
 113 |     }
 114 | 
 115 |     part def LoadHandler {
 116 |         port liftCmdIn : ~LiftCommandPort;
 117 |         attribute ratedLoad : Real = 1000; // kg (AGV-03)
 118 |         attribute placementAccuracy : Real = 10; // mm (AGV-10)
 119 |     }
 120 | 
 121 |     part def DriveUnit {
 122 |         port motionCmdIn : ~MotionCommandPort;
 123 |         port safetyStopIn : ~SafetyStopPort;
 124 |         attribute maxSpeedUnloaded : Real = 2; // m/s (AGV-08)
 125 |         attribute maxSpeedLoaded : Real = 1.2; // m/s (AGV-08)
 126 |     }
 127 | 
 128 |     part def PowerManager {
 129 |         port chargeRequestOut : ChargeRequestPort;
 130 |         port chargerPort : ChargingPort;
 131 |         attribute chargeTriggerLevel : Real = 20; // % (AGV-05)
 132 |     }
 133 | 
 134 |     part def SafetyController {
 135 |         port linkStateIn : ~LinkStatePort;
 136 |         port stopOut : SafetyStopPort;
 137 |         attribute personStopDistance : Real = 1; // m (AGV-07)
 138 |     }
 139 | 
 140 |     part def Agv {
 141 |         attribute movementsPerHourTarget : Real; // pallet movements per hour (AGV-09)
 142 |         part commUnit : AgvCommUnit;
 143 |         part navigationUnit : NavigationUnit;
 144 |         part loadHandler : LoadHandler;
 145 |         part driveUnit : DriveUnit;
 146 |         part powerManager : PowerManager;
 147 |         part safetyController : SafetyController;
 148 | 
 149 |         interface commToNavigation : AgvInternalInterface connect
 150 |             sourceSide ::> commUnit.missionLink to targetSide ::> navigationUnit.missionLink;
 151 |         interface commToSafety : AgvInternalInterface connect
 152 |             sourceSide ::> commUnit.linkStateOut to targetSide ::> safetyController.linkStateIn;
 153 |         interface navigationToDrive : AgvInternalInterface connect
 154 |             sourceSide ::> navigationUnit.motionCmdOut to targetSide ::> driveUnit.motionCmdIn;
 155 |         interface navigationToLoadHandler : AgvInternalInterface connect
 156 |             sourceSide ::> navigationUnit.liftCmdOut to targetSide ::> loadHandler.liftCmdIn;
 157 |         interface safetyToDrive : AgvInternalInterface connect
 158 |             sourceSide ::> safetyController.stopOut to targetSide ::> driveUnit.safetyStopIn;
 159 |         interface powerToNavigation : AgvInternalInterface connect
 160 |             sourceSide ::> powerManager.chargeRequestOut to targetSide ::> navigationUnit.chargeRequestIn;
 161 |     }
 162 | 
 163 |     part def ChargingStation {
 164 |         port agvPort : ChargingPort;
 165 |     }
 166 | 
 167 |     // ===== Requirements =====
 168 |     requirement <'AGV-01'> orderAssignment {
 169 |         doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
 170 |     }
 171 |     requirement <'AGV-02'> guidelessNavigation {
 172 |         doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
 173 |     }
 174 |     requirement <'AGV-03'> palletLifting {
 175 |         doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
 176 |         attribute palletLoad : Real; // kg
 177 |         require constraint { palletLoad <= 1000 }
 178 |     }
 179 |     requirement <'AGV-04'> opposingTrafficPrevention {
 180 |         doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
 181 |     }
 182 |     requirement <'AGV-05'> lowBatteryCharging {
 183 |         doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
 184 |         attribute chargingTriggerLevel : Real; // %
 185 |         require constraint { chargingTriggerLevel <= 20 }
 186 |     }
 187 |     requirement <'AGV-06'> completionReporting {
 188 |         doc /* The fleet manager shall report the completion of each transport order to the WMS. */
 189 |     }
 190 |     requirement <'AGV-07'> personStop {
 191 |         doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
 192 |         attribute personDetectionDistance : Real; // m
 193 |         require constraint { personDetectionDistance <= 1 }
 194 |     }
 195 |     requirement <'AGV-08'> maxSpeed {
 196 |         doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
 197 |         attribute maxSpeedUnloaded : Real; // m/s
 198 |         attribute maxSpeedLoaded : Real; // m/s
 199 |         require constraint { maxSpeedUnloaded <= 2 }
 200 |         require constraint { maxSpeedLoaded <= 1.2 }
 201 |     }
 202 |     requirement <'AGV-09'> fleetThroughput {
 203 |         doc /* The fleet shall handle at least 120 pallet movements per hour. */
 204 |         attribute throughput : Real; // pallet movements per hour
 205 |         require constraint { throughput >= 120 }
 206 |     }
 207 |     requirement <'AGV-10'> positioningAccuracy {
 208 |         doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
 209 |         attribute positioningError : Real; // mm, absolute deviation
 210 |         require constraint { positioningError <= 10 }
 211 |     }
 212 |     requirement <'AGV-11'> commLossSafeStop {
 213 |         doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
 214 |     }
 215 | 
 216 |     // ===== System =====
 217 |     part agvFleetSystem {
 218 |         part wms : Wms;
 219 |         part fleetManager : FleetManager;
 220 |         part agv : Agv[1..*];
 221 |         part chargingStation : ChargingStation[1..*];
 222 | 
 223 |         interface wmsToOrderManager : WmsOrderInterface connect
 224 |             wmsSide ::> wms.fleetInterface to fleetSide ::> fleetManager.orderManager.wmsInterface;
 225 |         interface orderToTraffic : RouteCoordinationInterface connect
 226 |             orderSide ::> fleetManager.orderManager.trafficLink to trafficSide ::> fleetManager.trafficManager.orderLink;
 227 |         interface fleetToAgv : FleetWirelessInterface connect
 228 |             fleetSide ::> fleetManager.agvLink to agvSide ::> agv.commUnit.fleetLink;
 229 |         interface agvToCharger : ChargingInterface connect
 230 |             agvSide ::> agv.powerManager.chargerPort to stationSide ::> chargingStation.agvPort;
 231 | 
 232 |         satisfy 'AGV-01' by agvFleetSystem.fleetManager.orderManager;
 233 |         satisfy 'AGV-02' by agvFleetSystem.agv.navigationUnit;
 234 |         satisfy 'AGV-03' by agvFleetSystem.agv.loadHandler;
 235 |         satisfy 'AGV-04' by agvFleetSystem.fleetManager.trafficManager;
 236 |         satisfy 'AGV-05' by agvFleetSystem.agv.powerManager;
 237 |         satisfy 'AGV-05' by agvFleetSystem.agv.navigationUnit;
 238 |         satisfy 'AGV-05' by agvFleetSystem.chargingStation;
 239 |         satisfy 'AGV-06' by agvFleetSystem.fleetManager.orderManager;
 240 |         satisfy 'AGV-07' by agvFleetSystem.agv.safetyController;
 241 |         satisfy 'AGV-07' by agvFleetSystem.agv.driveUnit;
 242 |         satisfy 'AGV-08' by agvFleetSystem.agv.driveUnit;
 243 |         satisfy 'AGV-09' by agvFleetSystem.fleetManager;
 244 |         satisfy 'AGV-09' by agvFleetSystem.agv;
 245 |         satisfy 'AGV-10' by agvFleetSystem.agv.navigationUnit;
 246 |         satisfy 'AGV-10' by agvFleetSystem.agv.loadHandler;
 247 |         satisfy 'AGV-11' by agvFleetSystem.agv.commUnit;
 248 |         satisfy 'AGV-11' by agvFleetSystem.agv.safetyController;
 249 |     }
 250 | 
 251 |     // ===== Verification cases =====
 252 |     verification def VerificationCase;
 253 | 
 254 |     verification orderAssignmentTest : VerificationCase {
 255 |         doc /* Inject WMS orders; check assignment to an available AGV and completion report to the WMS. Method: test. */
 256 |         subject sut : FleetManager;
 257 |         objective {
 258 |             verify 'AGV-01';
 259 |             verify 'AGV-06';
 260 |         }
 261 |     }
 262 |     verification guidelessNavigationDemo : VerificationCase {
 263 |         doc /* Demonstrate pick-up and drop-off runs on a floor without guide lines. Method: demonstration. */
 264 |         subject sut : Agv;
 265 |         objective { verify 'AGV-02'; }
 266 |     }
 267 |     verification palletLoadTest : VerificationCase {
 268 |         doc /* Lift and lower a EUR pallet loaded to 1,000 kg. Method: test. */
 269 |         subject sut : LoadHandler;
 270 |         objective { verify 'AGV-03'; }
 271 |     }
 272 |     verification opposingTrafficSimulation : VerificationCase {
 273 |         doc /* Simulate head-on route requests in one aisle segment; opposing entry never granted. Method: analysis. */
 274 |         subject sut : TrafficManager;
 275 |         objective { verify 'AGV-04'; }
 276 |     }
 277 |     verification lowBatteryChargingTest : VerificationCase {
 278 |         doc /* Lower battery below 20 % and check the AGV drives to a free charging station. Method: test. */
 279 |         subject sut : Agv;
 280 |         objective { verify 'AGV-05'; }
 281 |     }
 282 |     verification personStopTest : VerificationCase {
 283 |         doc /* Present a person dummy at 1 m in direction of travel at maximum speed; AGV stops before contact. Method: test. */
 284 |         subject sut : Agv;
 285 |         objective { verify 'AGV-07'; }
 286 |     }
 287 |     verification speedLimitTest : VerificationCase {
 288 |         doc /* Measure maximum speed unloaded (<= 2 m/s) and loaded (<= 1.2 m/s). Method: test. */
 289 |         subject sut : DriveUnit;
 290 |         objective { verify 'AGV-08'; }
 291 |     }
 292 |     verification throughputSimulation : VerificationCase {
 293 |         doc /* Discrete-event simulation plus site trial showing at least 120 movements per hour. Method: analysis. */
 294 |         subject sut : AgvFleetSystem::agvFleetSystem;
 295 |         objective { verify 'AGV-09'; }
 296 |     }
 297 |     verification positioningAccuracyTest : VerificationCase {
 298 |         doc /* Measure pallet pose at drop-off over repeated runs; within ±10 mm. Method: test. */
 299 |         subject sut : Agv;
 300 |         objective { verify 'AGV-10'; }
 301 |     }
 302 |     verification commLossTest : VerificationCase {
 303 |         doc /* Interrupt fleet link during motion; AGV stops safely, stays stopped, resumes only after reconnection. Method: test. */
 304 |         subject sut : Agv;
 305 |         objective { verify 'AGV-11'; }
 306 |     }
 307 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

