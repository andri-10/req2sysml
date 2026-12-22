```sysml
package ElevatorGroupControlSystem {
    import ScalarValues::*;

    // ===== Port definitions =====
    port def HallCallPort {
        out attribute floor : Integer;
        out attribute direction : Integer; // +1 up, -1 down
    }
    port def DispatchPort {
        out attribute assignedHallCallFloor : Integer;
        out attribute fireRecall : Boolean;
        in attribute estimatedArrivalTimeS : Real;
        in attribute currentFloor : Integer;
    }
    port def FireSignalPort {
        out attribute fireSignal : Boolean;
    }
    port def IntercomLinePort {
        out attribute audioActive : Boolean;
    }

    // ===== Part definitions =====
    part def FireAlarmSystem {
        port fireOut : FireSignalPort;
    }
    part def ServiceCentre {
        attribute availableHours : Integer = 24;
        port intercomLine : ~IntercomLinePort;
    }
    part def EmergencyIntercom {
        port line : IntercomLinePort;
    }
    part def Door {
        attribute obstructionDetected : Boolean;
        attribute closing : Boolean;
        attribute open : Boolean;
        attribute reopened : Boolean;
    }
    part def LoadSensor {
        attribute loadPercentOfRated : Real;
    }
    part def SafetyGear {
        attribute tripSpeedPercentOfRated : Real = 115;
        attribute engaged : Boolean;
    }
    part def Elevator {
        attribute carSpeedPercentOfRated : Real;
        attribute accelerationMps2 : Real;
        attribute levellingErrorMm : Real;
        attribute loadPercentOfRated : Real;
        attribute departInhibited : Boolean;
        attribute overloadIndicated : Boolean;
        attribute registeredCarCallsInDirection : Integer;
        attribute reversing : Boolean;
        attribute atGroundFloor : Boolean;
        attribute parked : Boolean;
        attribute estimatedArrivalTimeS : Real;
        attribute intercomUsable : Boolean;
        port dispatchPort : ~DispatchPort;
        part door : Door;
        part loadSensor : LoadSensor;
        part safetyGear : SafetyGear;
        part intercom : EmergencyIntercom;
    }
    part def GroupController {
        attribute fireSignalReceived : Boolean;
        port fireIn : ~FireSignalPort;
        port dispatchPorts : DispatchPort[3];
    }
    part def ElevatorGroupSystem {
        attribute averageHallCallWaitTimeS : Real;
        attribute peakTraffic : Boolean;
        attribute compliesWithEN81_20 : Boolean;
        attribute assignedToShortestETA : Boolean;
        part groupController : GroupController;
        part elevators : Elevator[3];
        part fireAlarm : FireAlarmSystem;
        part serviceCentre : ServiceCentre;

        connection fireLink connect fireAlarm.fireOut to groupController.fireIn;
        connection dispatch1 connect groupController.dispatchPorts[1] to elevators[1].dispatchPort;
        connection dispatch2 connect groupController.dispatchPorts[2] to elevators[2].dispatchPort;
        connection dispatch3 connect groupController.dispatchPorts[3] to elevators[3].dispatchPort;
        connection intercomLink1 connect elevators[1].intercom.line to serviceCentre.intercomLine;
    }

    // ===== Requirements =====
    requirement <'EL-1.1'> assignHallCall {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
        subject sys : ElevatorGroupSystem;
        require constraint { sys.assignedToShortestETA }
    }
    requirement <'EL-1.2'> serveCarCallsBeforeReversing {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
        subject elev : Elevator;
        require constraint { elev.reversing implies elev.registeredCarCallsInDirection == 0 }
    }
    requirement <'EL-1.3'> reopenOnObstruction {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
        subject elev : Elevator;
        require constraint { (elev.door.closing and elev.door.obstructionDetected) implies elev.door.reopened }
    }
    requirement <'EL-1.4'> overloadInhibit {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
        subject elev : Elevator;
        require constraint { elev.loadPercentOfRated > 110 implies (elev.departInhibited and elev.overloadIndicated) }
    }
    requirement <'EL-1.5'> fireRecall {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
        subject sys : ElevatorGroupSystem;
        require constraint {
            sys.groupController.fireSignalReceived implies
                (sys.elevators->forAll { in e : Elevator; e.atGroundFloor and e.parked and e.door.open })
        }
    }
    requirement <'EL-1.6'> emergencyIntercom {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
        subject elev : Elevator;
        require constraint { elev.intercomUsable }
    }
    requirement <'EL-2.1'> waitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        subject sys : ElevatorGroupSystem;
        require constraint { sys.peakTraffic implies sys.averageHallCallWaitTimeS <= 30 }
    }
    requirement <'EL-2.2'> levellingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        subject elev : Elevator;
        require constraint { elev.levellingErrorMm <= 5 and elev.levellingErrorMm >= -5 }
    }
    requirement <'EL-2.3'> accelerationLimit {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        subject elev : Elevator;
        require constraint { elev.accelerationMps2 <= 1.0 }
    }
    requirement <'EL-2.4'> safetyGearEngagement {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
        subject elev : Elevator;
        require constraint { elev.carSpeedPercentOfRated > 115 implies elev.safetyGear.engaged }
    }
    requirement <'EL-2.5'> standardCompliance {
        doc /* The installation shall comply with EN 81-20. */
        subject sys : ElevatorGroupSystem;
        require constraint { sys.compliesWithEN81_20 }
    }

    // ===== System usage and satisfaction =====
    part elevatorGroupSystem : ElevatorGroupSystem {
        satisfy assignHallCall by elevatorGroupSystem.groupController;
        satisfy serveCarCallsBeforeReversing by elevatorGroupSystem.elevators;
        satisfy reopenOnObstruction by elevatorGroupSystem.elevators;
        satisfy overloadInhibit by elevatorGroupSystem.elevators;
        satisfy fireRecall by elevatorGroupSystem;
        satisfy emergencyIntercom by elevatorGroupSystem.elevators;
        satisfy waitingTime by elevatorGroupSystem;
        satisfy levellingAccuracy by elevatorGroupSystem.elevators;
        satisfy accelerationLimit by elevatorGroupSystem.elevators;
        satisfy safetyGearEngagement by elevatorGroupSystem.elevators;
        satisfy standardCompliance by elevatorGroupSystem;
    }

    // ===== Verification cases =====
    verification def VerifyAssignHallCall {
        subject sys : ElevatorGroupSystem;
        objective { verify assignHallCall; }
    }
    verification def VerifyServeCarCalls {
        subject elev : Elevator;
        objective { verify serveCarCallsBeforeReversing; }
    }
    verification def VerifyReopenOnObstruction {
        subject elev : Elevator;
        objective { verify reopenOnObstruction; }
    }
    verification def VerifyOverloadInhibit {
        subject elev : Elevator;
        objective { verify overloadInhibit; }
    }
    verification def VerifyFireRecall {
        subject sys : ElevatorGroupSystem;
        objective { verify fireRecall; }
    }
    verification def VerifyEmergencyIntercom {
        subject elev : Elevator;
        objective { verify emergencyIntercom; }
    }
    verification def VerifyWaitingTime {
        subject sys : ElevatorGroupSystem;
        objective { verify waitingTime; }
    }
    verification def VerifyLevellingAccuracy {
        subject elev : Elevator;
        objective { verify levellingAccuracy; }
    }
    verification def VerifyAccelerationLimit {
        subject elev : Elevator;
        objective { verify accelerationLimit; }
    }
    verification def VerifySafetyGear {
        subject elev : Elevator;
        objective { verify safetyGearEngagement; }
    }
    verification def VerifyStandardCompliance {
        subject sys : ElevatorGroupSystem;
        objective { verify standardCompliance; }
    }
}
```