```sysml
package ElevatorGroupControl {

	doc /* Elevator group control system: three passenger elevators in a ten-storey office building.
	 * The building fire alarm system is external and provides a fire signal. */

	// ---------- Items and ports ----------

	item def ControlMessage;

	port def SignalPort {
		inout item signal : ControlMessage;
	}

	// ---------- Part definitions ----------

	part def Building {
		attribute numberOfStoreys : Integer = 10;
	}

	part def FireAlarmSystem {
		port firePort : SignalPort;
	}

	part def ServiceCentre {
		attribute available24h : Boolean = true;
		port servicePort : SignalPort;
	}

	part def Door {
		attribute obstructionDetected : Boolean;
		attribute closing : Boolean;
		attribute reopening : Boolean;
	}

	part def Drive {
		attribute accelerationMps2 : Real;   // magnitude, m/s^2
	}

	part def EmergencyIntercom {
		attribute callActive : Boolean;
		attribute serviceCentreConnected : Boolean;
		port servicePort : SignalPort;
	}

	part def Car {
		attribute ratedLoadKg : Real = 630.0;      // kg
		attribute carLoadKg : Real;                // kg
		attribute ratedSpeedMps : Real = 1.6;      // m/s
		attribute speedMps : Real;                 // m/s
		attribute levelingErrorMm : Real;          // mm
		attribute departureInhibited : Boolean;
		attribute overloadIndicator : Boolean;
		attribute safetyGearEngaged : Boolean;
		part door : Door;
		part drive : Drive;
		part intercom : EmergencyIntercom;
	}

	part def Elevator {
		attribute reversing : Boolean;
		attribute pendingCarCallsInDirection : Integer;
		port groupPort : SignalPort;
		part car : Car;
	}

	part def ElevatorGroupController {
		attribute assignedElevatorId : Integer;
		attribute minEtaElevatorId : Integer;
		attribute fireSignalActive : Boolean;
		attribute allCarsAtGroundFloor : Boolean;
		attribute allDoorsOpen : Boolean;
		attribute peakTraffic : Boolean;
		attribute avgHallWaitSec : Real;
		port firePort : SignalPort;
		port toElevator1 : SignalPort;
		port toElevator2 : SignalPort;
		port toElevator3 : SignalPort;
	}

	part def ElevatorGroupControlSystem {
		attribute complianceEN8120Verified : Boolean;

		part building : Building;
		part fireAlarm : FireAlarmSystem;
		part serviceCentre : ServiceCentre;
		part groupController : ElevatorGroupController;
		part elevator1 : Elevator;
		part elevator2 : Elevator;
		part elevator3 : Elevator;

		connect fireAlarm.firePort to groupController.firePort;
		connect groupController.toElevator1 to elevator1.groupPort;
		connect groupController.toElevator2 to elevator2.groupPort;
		connect groupController.toElevator3 to elevator3.groupPort;
		connect elevator1.car.intercom.servicePort to serviceCentre.servicePort;
		connect elevator2.car.intercom.servicePort to serviceCentre.servicePort;
		connect elevator3.car.intercom.servicePort to serviceCentre.servicePort;
	}

	// ---------- System usage ----------

	part elevatorGroupSystem : ElevatorGroupControlSystem;

	// ---------- Requirements ----------

	requirement <'EL-1.1'> hallCallAssignment {
		doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
		subject controller : ElevatorGroupController;
		require constraint { controller.assignedElevatorId == controller.minEtaElevatorId }
	}

	requirement <'EL-1.2'> serveCarCallsBeforeReversing {
		doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
		subject elevator : Elevator;
		require constraint { elevator.reversing implies elevator.pendingCarCallsInDirection == 0 }
	}

	requirement <'EL-1.3'> doorReopenOnObstruction {
		doc /* The doors shall reopen when an obstruction is detected while closing. */
		subject door : Door;
		require constraint { (door.obstructionDetected and door.closing) implies door.reopening }
	}

	requirement <'EL-1.4'> overloadDepartureInhibit {
		doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
		subject car : Car;
		require constraint {
			(car.carLoadKg > 1.10 * car.ratedLoadKg) implies (car.departureInhibited and car.overloadIndicator)
		}
	}

	requirement <'EL-1.5'> fireRecall {
		doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
		subject controller : ElevatorGroupController;
		require constraint {
			controller.fireSignalActive implies (controller.allCarsAtGroundFloor and controller.allDoorsOpen)
		}
	}

	requirement <'EL-1.6'> intercomServiceAccess {
		doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
		subject intercom : EmergencyIntercom;
		require constraint { intercom.callActive implies intercom.serviceCentreConnected }
	}

	requirement <'EL-2.1'> peakHallWaitTime {
		doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
		subject controller : ElevatorGroupController;
		require constraint { controller.peakTraffic implies controller.avgHallWaitSec <= 30.0 }
	}

	requirement <'EL-2.2'> levelingAccuracy {
		doc /* The car shall stop level with the landing within ±5 mm. */
		subject car : Car;
		require constraint { car.levelingErrorMm <= 5.0 and car.levelingErrorMm >= -5.0 }
	}

	requirement <'EL-2.3'> accelerationLimit {
		doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
		subject drive : Drive;
		require constraint { drive.accelerationMps2 <= 1.0 }
	}

	requirement <'EL-2.4'> safetyGearOverspeed {
		doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
		subject car : Car;
		require constraint {
			(car.speedMps > 1.15 * car.ratedSpeedMps) implies car.safetyGearEngaged
		}
	}

	requirement <'EL-2.5'> standardCompliance {
		doc /* The installation shall comply with EN 81-20. */
		subject groupSystem : ElevatorGroupControlSystem;
		require constraint { groupSystem.complianceEN8120Verified }
	}

	// ---------- Satisfaction relationships ----------

	satisfy hallCallAssignment by elevatorGroupSystem.groupController;
	satisfy serveCarCallsBeforeReversing by elevatorGroupSystem.elevator1;
	satisfy doorReopenOnObstruction by elevatorGroupSystem.elevator1.car.door;
	satisfy overloadDepartureInhibit by elevatorGroupSystem.elevator1.car;
	satisfy fireRecall by elevatorGroupSystem.groupController;
	satisfy intercomServiceAccess by elevatorGroupSystem.elevator1.car.intercom;
	satisfy peakHallWaitTime by elevatorGroupSystem.groupController;
	satisfy levelingAccuracy by elevatorGroupSystem.elevator1.car;
	satisfy accelerationLimit by elevatorGroupSystem.elevator1.car.drive;
	satisfy safetyGearOverspeed by elevatorGroupSystem.elevator1.car;
	satisfy standardCompliance by elevatorGroupSystem;

	// ---------- Verification cases ----------

	verification <'VC-EL-1.1'> verifyHallCallAssignment {
		doc /* Method: Test (simulation of hall call dispatch). */
		subject controller : ElevatorGroupController;
		objective { verify requirement hallCallAssignment; }
	}

	verification <'VC-EL-1.2'> verifyServeCarCallsBeforeReversing {
		doc /* Method: Test (direction-change sequence). */
		subject elevator : Elevator;
		objective { verify requirement serveCarCallsBeforeReversing; }
	}

	verification <'VC-EL-1.3'> verifyDoorReopenOnObstruction {
		doc /* Method: Test (obstruction injected during door closing). */
		subject door : Door;
		objective { verify requirement doorReopenOnObstruction; }
	}

	verification <'VC-EL-1.4'> verifyOverloadDepartureInhibit {
		doc /* Method: Test (load applied at 110 % and above rated load). */
		subject car : Car;
		objective { verify requirement overloadDepartureInhibit; }
	}

	verification <'VC-EL-1.5'> verifyFireRecall {
		doc /* Method: Test (fire signal injected in all operating states). */
		subject controller : ElevatorGroupController;
		objective { verify requirement fireRecall; }
	}

	verification <'VC-EL-1.6'> verifyIntercomServiceAccess {
		doc /* Method: Test (intercom call placed from car). */
		subject intercom : EmergencyIntercom;
		objective { verify requirement intercomServiceAccess; }
	}

	verification <'VC-EL-2.1'> verifyPeakHallWaitTime {
		doc /* Method: Analysis and simulation of peak-period traffic (08:00-09:00). */
		subject controller : ElevatorGroupController;
		objective { verify requirement peakHallWaitTime; }
	}

	verification <'VC-EL-2.2'> verifyLevelingAccuracy {
		doc /* Method: Test (measurement of stop position at each landing). */
		subject car : Car;
		objective { verify requirement levelingAccuracy; }
	}

	verification <'VC-EL-2.3'> verifyAccelerationLimit {
		doc /* Method: Test (acceleration measurement over full travel profile). */
		subject drive : Drive;
		objective { verify requirement accelerationLimit; }
	}

	verification <'VC-EL-2.4'> verifySafetyGearOverspeed {
		doc /* Method: Test (overspeed tripping at 115 % of rated speed). */
		subject car : Car;
		objective { verify requirement safetyGearOverspeed; }
	}

	verification <'VC-EL-2.5'> verifyStandardCompliance {
		doc /* Method: Inspection (EN 81-20 compliance audit). */
		subject groupSystem : ElevatorGroupControlSystem;
		objective { verify requirement standardCompliance; }
	}
}
```