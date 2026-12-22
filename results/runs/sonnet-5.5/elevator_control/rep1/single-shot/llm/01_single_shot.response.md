```sysml
package ElevatorGroupControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def HallCall;
    item def CarCall;
    item def AssignmentCommand;
    item def FireSignal;
    item def DoorCommand;
    item def ObstructionSignal;
    item def LoadSignal;
    item def OverloadIndication;
    item def AudioChannel;
    item def MotionCommand;

    // ---------------- Ports ----------------
    port def HallCallPort { out item call : HallCall; }
    port def AssignmentPort { out item assignment : AssignmentCommand; }
    port def FireSignalPort { out item fire : FireSignal; }
    port def DoorCommandPort { out item doorCmd : DoorCommand; }
    port def ObstructionPort { out item obstruction : ObstructionSignal; }
    port def LoadPort { out item load : LoadSignal; }
    port def IntercomPort { out item audio : AudioChannel; }

    // ---------------- Structure ----------------
    part def HallCallPanel {
        port callOut : HallCallPort;
    }
    part def FireAlarmInterface {
        port fireOut : FireSignalPort;
    }
    part def GroupController {
        port hallCallIn : ~HallCallPort;
        port assignmentOut : AssignmentPort;
        port fireIn : ~FireSignalPort;
        attribute averagePeakWaitingTime : DurationValue;
        attribute assignsShortestEstimatedArrival : Boolean;
    }
    part def DoorSystem {
        port doorCmdIn : ~DoorCommandPort;
        port obstructionOut : ObstructionPort;
        attribute reopensOnObstruction : Boolean;
    }
    part def LoadSensor {
        port loadOut : LoadPort;
        attribute ratedLoad : MassValue;
    }
    part def DriveSystem {
        attribute maxAcceleration : AccelerationValue;
        attribute levelingAccuracy : LengthValue;
        attribute ratedSpeed : SpeedValue;
    }
    part def SafetyGear {
        attribute engageSpeedRatio : Real;
        attribute ratedSpeed : SpeedValue;
    }
    part def EmergencyIntercom {
        port audioOut : IntercomPort;
        attribute connectsToServiceCentre : Boolean;
        attribute serviceCentreAvailabilityHours : Real;
    }
    part def ElevatorCar {
        port assignmentIn : ~AssignmentPort;
        port fireIn : ~FireSignalPort;
        port doorCmdOut : DoorCommandPort;
        port obstructionIn : ~ObstructionPort;
        port loadIn : ~LoadPort;
        attribute overloadThresholdRatio : Real;
        attribute carLoadRatio : Real;
        attribute departureInhibitedOnOverload : Boolean;
        attribute overloadIndicated : Boolean;
        attribute servesCarCallsBeforeReversing : Boolean;
        attribute parksAtGroundWithDoorsOpenOnFire : Boolean;
        attribute standardsCompliance : String;
        part doors : DoorSystem;
        part loadSensor : LoadSensor;
        part drive : DriveSystem;
        part safetyGear : SafetyGear;
        part intercom : EmergencyIntercom;

        connect doorCmdOut to doors.doorCmdIn;
        connect doors.obstructionOut to obstructionIn;
        connect loadSensor.loadOut to loadIn;
    }
    part def ElevatorGroupControlSystem {
        part hallPanel : HallCallPanel;
        part fireInterface : FireAlarmInterface;
        part groupController : GroupController;
        part elevator1 : ElevatorCar;
        part elevator2 : ElevatorCar;
        part elevator3 : ElevatorCar;

        connect hallPanel.callOut to groupController.hallCallIn;
        connect fireInterface.fireOut to groupController.fireIn;
        connect groupController.assignmentOut to elevator1.assignmentIn;
        connect groupController.assignmentOut to elevator2.assignmentIn;
        connect groupController.assignmentOut to elevator3.assignmentIn;
        connect fireInterface.fireOut to elevator1.fireIn;
        connect fireInterface.fireOut to elevator2.fireIn;
        connect fireInterface.fireOut to elevator3.fireIn;
    }

    part elevatorGroupControlSystem : ElevatorGroupControlSystem;

    // ---------------- Requirements ----------------
    requirement <'EL-1.1'> assignHallCallShortestArrival {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
        subject groupController : GroupController;
        require constraint { groupController.assignsShortestEstimatedArrival == true }
    }

    requirement <'EL-1.2'> serveCarCallsBeforeReversing {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
        subject elevator : ElevatorCar;
        require constraint { elevator.servesCarCallsBeforeReversing == true }
    }

    requirement <'EL-1.3'> reopenDoorsOnObstruction {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
        subject doors : DoorSystem;
        require constraint { doors.reopensOnObstruction == true }
    }

    requirement <'EL-1.4'> overloadPreventsDeparture {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
        subject elevator : ElevatorCar;
        attribute overloadLimit : Real = 1.10;
        require constraint {
            elevator.carLoadRatio > overloadLimit implies
                (elevator.departureInhibitedOnOverload == true and elevator.overloadIndicated == true)
        }
    }

    requirement <'EL-1.5'> fireRecallToGround {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
        subject elevator : ElevatorCar;
        require constraint { elevator.parksAtGroundWithDoorsOpenOnFire == true }
    }

    requirement <'EL-1.6'> emergencyIntercomService {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
        subject intercom : EmergencyIntercom;
        attribute requiredAvailabilityHours : Real = 24;
        require constraint {
            intercom.connectsToServiceCentre == true and
            intercom.serviceCentreAvailabilityHours >= requiredAvailabilityHours
        }
    }

    requirement <'EL-2.1'> peakWaitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        subject groupController : GroupController;
        attribute maxAverageWaitingTime : DurationValue = 30 [s];
        require constraint { groupController.averagePeakWaitingTime <= maxAverageWaitingTime }
    }

    requirement <'EL-2.2'> levelingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        subject drive : DriveSystem;
        attribute maxLevelingError : LengthValue = 0.005 [m];
        require constraint { drive.levelingAccuracy <= maxLevelingError }
    }

    requirement <'EL-2.3'> comfortAcceleration {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        subject drive : DriveSystem;
        attribute maxAllowedAcceleration : AccelerationValue = 1.0 [m/s^2];
        require constraint { drive.maxAcceleration <= maxAllowedAcceleration }
    }

    requirement <'EL-2.4'> safetyGearEngagement {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
        subject safetyGear : SafetyGear;
        attribute maxEngageRatio : Real = 1.15;
        require constraint { safetyGear.engageSpeedRatio <= maxEngageRatio }
    }

    requirement <'EL-2.5'> standardCompliance {
        doc /* The installation shall comply with EN 81-20. */
        subject elevator : ElevatorCar;
        attribute requiredStandard : String = "EN 81-20";
        require constraint { elevator.standardsCompliance == requiredStandard }
    }

    // ---------------- Satisfaction ----------------
    satisfy assignHallCallShortestArrival by elevatorGroupControlSystem.groupController;
    satisfy serveCarCallsBeforeReversing by elevatorGroupControlSystem.elevator1;
    satisfy serveCarCallsBeforeReversing by elevatorGroupControlSystem.elevator2;
    satisfy serveCarCallsBeforeReversing by elevatorGroupControlSystem.elevator3;
    satisfy reopenDoorsOnObstruction by elevatorGroupControlSystem.elevator1.doors;
    satisfy reopenDoorsOnObstruction by elevatorGroupControlSystem.elevator2.doors;
    satisfy reopenDoorsOnObstruction by elevatorGroupControlSystem.elevator3.doors;
    satisfy overloadPreventsDeparture by elevatorGroupControlSystem.elevator1;
    satisfy overloadPreventsDeparture by elevatorGroupControlSystem.elevator2;
    satisfy overloadPreventsDeparture by elevatorGroupControlSystem.elevator3;
    satisfy fireRecallToGround by elevatorGroupControlSystem.groupController;
    satisfy fireRecallToGround by elevatorGroupControlSystem.elevator1;
    satisfy fireRecallToGround by elevatorGroupControlSystem.elevator2;
    satisfy fireRecallToGround by elevatorGroupControlSystem.elevator3;
    satisfy emergencyIntercomService by elevatorGroupControlSystem.elevator1.intercom;
    satisfy emergencyIntercomService by elevatorGroupControlSystem.elevator2.intercom;
    satisfy emergencyIntercomService by elevatorGroupControlSystem.elevator3.intercom;
    satisfy peakWaitingTime by elevatorGroupControlSystem.groupController;
    satisfy levelingAccuracy by elevatorGroupControlSystem.elevator1.drive;
    satisfy levelingAccuracy by elevatorGroupControlSystem.elevator2.drive;
    satisfy levelingAccuracy by elevatorGroupControlSystem.elevator3.drive;
    satisfy comfortAcceleration by elevatorGroupControlSystem.elevator1.drive;
    satisfy comfortAcceleration by elevatorGroupControlSystem.elevator2.drive;
    satisfy comfortAcceleration by elevatorGroupControlSystem.elevator3.drive;
    satisfy safetyGearEngagement by elevatorGroupControlSystem.elevator1.safetyGear;
    satisfy safetyGearEngagement by elevatorGroupControlSystem.elevator2.safetyGear;
    satisfy safetyGearEngagement by elevatorGroupControlSystem.elevator3.safetyGear;
    satisfy standardCompliance by elevatorGroupControlSystem.elevator1;
    satisfy standardCompliance by elevatorGroupControlSystem.elevator2;
    satisfy standardCompliance by elevatorGroupControlSystem.elevator3;

    // ---------------- Verification ----------------
    verification def GroupControlTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify assignHallCallShortestArrival;
            verify fireRecallToGround;
            verify peakWaitingTime;
        }
    }
    verification groupControlTest : GroupControlTest;

    verification def ElevatorOperationTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify serveCarCallsBeforeReversing;
            verify reopenDoorsOnObstruction;
            verify overloadPreventsDeparture;
        }
    }
    verification elevatorOperationTest : ElevatorOperationTest;

    verification def IntercomTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify emergencyIntercomService;
        }
    }
    verification intercomTest : IntercomTest;

    verification def RideQualityTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify levelingAccuracy;
            verify comfortAcceleration;
        }
    }
    verification rideQualityTest : RideQualityTest;

    verification def SafetyGearTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify safetyGearEngagement;
        }
    }
    verification safetyGearTest : SafetyGearTest;

    verification def ComplianceInspection {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify standardCompliance;
        }
    }
    verification complianceInspection : ComplianceInspection;
}
```