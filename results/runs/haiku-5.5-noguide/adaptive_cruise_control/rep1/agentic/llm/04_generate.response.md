```sysml
package AdaptiveCruiseControlModel {
	doc /* SysML v2 model of the AdaptiveCruiseControl (ACC) system: structure, interfaces, requirements, allocations and verification. */

	private import ScalarValues::*;

	// ---------------- Items ----------------
	item def DriverCommand;
	item def TargetVehicleData;
	item def EgoVehicleState;
	item def BrakePedalState;
	item def DecelerationCommand;
	item def WarningMessage;

	// ---------------- Port definitions ----------------
	port def DriverCommandPort { out item driverCommand : DriverCommand; }
	port def TargetDataPort { out item targetData : TargetVehicleData; }
	port def EgoStatePort { out item egoState : EgoVehicleState; }
	port def BrakePedalPort { out item brakePedalState : BrakePedalState; }
	port def DecelerationCommandPort { out item decelCommand : DecelerationCommand; }
	port def WarningPort { out item warning : WarningMessage; }

	// ---------------- Part definitions: internal components ----------------
	part def AccHmi {
		attribute setSpeedMin : Real = 30;    // km/h
		attribute setSpeedMax : Real = 180;   // km/h
		attribute timeGap1 : Real = 1.0;      // s
		attribute timeGap2 : Real = 1.5;      // s
		attribute timeGap3 : Real = 2.0;      // s

		port driverCmdOut : DriverCommandPort;
		port warningIn : ~WarningPort;
	}

	part def ForwardTargetDetector {
		attribute detectionRangeMax : Real = 150;   // m

		port targetOut : TargetDataPort;
	}

	part def AccController {
		attribute maxCommandedDeceleration : Real = 3.5;   // m/s^2
		attribute cutInReactionTimeLimit : Real = 300;     // ms

		port driverCmdIn : ~DriverCommandPort;
		port targetIn : ~TargetDataPort;
		port egoStateIn : ~EgoStatePort;
		port brakePedalIn : ~BrakePedalPort;
		port decelCmdOut : DecelerationCommandPort;
		port warningOut : WarningPort;
	}

	// ---------------- Part definitions: external elements ----------------
	part def Driver;

	part def VehicleBrakeSystem {
		port decelCmdIn : ~DecelerationCommandPort;
	}

	part def BrakePedalSensor {
		port brakePedalOut : BrakePedalPort;
	}

	part def VehicleBus {
		port egoStateOut : EgoStatePort;
	}

	// ---------------- System ----------------
	part def AdaptiveCruiseControlSystem {
		part accHmi : AccHmi;
		part forwardTargetDetector : ForwardTargetDetector;
		part accController : AccController;

		part driver : Driver;
		part vehicleBrakeSystem : VehicleBrakeSystem;
		part brakePedalSensor : BrakePedalSensor;
		part vehicleBus : VehicleBus;

		connection driverCommand connect accHmi.driverCmdOut to accController.driverCmdIn;
		connection warningToHmi connect accController.warningOut to accHmi.warningIn;
		connection targetData connect forwardTargetDetector.targetOut to accController.targetIn;
		connection egoState connect vehicleBus.egoStateOut to accController.egoStateIn;
		connection brakePedalState connect brakePedalSensor.brakePedalOut to accController.brakePedalIn;
		connection decelCommand connect accController.decelCmdOut to vehicleBrakeSystem.decelCmdIn;
	}

	part adaptiveCruiseControlSystem : AdaptiveCruiseControlSystem;

	// ---------------- Requirements ----------------
	requirement <'ACC-01'> activateAndSetTargetSpeed {
		doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
		subject hmi : AccHmi;
		attribute targetSpeed : Real;
		require constraint { targetSpeed >= hmi.setSpeedMin and targetSpeed <= hmi.setSpeedMax }
	}

	requirement <'ACC-02'> speedHoldWithoutTarget {
		doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
		subject sut : AdaptiveCruiseControlSystem;
	}

	requirement <'ACC-03'> sameLaneDetectionRange {
		doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
		subject detector : ForwardTargetDetector;
		attribute detectedDistance : Real;
		require constraint { detectedDistance <= detector.detectionRangeMax }
	}

	requirement <'ACC-04'> timeGapControl {
		doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
		subject sut : AdaptiveCruiseControlSystem;
	}

	requirement <'ACC-05'> timeGapSelection {
		doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
		subject hmi : AccHmi;
	}

	requirement <'ACC-06'> brakeDeactivation {
		doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
		subject sut : AdaptiveCruiseControlSystem;
	}

	requirement <'ACC-07'> decelerationLimitWarning {
		doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
		subject sut : AdaptiveCruiseControlSystem;
	}

	requirement <'ACC-08'> commandedDecelerationLimit {
		doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s². */
		subject controller : AccController;
		attribute commandedDeceleration : Real;
		require constraint { commandedDeceleration <= controller.maxCommandedDeceleration }
	}

	requirement <'ACC-09'> iso26262Compliance {
		doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
		subject sut : AdaptiveCruiseControlSystem;
	}

	requirement <'ACC-10'> cutInReactionTime {
		doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
		subject controller : AccController;
		attribute reactionTime : Real;
		require constraint { reactionTime <= controller.cutInReactionTimeLimit }
	}

	// ---------------- Allocations (satisfy) ----------------
	satisfy activateAndSetTargetSpeed by adaptiveCruiseControlSystem.accHmi;
	satisfy speedHoldWithoutTarget by adaptiveCruiseControlSystem.accController;
	satisfy sameLaneDetectionRange by adaptiveCruiseControlSystem.forwardTargetDetector;
	satisfy timeGapControl by adaptiveCruiseControlSystem.accController;
	satisfy timeGapSelection by adaptiveCruiseControlSystem.accHmi;
	satisfy brakeDeactivation by adaptiveCruiseControlSystem.accController;
	satisfy decelerationLimitWarning by adaptiveCruiseControlSystem.accHmi;
	satisfy commandedDecelerationLimit by adaptiveCruiseControlSystem.accController;
	satisfy iso26262Compliance by adaptiveCruiseControlSystem.accController;
	satisfy cutInReactionTime by adaptiveCruiseControlSystem.accController;

	// ---------------- Verification cases ----------------
	verification activationAndSetSpeedTest {
		doc /* Method: test. Verify activation and set speed selection at the lower limit (30 km/h), upper limit (180 km/h) and values outside the range on the HMI. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify activateAndSetTargetSpeed; }
	}

	verification speedHoldTest {
		doc /* Method: test. On a clear road with no preceding vehicle, verify the ego speed converges to and holds the set speed. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify speedHoldWithoutTarget; }
	}

	verification detectionRangeTest {
		doc /* Method: test. Place a same-lane target at known distances up to 150 m and verify detection; confirm no detection of targets in other lanes. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify sameLaneDetectionRange; }
	}

	verification timeGapControlTest {
		doc /* Method: test. Follow a preceding vehicle with each selected time gap and verify the achieved gap matches the selection within tolerance. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify timeGapControl; }
	}

	verification timeGapSelectionInspection {
		doc /* Method: inspection. Inspect the HMI design and software to confirm exactly three time gap options (1.0, 1.5, 2.0 s) are selectable. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify timeGapSelection; }
	}

	verification brakeDeactivationTest {
		doc /* Method: test. With ACC active, apply the brake pedal and verify the ACC deactivates. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify brakeDeactivation; }
	}

	verification decelerationWarningTest {
		doc /* Method: test. Simulate a required deceleration above the ACC braking limit and verify the acoustic and visual warnings are issued. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify decelerationLimitWarning; }
	}

	verification decelerationLimitAnalysis {
		doc /* Method: analysis. Analyse the controller deceleration command path and verify by bench and simulation tests that the commanded deceleration never exceeds 3.5 m/s². */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify commandedDecelerationLimit; }
	}

	verification iso26262ComplianceInspection {
		doc /* Method: inspection. Audit the safety plan, ASIL B work products and safety case against ISO 26262 for the ACC function. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify iso26262Compliance; }
	}

	verification cutInReactionTimingTest {
		doc /* Method: test. Inject a cut-in target scenario and measure the time from detection to controller reaction; verify it is 300 ms or less. */
		subject sut : AdaptiveCruiseControlSystem;
		objective { verify cutInReactionTime; }
	}
}
```