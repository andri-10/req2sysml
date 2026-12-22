```sysml
package ElevatorGroupControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def HallCall;
    item def FireSignal;
    item def ElevatorStatus;
    item def ServiceCall;

    port def HallCallPort {
        out item hallCall : HallCall;
    }
    port def FireSignalPort {
        out item fireSignal : FireSignal;
    }
    port def ElevatorDispatchPort {
        out item assignment : HallCall;
        in item status : ElevatorStatus;
    }
    port def ServiceCentrePort {
        out item serviceCall : ServiceCall;
    }

    // ---------------- Structure ----------------
    part def HallCallPanel {
        port callOut : HallCallPort;
    }

    part def FireAlarmSystem {
        port fireOut : FireSignalPort;
    }

    part def GroupController {
        port hallCallIn : ~HallCallPort;
        port fireIn : ~FireSignalPort;
        port dispatch1 : ElevatorDispatchPort;
        port dispatch2 : ElevatorDispatchPort;
        port dispatch3 : ElevatorDispatchPort;
        attribute averageWaitingTime : DurationValue;
    }

    part def DoorSystem {
        attribute obstructionDetected : Boolean;
    }

    part def SafetyGear;

    part def LoadSensor;

    part def Car {
        port dispatchPort : ~ElevatorDispatchPort;
        port intercom : ServiceCentrePort;
        part doorSystem : DoorSystem;
        part safetyGear : SafetyGear;
        part loadSensor : LoadSensor;
        attribute loadRatio : Real;
        attribute departureEnabled : Boolean;
        attribute overloadIndicated : Boolean;
        attribute speedRatio : Real;
        attribute acceleration : Real;
        attribute levelingError : LengthValue;
        attribute safetyGearEngaged : Boolean;
    }

    part def ElevatorGroupControlSystem {
        part groupController : GroupController;
        part car1 : Car;
        part car2 : Car;
        part car3 : Car;
        part hallCallPanels : HallCallPanel;
        part fireAlarm : FireAlarmSystem;

        connect hallCallPanels.callOut to groupController.hallCallIn;
        connect fireAlarm.fireOut to groupController.fireIn;
        connect groupController.dispatch1 to car1.dispatchPort;
        connect groupController.dispatch2 to car2.dispatchPort;
        connect groupController.dispatch3 to car3.dispatchPort;
    }

    part elevatorGroup : ElevatorGroupControlSystem;

    // ---------------- Requirements ----------------
    requirement <'EL-1.1'> hallCallAssignment {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
    }

    requirement <'EL-1.2'> carCallServiceDirection {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
    }

    requirement <'EL-1.3'> doorReopenOnObstruction {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
    }

    requirement <'EL-1.4'> overloadInhibit {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
        subject car : Car;
        attribute overloadLimit : Real = 1.10;
        require constraint {
            (car.loadRatio > overloadLimit) implies (not car.departureEnabled and car.overloadIndicated)
        }
    }

    requirement <'EL-1.5'> fireRecall {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
    }

    requirement <'EL-1.6'> serviceCentreIntercom {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
    }

    requirement <'EL-2.1'> hallCallWaitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        subject controller : GroupController;
        attribute maxAverageWait : DurationValue = 30 [s];
        require constraint {
            controller.averageWaitingTime <= maxAverageWait
        }
    }

    requirement <'EL-2.2'> levelingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        subject car : Car;
        attribute levelingTolerance : LengthValue = 0.005 [m];
        require constraint {
            car.levelingError <= levelingTolerance and car.levelingError >= -levelingTolerance
        }
    }

    requirement <'EL-2.3'> accelerationLimit {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        subject car : Car;
        attribute maxAcceleration : Real = 1.0;
        require constraint {
            car.acceleration <= maxAcceleration
        }
    }

    requirement <'EL-2.4'> overspeedSafetyGear {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
        subject car : Car;
        attribute overspeedLimit : Real = 1.15;
        require constraint {
            (car.speedRatio > overspeedLimit) implies car.safetyGearEngaged
        }
    }

    requirement <'EL-2.5'> en81Compliance {
        doc /* The installation shall comply with EN 81-20. */
    }

    // ---------------- Satisfaction ----------------
    satisfy hallCallAssignment by elevatorGroup.groupController;

    satisfy carCallServiceDirection by elevatorGroup.car1;
    satisfy carCallServiceDirection by elevatorGroup.car2;
    satisfy carCallServiceDirection by elevatorGroup.car3;

    satisfy doorReopenOnObstruction by elevatorGroup.car1.doorSystem;
    satisfy doorReopenOnObstruction by elevatorGroup.car2.doorSystem;
    satisfy doorReopenOnObstruction by elevatorGroup.car3.doorSystem;

    satisfy overloadInhibit by elevatorGroup.car1;
    satisfy overloadInhibit by elevatorGroup.car2;
    satisfy overloadInhibit by elevatorGroup.car3;

    satisfy fireRecall by elevatorGroup.groupController;
    satisfy fireRecall by elevatorGroup.car1;
    satisfy fireRecall by elevatorGroup.car2;
    satisfy fireRecall by elevatorGroup.car3;

    satisfy serviceCentreIntercom by elevatorGroup.car1.intercom;
    satisfy serviceCentreIntercom by elevatorGroup.car2.intercom;
    satisfy serviceCentreIntercom by elevatorGroup.car3.intercom;

    satisfy hallCallWaitingTime by elevatorGroup.groupController;

    satisfy levelingAccuracy by elevatorGroup.car1;
    satisfy levelingAccuracy by elevatorGroup.car2;
    satisfy levelingAccuracy by elevatorGroup.car3;

    satisfy accelerationLimit by elevatorGroup.car1;
    satisfy accelerationLimit by elevatorGroup.car2;
    satisfy accelerationLimit by elevatorGroup.car3;

    satisfy overspeedSafetyGear by elevatorGroup.car1.safetyGear;
    satisfy overspeedSafetyGear by elevatorGroup.car2.safetyGear;
    satisfy overspeedSafetyGear by elevatorGroup.car3.safetyGear;

    satisfy en81Compliance by elevatorGroup;

    // ---------------- Verification ----------------
    verification hallCallTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify hallCallAssignment;
            verify hallCallWaitingTime;
        }
    }

    verification carMotionTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify levelingAccuracy;
            verify accelerationLimit;
            verify overspeedSafetyGear;
        }
    }

    verification loadAndDoorTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify overloadInhibit;
            verify doorReopenOnObstruction;
        }
    }

    verification serviceAndDirectionTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify carCallServiceDirection;
            verify serviceCentreIntercom;
        }
    }

    verification fireAndComplianceTest {
        subject testSubject : ElevatorGroupControlSystem;
        objective {
            verify fireRecall;
            verify en81Compliance;
        }
    }
}
```