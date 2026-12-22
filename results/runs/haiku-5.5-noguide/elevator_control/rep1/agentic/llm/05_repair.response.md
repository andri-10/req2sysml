```sysml
package ElevatorInstallationModel {

    // ---------------------------------------------------------------
    // Items exchanged across ports and connections
    // ---------------------------------------------------------------
    item def HallCall;
    item def CarCall;
    item def CarAssignment;
    item def FireRecall;
    item def MotionCommand;
    item def DoorCommand;
    item def LoadReading;
    item def FireSignal;
    item def SafetyTrip;
    item def IntercomCall;

    // ---------------------------------------------------------------
    // Port definitions
    // ---------------------------------------------------------------
    port def CallPort {
        ref item hallCall : HallCall;
        ref item carCall : CarCall;
    }

    port def DispatchPort {
        ref item carAssignment : CarAssignment;
        ref item fireRecall : FireRecall;
    }

    port def MotionCommandPort {
        ref item motionCommand : MotionCommand;
    }

    port def DoorCommandPort {
        ref item doorCommand : DoorCommand;
    }

    port def LoadSignalPort {
        ref item loadReading : LoadReading;
    }

    port def FireSignalPort {
        ref item fireSignal : FireSignal;
    }

    port def IntercomPort {
        ref item intercomCall : IntercomCall;
    }

    port def SafetyTripPort {
        ref item safetyTrip : SafetyTrip;
    }

    // ---------------------------------------------------------------
    // Interface definitions
    // ---------------------------------------------------------------
    interface def DispatchInterface {
        end groupSide : DispatchPort;
        end carSide : DispatchPort;
    }

    // ---------------------------------------------------------------
    // Requirements (IDs preserved as short names)
    // ---------------------------------------------------------------
    requirement <'EL-1.1'> hallCallAssignment {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
    }

    requirement <'EL-1.2'> carCallDirectionSequencing {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
    }

    requirement <'EL-1.3'> doorReopenOnObstruction {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
    }

    requirement <'EL-1.4'> overloadDepartureInhibit {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
    }

    requirement <'EL-1.5'> fireRecallOperation {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
    }

    requirement <'EL-1.6'> emergencyIntercomAccess {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
    }

    requirement <'EL-2.1'> peakHallCallWaitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        attribute averageHallWaitSeconds : ScalarValues::Real;
        require constraint { averageHallWaitSeconds <= 30 }
    }

    requirement <'EL-2.2'> levellingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        attribute levellingErrorMm : ScalarValues::Real;
        require constraint { levellingErrorMm <= 5 and levellingErrorMm >= -5 }
    }

    requirement <'EL-2.3'> accelerationLimit {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        attribute carAccelerationMs2 : ScalarValues::Real;
        require constraint { carAccelerationMs2 <= 1.0 }
    }

    requirement <'EL-2.4'> overspeedSafetyGear {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
    }

    requirement <'EL-2.5'> en81Compliance {
        doc /* The installation shall comply with EN 81-20. */
    }

    // ---------------------------------------------------------------
    // Component part definitions (internal to the installation)
    // ---------------------------------------------------------------
    part def GroupController {
        in port hallCallPort : CallPort;
        out port carDispatchPort : DispatchPort;
        in port fireSignalPort : FireSignalPort;
        attribute averageHallWaitLimit : ScalarValues::Real = 30;   // seconds (EL-2.1)
    }

    part def CarController {
        in port carCallPort : CallPort;
        in port dispatchPort : DispatchPort;
        out port motionCmdPort : MotionCommandPort;
        out port doorCmdPort : DoorCommandPort;
        in port loadPort : LoadSignalPort;
    }

    part def DriveUnit {
        in port motionCmdPort : MotionCommandPort;
        in port safetyTripPort : SafetyTripPort;
        attribute maxAcceleration : ScalarValues::Real = 1.0;      // m/s² (EL-2.3)
        attribute levellingTolerance : ScalarValues::Real = 5;     // mm (EL-2.2)
    }

    part def DoorController {
        in port doorCmdPort : DoorCommandPort;
    }

    part def LoadMonitor {
        out port loadPort : LoadSignalPort;
        attribute overloadThreshold : ScalarValues::Real = 110;    // % of rated load (EL-1.4)
    }

    part def SafetyGearAssembly {
        out port safetyTripPort : SafetyTripPort;
        attribute tripSpeedThreshold : ScalarValues::Real = 115;   // % of rated speed (EL-2.4)
    }

    part def EmergencyIntercom {
        inout port intercomPort : IntercomPort;
        attribute serviceCentreHours : ScalarValues::Integer = 24; // hours (EL-1.6)
    }

    // ---------------------------------------------------------------
    // Root system of interest
    // ---------------------------------------------------------------
    part def ElevatorInstallation {
        attribute complianceStandard : ScalarValues::String = "EN 81-20";   // EL-2.5

        part groupController : GroupController;
        part carController : CarController;
        part driveUnit : DriveUnit;
        part doorController : DoorController;
        part loadMonitor : LoadMonitor;
        part safetyGearAssembly : SafetyGearAssembly;
        part emergencyIntercom : EmergencyIntercom;

        interface carAssignments : DispatchInterface connect groupController.carDispatchPort to carController.dispatchPort;
        connection motionCommands connect carController.motionCmdPort to driveUnit.motionCmdPort;
        connection doorCommands connect carController.doorCmdPort to doorController.doorCmdPort;
        connection loadSignal connect loadMonitor.loadPort to carController.loadPort;
        connection safetyTripSignal connect safetyGearAssembly.safetyTripPort to driveUnit.safetyTripPort;
    }

    // ---------------------------------------------------------------
    // External actors (outside the boundary)
    // ---------------------------------------------------------------
    part def Passenger {
        out port callPort : CallPort;
        inout port intercomPort : IntercomPort;
    }

    part def FireAlarmSystem {
        out port fireSignalPort : FireSignalPort;
    }

    part def ServiceCentre {
        inout port intercomPort : IntercomPort;
    }

    // ---------------------------------------------------------------
    // System context: root installation plus external actors,
    // inter-system connections and requirement allocations
    // ---------------------------------------------------------------
    part def ElevatorInstallationContext {
        part elevatorInstallation : ElevatorInstallation;
        part passenger : Passenger;             // external
        part fireAlarmSystem : FireAlarmSystem; // external
        part serviceCentre : ServiceCentre;     // external

        connection hallCallRequests connect passenger.callPort to elevatorInstallation.groupController.hallCallPort;
        connection carCallRequests connect passenger.callPort to elevatorInstallation.carController.carCallPort;
        connection fireRecallSignal connect fireAlarmSystem.fireSignalPort to elevatorInstallation.groupController.fireSignalPort;
        connection passengerIntercom connect passenger.intercomPort to elevatorInstallation.emergencyIntercom.intercomPort;
        connection serviceCentreLink connect elevatorInstallation.emergencyIntercom.intercomPort to serviceCentre.intercomPort;

        satisfy hallCallAssignment by elevatorInstallation.groupController;
        satisfy carCallDirectionSequencing by elevatorInstallation.carController;
        satisfy doorReopenOnObstruction by elevatorInstallation.doorController;
        satisfy overloadDepartureInhibit by elevatorInstallation.loadMonitor;
        satisfy overloadDepartureInhibit by elevatorInstallation.carController;
        satisfy fireRecallOperation by elevatorInstallation.groupController;
        satisfy emergencyIntercomAccess by elevatorInstallation.emergencyIntercom;
        satisfy peakHallCallWaitingTime by elevatorInstallation.groupController;
        satisfy levellingAccuracy by elevatorInstallation.driveUnit;
        satisfy accelerationLimit by elevatorInstallation.driveUnit;
        satisfy overspeedSafetyGear by elevatorInstallation.safetyGearAssembly;
        satisfy en81Compliance by elevatorInstallation;
    }

    // ---------------------------------------------------------------
    // Verification cases (methods recorded in doc comments)
    // ---------------------------------------------------------------
    verification verifyHallCallAssignment {
        doc /* Method: test. Simulate multi-car hall call scenarios and confirm each call is assigned to the car with the lowest estimated arrival time. */
        subject groupController : GroupController;
        objective {
            verify hallCallAssignment;
        }
    }

    verification verifyCarCallDirectionSequencing {
        doc /* Method: test. Register car calls in both directions and confirm all calls in the current direction are served before reversal. */
        subject carController : CarController;
        objective {
            verify carCallDirectionSequencing;
        }
    }

    verification verifyDoorReopenOnObstruction {
        doc /* Method: test. Introduce an obstruction during door closing on a test rig and confirm the doors reopen. */
        subject doorController : DoorController;
        objective {
            verify doorReopenOnObstruction;
        }
    }

    verification verifyOverloadDepartureInhibit {
        doc /* Method: test. Apply loads of 105 % and 111 % of rated load and confirm departure is inhibited and overload is indicated above 110 %. */
        subject loadMonitor : LoadMonitor;
        objective {
            verify overloadDepartureInhibit;
        }
    }

    verification verifyFireRecall {
        doc /* Method: demonstration. Issue a fire signal with cars at various floors and confirm all cars reach the ground floor and park with doors open. */
        subject groupController : GroupController;
        objective {
            verify fireRecallOperation;
        }
    }

    verification verifyEmergencyIntercom {
        doc /* Method: demonstration. Activate the in-car intercom and confirm a two-way connection to the 24-hour service centre. */
        subject emergencyIntercom : EmergencyIntercom;
        objective {
            verify emergencyIntercomAccess;
        }
    }

    verification verifyPeakHallCallWaitingTime {
        doc /* Method: analysis. Simulate peak traffic profiles and confirm the average hall call waiting time does not exceed 30 seconds. */
        subject groupController : GroupController;
        objective {
            verify peakHallCallWaitingTime;
        }
    }

    verification verifyLevellingAccuracy {
        doc /* Method: test. Measure car position relative to the landing at multiple stops and confirm all stops fall within ±5 mm. */
        subject driveUnit : DriveUnit;
        objective {
            verify levellingAccuracy;
        }
    }

    verification verifyAccelerationLimit {
        doc /* Method: test. Record car acceleration over representative trips and confirm it never exceeds 1.0 m/s². */
        subject driveUnit : DriveUnit;
        objective {
            verify accelerationLimit;
        }
    }

    verification verifyOverspeedSafetyGear {
        doc /* Method: test. Apply an overspeed condition on a test rig and confirm the safety gear engages above 115 % of rated speed. */
        subject safetyGearAssembly : SafetyGearAssembly;
        objective {
            verify overspeedSafetyGear;
        }
    }

    verification verifyEn8120Compliance {
        doc /* Method: inspection. Review design documentation, type-examination records, and installation checklists against EN 81-20 clauses. */
        subject elevatorInstallation : ElevatorInstallation;
        objective {
            verify en81Compliance;
        }
    }
}
```