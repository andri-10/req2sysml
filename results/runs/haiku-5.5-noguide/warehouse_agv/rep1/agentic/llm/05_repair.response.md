```sysml
package AgvPalletTransportModel {

    // ---------------------------------------------------------------
    // Items (logical data items; fields not defined in requirements)
    // ---------------------------------------------------------------
    item def TransportOrder;
    item def CompletionReport;
    item def TaskAssignment;
    item def AgvStatus;
    item def LinkStatus;
    item def MotionCommand;
    item def LiftCommand;
    item def LoadState;
    item def StopCommand;
    item def PersonDetection;
    item def ChargingRequest;
    item def VehiclePose;

    // ---------------------------------------------------------------
    // Port definitions
    // Directions are stated from the owning side of the port.
    // Counterpart ports are typed with the conjugate (~) of the port def.
    // ---------------------------------------------------------------
    port def WmsPort {
        in item transportOrder : TransportOrder;
        out item completionReport : CompletionReport;
    }

    port def AgvLinkPort {
        out item taskAssignment : TaskAssignment;
        in item agvStatus : AgvStatus;
    }

    port def LinkStatusPort {
        out item linkStatus : LinkStatus;
    }

    port def DriveCommandPort {
        out item motionCommand : MotionCommand;
    }

    port def PoseReportPort {
        out item vehiclePose : VehiclePose;
    }

    port def LiftCommandPort {
        in item liftCommand : LiftCommand;
    }

    port def LoadStatusPort {
        out item loadState : LoadState;
    }

    port def StopPort {
        out item stopCommand : StopCommand;
    }

    port def DetectionPort {
        out item personDetection : PersonDetection;
    }

    port def ChargingPort {
        out item chargingRequest : ChargingRequest;
    }

    // ---------------------------------------------------------------
    // Part definitions
    // ---------------------------------------------------------------

    part def FleetManager {
        attribute minPalletMovementsPerHour : ScalarValues::Real = 120; // pallet movements per hour
        port wmsPort : WmsPort;
        port agvLinkPort : AgvLinkPort;
    }

    // External to the system boundary
    part def WarehouseManagementSystem {
        port fleetPort : ~WmsPort;
    }

    part def CommunicationLink {
        // fleetLinkPort carries the fleet exchange; navTaskPort passes task targets
        // to the NavigationUnit (separate port so both ends are type-compatible).
        port fleetLinkPort : ~AgvLinkPort;
        port navTaskPort : AgvLinkPort;
        port linkLossPort : LinkStatusPort;
    }

    part def NavigationUnit {
        port taskPort : ~AgvLinkPort;
        port driveCommandPort : DriveCommandPort;
        port poseOutPort : PoseReportPort;
    }

    part def LiftingUnit {
        attribute maxLoadCapacity : ScalarValues::Real = 1000;        // kg
        attribute palletPositioningAccuracy : ScalarValues::Real = 10; // mm (+/-)
        port liftCommandPort : LiftCommandPort;
        port loadStatusPort : LoadStatusPort;
        // receives pose from NavigationUnit for pallet positioning
        port poseInPort : ~PoseReportPort;
    }

    part def DriveUnit {
        attribute maxSpeedUnloaded : ScalarValues::Real = 2;   // m/s
        attribute maxSpeedLoaded : ScalarValues::Real = 1.2;   // m/s
        port driveCommandPort : ~DriveCommandPort;
        port loadStatusPort : ~LoadStatusPort;
        port stopPort : ~StopPort;
    }

    part def PersonDetectionSensor {
        attribute detectionDistance : ScalarValues::Real = 1; // m
        port detectionPort : DetectionPort;
    }

    part def SafetyMonitor {
        port detectionPort : ~DetectionPort;
        port linkLossPort : ~LinkStatusPort;
        port stopPort : StopPort;
    }

    part def BatteryManager {
        attribute batteryLevelThreshold : ScalarValues::Real = 20; // %
        port taskPort : AgvLinkPort;
        port chargingPort : ChargingPort;
    }

    // ---------------------------------------------------------------
    // System definition: parts, connections, requirements,
    // satisfy relations and verification cases
    // ---------------------------------------------------------------
    part def AgvPalletTransportSystem {

        // Parts (WarehouseManagementSystem is external to the system boundary)
        part warehouseManagementSystem : WarehouseManagementSystem;
        part fleetManager : FleetManager;
        part communicationLink : CommunicationLink;
        part navigationUnit : NavigationUnit;
        part liftingUnit : LiftingUnit;
        part driveUnit : DriveUnit;
        part personDetectionSensor : PersonDetectionSensor;
        part safetyMonitor : SafetyMonitor;
        part batteryManager : BatteryManager;

        // Connections
        connection wmsToFleet connect warehouseManagementSystem.fleetPort to fleetManager.wmsPort;
        connection fleetToCommLink connect fleetManager.agvLinkPort to communicationLink.fleetLinkPort;
        connection linkLossToSafety connect communicationLink.linkLossPort to safetyMonitor.linkLossPort;
        connection taskToNavigation connect communicationLink.navTaskPort to navigationUnit.taskPort;
        connection motionCommandToDrive connect navigationUnit.driveCommandPort to driveUnit.driveCommandPort;
        connection stopToDrive connect safetyMonitor.stopPort to driveUnit.stopPort;
        connection personDetectionToSafety connect personDetectionSensor.detectionPort to safetyMonitor.detectionPort;
        connection loadStatusToDrive connect liftingUnit.loadStatusPort to driveUnit.loadStatusPort;
        connection poseToLifting connect navigationUnit.poseOutPort to liftingUnit.poseInPort;
        connection batteryTaskToComm connect batteryManager.taskPort to communicationLink.fleetLinkPort;

        // ---------------- Requirements ----------------

        // AGV-01 (functional)
        requirement <'AGV-01'> fleetOrderAssignment {
            doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
        }

        // AGV-02 (functional)
        requirement <'AGV-02'> guideLessNavigation {
            doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
        }

        // AGV-03 (functional, load capacity constraint)
        requirement <'AGV-03'> liftCapacity {
            doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
            subject lifting : LiftingUnit;
            require constraint { lifting.maxLoadCapacity <= 1000 }
        }

        // AGV-04 (non-functional, safety)
        requirement <'AGV-04'> aisleDirectionExclusion {
            doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
        }

        // AGV-05 (functional, battery threshold constraint)
        requirement <'AGV-05'> lowBatteryCharging {
            doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
            subject batteryManager : BatteryManager;
            require constraint { batteryManager.batteryLevelThreshold == 20 }
        }

        // AGV-06 (functional)
        requirement <'AGV-06'> completionReporting {
            doc /* The fleet manager shall report the completion of each transport order to the WMS. */
        }

        // AGV-07 (non-functional, safety, detection distance constraint)
        requirement <'AGV-07'> personStopBeforeContact {
            doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
            subject sensor : PersonDetectionSensor;
            require constraint { sensor.detectionDistance <= 1 }
        }

        // AGV-08 (non-functional, performance, speed constraints)
        requirement <'AGV-08'> loadDependentSpeedLimit {
            doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
            subject drive : DriveUnit;
            require constraint { drive.maxSpeedUnloaded <= 2 }
            require constraint { drive.maxSpeedLoaded <= 1.2 }
        }

        // AGV-09 (non-functional, performance, throughput constraint)
        requirement <'AGV-09'> fleetThroughput {
            doc /* The fleet shall handle at least 120 pallet movements per hour. */
            subject fleet : FleetManager;
            require constraint { fleet.minPalletMovementsPerHour >= 120 }
        }

        // AGV-10 (non-functional, performance, positioning accuracy constraint)
        requirement <'AGV-10'> palletPositioningAccuracy {
            doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
            subject lifting : LiftingUnit;
            require constraint { lifting.palletPositioningAccuracy <= 10 }
        }

        // AGV-11 (non-functional, safety)
        requirement <'AGV-11'> commLossSafeStop {
            doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
        }

        // ---------------- Satisfy relations (allocations) ----------------

        satisfy fleetOrderAssignment by fleetManager;
        satisfy fleetOrderAssignment by communicationLink;

        satisfy guideLessNavigation by navigationUnit;

        satisfy liftCapacity by liftingUnit;

        satisfy aisleDirectionExclusion by fleetManager;

        satisfy lowBatteryCharging by batteryManager;

        satisfy completionReporting by fleetManager;

        satisfy personStopBeforeContact by personDetectionSensor;
        satisfy personStopBeforeContact by safetyMonitor;

        satisfy loadDependentSpeedLimit by driveUnit;

        satisfy fleetThroughput by fleetManager;

        satisfy palletPositioningAccuracy by liftingUnit;
        satisfy palletPositioningAccuracy by navigationUnit;

        satisfy commLossSafeStop by communicationLink;
        satisfy commLossSafeStop by safetyMonitor;

        // ---------------- Verification cases ----------------

        verification transportOrderAssignmentTest {
            doc /* Method: test. Inject transport orders from a simulated WMS and verify each is assigned to exactly one available AGV. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify fleetOrderAssignment;
            }
        }

        verification guideLessNavigationDemo {
            doc /* Method: demonstration. Run an AGV between pick-up and drop-off locations on a floor with no guide lines and verify arrival at target. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify guideLessNavigation;
            }
        }

        verification liftCapacityTest {
            doc /* Method: test. Lift and lower a standard EUR pallet loaded to 1,000 kg and verify successful operation. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify liftCapacity;
            }
        }

        verification aisleDirectionExclusionAnalysis {
            doc /* Method: analysis. Analyse the FleetManager aisle reservation logic and run simulations of opposing-direction requests to show no concurrent opposing occupancy. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify aisleDirectionExclusion;
            }
        }

        verification lowBatteryChargingTest {
            doc /* Method: test. Drain battery below 20 % and verify the AGV drives to a free charging station. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify lowBatteryCharging;
            }
        }

        verification completionReportingTest {
            doc /* Method: test. Complete transport orders and verify a completion report reaches the WMS for each. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify completionReporting;
            }
        }

        verification personStopDemonstration {
            doc /* Method: demonstration. Place a test person within 1 m in the direction of travel and verify the AGV stops before contact. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify personStopBeforeContact;
            }
        }

        verification speedLimitTest {
            doc /* Method: test. Measure maximum speed unloaded (<= 2 m/s) and loaded (<= 1.2 m/s). */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify loadDependentSpeedLimit;
            }
        }

        verification fleetThroughputTest {
            doc /* Method: test. Run a representative workload for one hour and verify at least 120 pallet movements are completed. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify fleetThroughput;
            }
        }

        verification palletPositioningAccuracyTest {
            doc /* Method: test. Place pallets at drop-off locations and measure positional error, verifying it is within ±10 mm. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify palletPositioningAccuracy;
            }
        }

        verification commLossSafeStopTest {
            doc /* Method: test. Interrupt communication during motion and verify the AGV stops safely and waits until reconnection. */
            subject sut : AgvPalletTransportSystem;
            objective {
                verify commLossSafeStop;
            }
        }
    }
}
```