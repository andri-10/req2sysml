```sysml
package ElevatorInstallationModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def FireSignal;
    item def CarAssignment;
    item def HallCall;
    item def MotionCommand;
    item def DoorCommand;
    item def LoadStatus;
    item def SpeedSignal;
    item def IntercomCall;

    // ---------------- Port definitions ----------------
    port def FireSignalPort {
        out item fireSignal : FireSignal;
    }
    port def DispatchPort {
        out item carAssignment : CarAssignment;
    }
    port def HallCallPort {
        out item hallCall : HallCall;
    }
    port def MotionPort {
        out item motionCommand : MotionCommand;
    }
    port def DoorCommandPort {
        out item doorCommand : DoorCommand;
    }
    port def LoadStatusPort {
        out item loadStatus : LoadStatus;
    }
    port def SpeedPort {
        out item speedSignal : SpeedSignal;
    }
    port def IntercomPort {
        inout item intercomCall : IntercomCall;
    }

    // ---------------- Component definitions ----------------
    part def ElevatorGroupController {
        port fireRecallPort : ~FireSignalPort;
        port dispatchPort : DispatchPort;
        port hallCallPort : ~HallCallPort;

        attribute waitingTimeLimit : DurationValue = 30 [s];
        attribute averageWaitingTime : DurationValue;
    }

    part def CarController {
        port dispatchPort : ~DispatchPort;
        port motionPort : MotionPort;
        port doorCommandPort : DoorCommandPort;
        port loadStatusPort : ~LoadStatusPort;
    }

    part def DriveSystem {
        port motionPort : ~MotionPort;
        port speedPort : SpeedPort;

        attribute levelingTolerance : LengthValue = 0.005 [m];
        attribute levelingDeviation : LengthValue;
        // Acceleration limit in m/s^2 (unit symbol not predefined; value is unitless Real)
        attribute maxAcceleration : Real = 1.0;
        attribute carAcceleration : Real;
    }

    part def DoorSystem {
        port doorCommandPort : ~DoorCommandPort;
    }

    part def LoadMonitor {
        port loadStatusPort : LoadStatusPort;

        // Percentages are unitless Real values
        attribute overloadThreshold : Real = 110;
        attribute carLoadPercent : Real;
        attribute overloadIndicated : Boolean;
    }

    part def SafetyGear {
        port speedPort : ~SpeedPort;

        attribute overspeedTripThreshold : Real = 115;
        attribute carSpeedPercent : Real;
        attribute gearEngaged : Boolean;
    }

    part def EmergencyIntercom {
        port intercomPort : IntercomPort;
    }

    part def ElevatorCar {
        part carController : CarController;
        part driveSystem : DriveSystem;
        part doorSystem : DoorSystem;
        part loadMonitor : LoadMonitor;
        part safetyGear : SafetyGear;
        part emergencyIntercom : EmergencyIntercom;

        connect carController.motionPort to driveSystem.motionPort;
        connect carController.doorCommandPort to doorSystem.doorCommandPort;
        connect loadMonitor.loadStatusPort to carController.loadStatusPort;
        connect driveSystem.speedPort to safetyGear.speedPort;
    }

    part def ElevatorInstallation {
        part elevatorGroupController : ElevatorGroupController;
        // Architecture multiplicity is 1..*; a single representative car instance is modelled here
        part elevatorCar : ElevatorCar;

        connect elevatorGroupController.dispatchPort to elevatorCar.carController.dispatchPort;
    }

    part def FireAlarmSystem {
        port fireSignalPort : FireSignalPort;
    }

    part def ServiceCentre {
        port intercomPort : IntercomPort;
    }

    part def ElevatorSystemContext {
        part elevatorInstallation : ElevatorInstallation;
        part fireAlarmSystem : FireAlarmSystem;
        part serviceCentre : ServiceCentre;

        connect fireAlarmSystem.fireSignalPort to elevatorInstallation.elevatorGroupController.fireRecallPort;
        connect elevatorInstallation.elevatorCar.emergencyIntercom.intercomPort to serviceCentre.intercomPort;
    }

    part elevatorSystem : ElevatorSystemContext;

    // ---------------- Requirements ----------------
    requirement <'EL-1.1'> hallCallAssignment {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
    }

    requirement <'EL-1.2'> carCallDirection {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
    }

    requirement <'EL-1.3'> doorReopenOnObstruction {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
    }

    requirement <'EL-1.4'> overloadInhibit {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
        subject loadMonitor : LoadMonitor;
        require constraint {
            loadMonitor.carLoadPercent > loadMonitor.overloadThreshold implies loadMonitor.overloadIndicated
        }
    }

    requirement <'EL-1.5'> fireRecall {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
    }

    requirement <'EL-1.6'> emergencyIntercomAccess {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
    }

    requirement <'EL-2.1'> peakHallCallWaitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        subject controller : ElevatorGroupController;
        require constraint {
            controller.averageWaitingTime <= controller.waitingTimeLimit
        }
    }

    requirement <'EL-2.2'> levelingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        subject drive : DriveSystem;
        require constraint {
            drive.levelingDeviation <= drive.levelingTolerance
        }
    }

    requirement <'EL-2.3'> carAccelerationLimit {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        subject drive : DriveSystem;
        require constraint {
            drive.carAcceleration <= drive.maxAcceleration
        }
    }

    requirement <'EL-2.4'> overspeedSafetyGear {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
        subject gear : SafetyGear;
        require constraint {
            gear.carSpeedPercent > gear.overspeedTripThreshold implies gear.gearEngaged
        }
    }

    requirement <'EL-2.5'> en81Compliance {
        doc /* The installation shall comply with EN 81-20. */
    }

    // ---------------- Satisfaction ----------------
    satisfy hallCallAssignment by elevatorSystem.elevatorInstallation.elevatorGroupController;
    satisfy carCallDirection by elevatorSystem.elevatorInstallation.elevatorCar.carController;
    satisfy doorReopenOnObstruction by elevatorSystem.elevatorInstallation.elevatorCar.doorSystem;
    satisfy overloadInhibit by elevatorSystem.elevatorInstallation.elevatorCar.loadMonitor;
    satisfy fireRecall by elevatorSystem.elevatorInstallation.elevatorGroupController;
    satisfy emergencyIntercomAccess by elevatorSystem.elevatorInstallation.elevatorCar.emergencyIntercom;
    satisfy peakHallCallWaitingTime by elevatorSystem.elevatorInstallation.elevatorGroupController;
    satisfy levelingAccuracy by elevatorSystem.elevatorInstallation.elevatorCar.driveSystem;
    satisfy carAccelerationLimit by elevatorSystem.elevatorInstallation.elevatorCar.driveSystem;
    satisfy overspeedSafetyGear by elevatorSystem.elevatorInstallation.elevatorCar.safetyGear;
    satisfy en81Compliance by elevatorSystem.elevatorInstallation;

    // ---------------- Verification ----------------
    // Method: test
    verification hallCallAssignmentTest {
        doc /* Inject hall calls with known car positions and verify each is assigned to the car with the minimum estimated arrival time. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify hallCallAssignment;
        }
    }

    // Method: test
    verification carCallDirectionTest {
        doc /* Register car and hall calls in both directions and verify all car calls in the current direction are served before reversal. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify carCallDirection;
        }
    }

    // Method: test
    verification doorObstructionTest {
        doc /* Place an obstruction in the door path during closing and verify the doors reopen. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify doorReopenOnObstruction;
        }
    }

    // Method: test
    verification overloadInhibitTest {
        doc /* Load the car at 100 %, 110 %, and 111 % of rated load and verify departure is inhibited and the overload indicator is shown above 110 %. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify overloadInhibit;
        }
    }

    // Method: demonstration
    verification fireRecallTest {
        doc /* Issue a fire signal with cars at various floors and verify all cars reach the ground floor and park with doors open. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify fireRecall;
        }
    }

    // Method: demonstration
    verification intercomCallTest {
        doc /* Press the car intercom and verify a voice connection is established with the 24-hour service centre. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify emergencyIntercomAccess;
        }
    }

    // Method: analysis
    verification peakWaitingTimeAnalysis {
        doc /* Simulate peak-traffic hall-call arrivals with the group controller algorithm and verify the mean hall-call waiting time is at most 30 s. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify peakHallCallWaitingTime;
        }
    }

    // Method: test
    verification levelingAccuracyMeasurement {
        doc /* Measure car stopping position relative to the landing across repeated stops and verify deviation is within ±5 mm. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify levelingAccuracy;
        }
    }

    // Method: test
    verification accelerationMeasurement {
        doc /* Instrument the car during full-speed runs and verify peak acceleration does not exceed 1.0 m/s². */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify carAccelerationLimit;
        }
    }

    // Method: test
    verification overspeedTripTest {
        doc /* Drive the car above 115 % of rated speed in a controlled test and verify the safety gear engages. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify overspeedSafetyGear;
        }
    }

    // Method: inspection
    verification en81ComplianceInspection {
        doc /* Review the installation documentation and conduct site inspection against each clause of EN 81-20, with a notified-body sign-off. */
        subject testSubject : ElevatorSystemContext;
        objective {
            verify en81Compliance;
        }
    }
}
```