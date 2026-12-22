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
[ERROR syntax] line 348:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 73:47: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 98:37: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 99:47: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 107:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 108:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 115:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 126:43: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 73:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 98:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 99:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 107:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 108:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 115:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 126:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
AGV-01, AGV-02, AGV-03, AGV-04, AGV-05, AGV-06, AGV-07, AGV-08, AGV-09, AGV-10, AGV-11

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package AgvPalletTransportModel {
   2 | 
   3 |     import ScalarValues::*;
   4 | 
   5 |     // ---------------------------------------------------------------
   6 |     // Items (logical data items; fields not defined in requirements)
   7 |     // ---------------------------------------------------------------
   8 |     item def TransportOrder;
   9 |     item def CompletionReport;
  10 |     item def TaskAssignment;
  11 |     item def AgvStatus;
  12 |     item def LinkStatus;
  13 |     item def MotionCommand;
  14 |     item def LiftCommand;
  15 |     item def LoadState;
  16 |     item def StopCommand;
  17 |     item def PersonDetection;
  18 |     item def ChargingRequest;
  19 |     item def VehiclePose;
  20 | 
  21 |     // ---------------------------------------------------------------
  22 |     // Port definitions
  23 |     // Directions are stated from the owning side of the port.
  24 |     // Counterpart ports are typed with the conjugate (~) of the port def.
  25 |     // ---------------------------------------------------------------
  26 |     port def WmsPort {
  27 |         in item transportOrder : TransportOrder;
  28 |         out item completionReport : CompletionReport;
  29 |     }
  30 | 
  31 |     port def AgvLinkPort {
  32 |         out item taskAssignment : TaskAssignment;
  33 |         in item agvStatus : AgvStatus;
  34 |     }
  35 | 
  36 |     port def LinkStatusPort {
  37 |         out item linkStatus : LinkStatus;
  38 |     }
  39 | 
  40 |     port def DriveCommandPort {
  41 |         out item motionCommand : MotionCommand;
  42 |     }
  43 | 
  44 |     port def PoseReportPort {
  45 |         out item vehiclePose : VehiclePose;
  46 |     }
  47 | 
  48 |     port def LiftCommandPort {
  49 |         in item liftCommand : LiftCommand;
  50 |     }
  51 | 
  52 |     port def LoadStatusPort {
  53 |         out item loadState : LoadState;
  54 |     }
  55 | 
  56 |     port def StopPort {
  57 |         out item stopCommand : StopCommand;
  58 |     }
  59 | 
  60 |     port def DetectionPort {
  61 |         out item personDetection : PersonDetection;
  62 |     }
  63 | 
  64 |     port def ChargingPort {
  65 |         out item chargingRequest : ChargingRequest;
  66 |     }
  67 | 
  68 |     // ---------------------------------------------------------------
  69 |     // Part definitions
  70 |     // ---------------------------------------------------------------
  71 | 
  72 |     part def FleetManager {
  73 |         attribute minPalletMovementsPerHour : Real = 120; // pallet movements per hour
  74 |         port wmsPort : WmsPort;
  75 |         port agvLinkPort : AgvLinkPort;
  76 |     }
  77 | 
  78 |     // External to the system boundary
  79 |     part def WarehouseManagementSystem {
  80 |         port fleetPort : ~WmsPort;
  81 |     }
  82 | 
  83 |     part def CommunicationLink {
  84 |         // fleetLinkPort carries the fleet exchange; navTaskPort passes task targets
  85 |         // to the NavigationUnit (separate port so both ends are type-compatible).
  86 |         port fleetLinkPort : ~AgvLinkPort;
  87 |         port navTaskPort : AgvLinkPort;
  88 |         port linkLossPort : LinkStatusPort;
  89 |     }
  90 | 
  91 |     part def NavigationUnit {
  92 |         port taskPort : ~AgvLinkPort;
  93 |         port driveCommandPort : DriveCommandPort;
  94 |         port poseOutPort : PoseReportPort;
  95 |     }
  96 | 
  97 |     part def LiftingUnit {
  98 |         attribute maxLoadCapacity : Real = 1000;        // kg
  99 |         attribute palletPositioningAccuracy : Real = 10; // mm (+/-)
 100 |         port liftCommandPort : LiftCommandPort;
 101 |         port loadStatusPort : LoadStatusPort;
 102 |         // receives pose from NavigationUnit for pallet positioning
 103 |         port poseInPort : ~PoseReportPort;
 104 |     }
 105 | 
 106 |     part def DriveUnit {
 107 |         attribute maxSpeedUnloaded : Real = 2;   // m/s
 108 |         attribute maxSpeedLoaded : Real = 1.2;   // m/s
 109 |         port driveCommandPort : ~DriveCommandPort;
 110 |         port loadStatusPort : ~LoadStatusPort;
 111 |         port stopPort : ~StopPort;
 112 |     }
 113 | 
 114 |     part def PersonDetectionSensor {
 115 |         attribute detectionDistance : Real = 1; // m
 116 |         port detectionPort : DetectionPort;
 117 |     }
 118 | 
 119 |     part def SafetyMonitor {
 120 |         port detectionPort : ~DetectionPort;
 121 |         port linkLossPort : ~LinkStatusPort;
 122 |         port stopPort : StopPort;
 123 |     }
 124 | 
 125 |     part def BatteryManager {
 126 |         attribute batteryLevelThreshold : Real = 20; // %
 127 |         port taskPort : AgvLinkPort;
 128 |         port chargingPort : ChargingPort;
 129 |     }
 130 | 
 131 |     // ---------------------------------------------------------------
 132 |     // System definition: parts, connections, requirements,
 133 |     // satisfy relations and verification cases
 134 |     // ---------------------------------------------------------------
 135 |     part def AgvPalletTransportSystem {
 136 | 
 137 |         // Parts (WarehouseManagementSystem is external to the system boundary)
 138 |         part warehouseManagementSystem : WarehouseManagementSystem;
 139 |         part fleetManager : FleetManager;
 140 |         part communicationLink : CommunicationLink;
 141 |         part navigationUnit : NavigationUnit;
 142 |         part liftingUnit : LiftingUnit;
 143 |         part driveUnit : DriveUnit;
 144 |         part personDetectionSensor : PersonDetectionSensor;
 145 |         part safetyMonitor : SafetyMonitor;
 146 |         part batteryManager : BatteryManager;
 147 | 
 148 |         // Connections
 149 |         connection wmsToFleet connect warehouseManagementSystem.fleetPort to fleetManager.wmsPort;
 150 |         connection fleetToCommLink connect fleetManager.agvLinkPort to communicationLink.fleetLinkPort;
 151 |         connection linkLossToSafety connect communicationLink.linkLossPort to safetyMonitor.linkLossPort;
 152 |         connection taskToNavigation connect communicationLink.navTaskPort to navigationUnit.taskPort;
 153 |         connection motionCommandToDrive connect navigationUnit.driveCommandPort to driveUnit.driveCommandPort;
 154 |         connection stopToDrive connect safetyMonitor.stopPort to driveUnit.stopPort;
 155 |         connection personDetectionToSafety connect personDetectionSensor.detectionPort to safetyMonitor.detectionPort;
 156 |         connection loadStatusToDrive connect liftingUnit.loadStatusPort to driveUnit.loadStatusPort;
 157 |         connection poseToLifting connect navigationUnit.poseOutPort to liftingUnit.poseInPort;
 158 |         connection batteryTaskToComm connect batteryManager.taskPort to communicationLink.fleetLinkPort;
 159 | 
 160 |         // ---------------- Requirements ----------------
 161 | 
 162 |         // AGV-01 (functional)
 163 |         requirement <'AGV-01'> fleetOrderAssignment {
 164 |             doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
 165 |         }
 166 | 
 167 |         // AGV-02 (functional)
 168 |         requirement <'AGV-02'> guideLessNavigation {
 169 |             doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
 170 |         }
 171 | 
 172 |         // AGV-03 (functional, load capacity constraint)
 173 |         requirement <'AGV-03'> liftCapacity {
 174 |             doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
 175 |             subject lifting : LiftingUnit;
 176 |             require constraint { lifting.maxLoadCapacity <= 1000 }
 177 |         }
 178 | 
 179 |         // AGV-04 (non-functional, safety)
 180 |         requirement <'AGV-04'> aisleDirectionExclusion {
 181 |             doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
 182 |         }
 183 | 
 184 |         // AGV-05 (functional, battery threshold constraint)
 185 |         requirement <'AGV-05'> lowBatteryCharging {
 186 |             doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
 187 |             subject batteryManager : BatteryManager;
 188 |             require constraint { batteryManager.batteryLevelThreshold == 20 }
 189 |         }
 190 | 
 191 |         // AGV-06 (functional)
 192 |         requirement <'AGV-06'> completionReporting {
 193 |             doc /* The fleet manager shall report the completion of each transport order to the WMS. */
 194 |         }
 195 | 
 196 |         // AGV-07 (non-functional, safety, detection distance constraint)
 197 |         requirement <'AGV-07'> personStopBeforeContact {
 198 |             doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
 199 |             subject sensor : PersonDetectionSensor;
 200 |             require constraint { sensor.detectionDistance <= 1 }
 201 |         }
 202 | 
 203 |         // AGV-08 (non-functional, performance, speed constraints)
 204 |         requirement <'AGV-08'> loadDependentSpeedLimit {
 205 |             doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
 206 |             subject drive : DriveUnit;
 207 |             require constraint { drive.maxSpeedUnloaded <= 2 }
 208 |             require constraint { drive.maxSpeedLoaded <= 1.2 }
 209 |         }
 210 | 
 211 |         // AGV-09 (non-functional, performance, throughput constraint)
 212 |         requirement <'AGV-09'> fleetThroughput {
 213 |             doc /* The fleet shall handle at least 120 pallet movements per hour. */
 214 |             subject fleet : FleetManager;
 215 |             require constraint { fleet.minPalletMovementsPerHour >= 120 }
 216 |         }
 217 | 
 218 |         // AGV-10 (non-functional, performance, positioning accuracy constraint)
 219 |         requirement <'AGV-10'> palletPositioningAccuracy {
 220 |             doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
 221 |             subject lifting : LiftingUnit;
 222 |             require constraint { lifting.palletPositioningAccuracy <= 10 }
 223 |         }
 224 | 
 225 |         // AGV-11 (non-functional, safety)
 226 |         requirement <'AGV-11'> commLossSafeStop {
 227 |             doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
 228 |         }
 229 | 
 230 |         // ---------------- Satisfy relations (allocations) ----------------
 231 | 
 232 |         satisfy fleetOrderAssignment by fleetManager;
 233 |         satisfy fleetOrderAssignment by communicationLink;
 234 | 
 235 |         satisfy guideLessNavigation by navigationUnit;
 236 | 
 237 |         satisfy liftCapacity by liftingUnit;
 238 | 
 239 |         satisfy aisleDirectionExclusion by fleetManager;
 240 | 
 241 |         satisfy lowBatteryCharging by batteryManager;
 242 | 
 243 |         satisfy completionReporting by fleetManager;
 244 | 
 245 |         satisfy personStopBeforeContact by personDetectionSensor;
 246 |         satisfy personStopBeforeContact by safetyMonitor;
 247 | 
 248 |         satisfy loadDependentSpeedLimit by driveUnit;
 249 | 
 250 |         satisfy fleetThroughput by fleetManager;
 251 | 
 252 |         satisfy palletPositioningAccuracy by liftingUnit;
 253 |         satisfy palletPositioningAccuracy by navigationUnit;
 254 | 
 255 |         satisfy commLossSafeStop by communicationLink;
 256 |         satisfy commLossSafeStop by safetyMonitor;
 257 | 
 258 |         // ---------------- Verification cases ----------------
 259 | 
 260 |         verification transportOrderAssignmentTest {
 261 |             doc /* Method: test. Inject transport orders from a simulated WMS and verify each is assigned to exactly one available AGV. */
 262 |             subject sut : AgvPalletTransportSystem;
 263 |             objective {
 264 |                 verify fleetOrderAssignment;
 265 |             }
 266 |         }
 267 | 
 268 |         verification guideLessNavigationDemo {
 269 |             doc /* Method: demonstration. Run an AGV between pick-up and drop-off locations on a floor with no guide lines and verify arrival at target. */
 270 |             subject sut : AgvPalletTransportSystem;
 271 |             objective {
 272 |                 verify guideLessNavigation;
 273 |             }
 274 |         }
 275 | 
 276 |         verification liftCapacityTest {
 277 |             doc /* Method: test. Lift and lower a standard EUR pallet loaded to 1,000 kg and verify successful operation. */
 278 |             subject sut : AgvPalletTransportSystem;
 279 |             objective {
 280 |                 verify liftCapacity;
 281 |             }
 282 |         }
 283 | 
 284 |         verification aisleDirectionExclusionAnalysis {
 285 |             doc /* Method: analysis. Analyse the FleetManager aisle reservation logic and run simulations of opposing-direction requests to show no concurrent opposing occupancy. */
 286 |             subject sut : AgvPalletTransportSystem;
 287 |             objective {
 288 |                 verify aisleDirectionExclusion;
 289 |             }
 290 |         }
 291 | 
 292 |         verification lowBatteryChargingTest {
 293 |             doc /* Method: test. Drain battery below 20 % and verify the AGV drives to a free charging station. */
 294 |             subject sut : AgvPalletTransportSystem;
 295 |             objective {
 296 |                 verify lowBatteryCharging;
 297 |             }
 298 |         }
 299 | 
 300 |         verification completionReportingTest {
 301 |             doc /* Method: test. Complete transport orders and verify a completion report reaches the WMS for each. */
 302 |             subject sut : AgvPalletTransportSystem;
 303 |             objective {
 304 |                 verify completionReporting;
 305 |             }
 306 |         }
 307 | 
 308 |         verification personStopDemonstration {
 309 |             doc /* Method: demonstration. Place a test person within 1 m in the direction of travel and verify the AGV stops before contact. */
 310 |             subject sut : AgvPalletTransportSystem;
 311 |             objective {
 312 |                 verify personStopBeforeContact;
 313 |             }
 314 |         }
 315 | 
 316 |         verification speedLimitTest {
 317 |             doc /* Method: test. Measure maximum speed unloaded (<= 2 m/s) and loaded (<= 1.2 m/s). */
 318 |             subject sut : AgvPalletTransportSystem;
 319 |             objective {
 320 |                 verify loadDependentSpeedLimit;
 321 |             }
 322 |         }
 323 | 
 324 |         verification fleetThroughputTest {
 325 |             doc /* Method: test. Run a representative workload for one hour and verify at least 120 pallet movements are completed. */
 326 |             subject sut : AgvPalletTransportSystem;
 327 |             objective {
 328 |                 verify fleetThroughput;
 329 |             }
 330 |         }
 331 | 
 332 |         verification palletPositioningAccuracyTest {
 333 |             doc /* Method: test. Place pallets at drop-off locations and measure positional error, verifying it is within ±10 mm. */
 334 |             subject sut : AgvPalletTransportSystem;
 335 |             objective {
 336 |                 verify palletPositioningAccuracy;
 337 |             }
 338 |         }
 339 | 
 340 |         verification commLossSafeStopTest {
 341 |             doc /* Method: test. Interrupt communication during motion and verify the AGV stops safely and waits until reconnection. */
 342 |             subject sut : AgvPalletTransportSystem;
 343 |             objective {
 344 |                 verify commLossSafeStop;
 345 |             }
 346 |         }
 347 |     }
 348 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

