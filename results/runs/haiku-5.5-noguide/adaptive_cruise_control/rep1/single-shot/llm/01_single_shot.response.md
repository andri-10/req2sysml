```sysml
package AdaptiveCruiseControl_Model {

	import ScalarValues::*;

	// ---------------------------------------------------------------
	// Enumerations
	// ---------------------------------------------------------------

	enum def TimeGapKind {
		enum oneSecond;
		enum oneAndHalfSecond;
		enum twoSeconds;
	}

	enum def AsilLevel {
		enum asilQM;
		enum asilA;
		enum asilB;
		enum asilC;
		enum asilD;
	}

	// ---------------------------------------------------------------
	// Items exchanged over ports (units in doc: km/h, s, m, m/s^2, ms)
	// ---------------------------------------------------------------

	item def DriverCommand {
		attribute activate : Boolean;
		attribute setSpeedKmh : Real;
		attribute timeGap : TimeGapKind;
	}

	item def DriverFeedback {
		attribute acousticWarning : Boolean;
		attribute visualWarning : Boolean;
		attribute accActive : Boolean;
	}

	item def ObjectDetection {
		attribute rangeM : Real;
		attribute sameLane : Boolean;
		attribute cutIn : Boolean;
	}

	item def SpeedCommand {
		attribute speedKmh : Real;
	}

	item def DecelerationCommand {
		attribute decelMps2 : Real;
	}

	item def BrakePedalSignal {
		attribute pressed : Boolean;
	}

	// ---------------------------------------------------------------
	// Port definitions
	// ---------------------------------------------------------------

	port def DriverHmiPort {
		out item driverCmd : DriverCommand;
		in item feedback : DriverFeedback;
	}

	port def SensorPort {
		out item detection : ObjectDetection;
	}

	port def BrakePedalPort {
		out item pedal : BrakePedalSignal;
	}

	port def BrakeCommandPort {
		in item decelCmd : DecelerationCommand;
	}

	port def PowertrainCommandPort {
		in item speedCmd : SpeedCommand;
	}

	// ---------------------------------------------------------------
	// Part definitions
	// ---------------------------------------------------------------

	part def Driver {
		port hmi : DriverHmiPort;
	}

	part def PrecedingVehicle {
		doc /* Vehicle in the same lane ahead of the ego vehicle. */
	}

	part def RadarSensor {
		port detOut : SensorPort;
	}

	part def BrakeSystem {
		port pedalOut : BrakePedalPort;
		port cmdIn : BrakeCommandPort;
	}

	part def Powertrain {
		port cmdIn : PowertrainCommandPort;
	}

	part def AdaptiveCruiseControl {
		// Driver interface
		port hmi : ~DriverHmiPort;

		// Inputs
		port sensorIn : ~SensorPort;
		port brakePedalIn : ~BrakePedalPort;

		// Outputs
		port brakeOut : ~BrakeCommandPort;
		port powertrainOut : ~PowertrainCommandPort;

		// Driver settings
		attribute active : Boolean;
		attribute targetSpeedKmh : Real;
		attribute vehicleSpeedKmh : Real;
		attribute selectedTimeGap : TimeGapKind;
		attribute selectedTimeGapS : Real;
		attribute measuredTimeGapS : Real;

		// Perception
		attribute vehicleDetectedAhead : Boolean;
		attribute detectionRangeM : Real;
		attribute cutInReactionTimeMs : Real;

		// Braking
		attribute brakePedalPressed : Boolean;
		attribute requiredDecelMps2 : Real;
		attribute commandedDecelerationMps2 : Real;
		attribute brakingLimitMps2 : Real = 3.5;
		attribute warningActive : Boolean;

		// Safety
		attribute asil : AsilLevel;
	}

	part def AccVehicle {
		part driver : Driver;
		part acc : AdaptiveCruiseControl;
		part radar : RadarSensor;
		part brakeSystem : BrakeSystem;
		part powertrain : Powertrain;
		part precedingVehicle : PrecedingVehicle;

		connect driver.hmi to acc.hmi;
		connect radar.detOut to acc.sensorIn;
		connect brakeSystem.pedalOut to acc.brakePedalIn;
		connect acc.brakeOut to brakeSystem.cmdIn;
		connect acc.powertrainOut to powertrain.cmdIn;

		// Satisfaction relationships
		satisfy acc01_activateAndSetSpeed by acc;
		satisfy acc02_maintainSetSpeed by acc;
		satisfy acc03_detectPrecedingVehicle by acc;
		satisfy acc04_maintainTimeGap by acc;
		satisfy acc05_selectTimeGap by acc;
		satisfy acc06_deactivateOnBrake by acc;
		satisfy acc07_decelerationWarning by acc;
		satisfy acc08_decelerationLimit by acc;
		satisfy acc09_isoAsilB by acc;
		satisfy acc10_cutInReaction by acc;
	}

	// ---------------------------------------------------------------
	// Requirements
	// ---------------------------------------------------------------

	requirement <'ACC-01'> acc01_activateAndSetSpeed {
		doc /* The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.targetSpeedKmh >= 30.0 and acc.targetSpeedKmh <= 180.0
		}
	}

	requirement <'ACC-02'> acc02_maintainSetSpeed {
		doc /* ACC shall maintain the set speed when no vehicle is detected ahead. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.vehicleDetectedAhead or acc.vehicleSpeedKmh == acc.targetSpeedKmh
		}
	}

	requirement <'ACC-03'> acc03_detectPrecedingVehicle {
		doc /* ACC shall detect a preceding vehicle in the same lane up to 150 m ahead. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.detectionRangeM >= 150.0
		}
	}

	requirement <'ACC-04'> acc04_maintainTimeGap {
		doc /* ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			not acc.vehicleDetectedAhead or acc.measuredTimeGapS == acc.selectedTimeGapS
		}
	}

	requirement <'ACC-05'> acc05_selectTimeGap {
		doc /* The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.selectedTimeGap == TimeGapKind::oneSecond
				or acc.selectedTimeGap == TimeGapKind::oneAndHalfSecond
				or acc.selectedTimeGap == TimeGapKind::twoSeconds
		}
	}

	requirement <'ACC-06'> acc06_deactivateOnBrake {
		doc /* ACC shall deactivate immediately when the driver presses the brake pedal. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			not acc.brakePedalPressed or not acc.active
		}
	}

	requirement <'ACC-07'> acc07_decelerationWarning {
		doc /* ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.requiredDecelMps2 <= acc.brakingLimitMps2 or acc.warningActive
		}
	}

	requirement <'ACC-08'> acc08_decelerationLimit {
		doc /* The deceleration commanded by ACC shall not exceed 3.5 m/s². */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.commandedDecelerationMps2 <= 3.5
		}
	}

	requirement <'ACC-09'> acc09_isoAsilB {
		doc /* The ACC function shall be developed according to ISO 26262 ASIL B. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.asil == AsilLevel::asilB
		}
	}

	requirement <'ACC-10'> acc10_cutInReaction {
		doc /* ACC shall react to a cut-in vehicle within 300 ms of its detection. */
		subject acc : AdaptiveCruiseControl;
		require constraint {
			acc.cutInReactionTimeMs <= 300.0
		}
	}

	// ---------------------------------------------------------------
	// Verification cases (one per requirement)
	// ---------------------------------------------------------------

	verification def Verify_ACC01 {
		doc /* Method: test. Set target speed at 30, 180 and an in-range value via HMI and check acceptance. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc01_activateAndSetSpeed;
		}
	}

	verification def Verify_ACC02 {
		doc /* Method: test. Free-road scenario; check speed converges to set speed. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc02_maintainSetSpeed;
		}
	}

	verification def Verify_ACC03 {
		doc /* Method: test. Place target vehicle in same lane at 150 m; confirm detection. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc03_detectPrecedingVehicle;
		}
	}

	verification def Verify_ACC04 {
		doc /* Method: test. Follow lead vehicle for each time gap setting; measure steady-state gap. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc04_maintainTimeGap;
		}
	}

	verification def Verify_ACC05 {
		doc /* Method: inspection and test. Cycle through the three gap settings and verify each selection. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc05_selectTimeGap;
		}
	}

	verification def Verify_ACC06 {
		doc /* Method: test. Press brake pedal while ACC active; verify deactivation before next control cycle. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc06_deactivateOnBrake;
		}
	}

	verification def Verify_ACC07 {
		doc /* Method: test. Induce required deceleration above limit; verify acoustic and visual warnings. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc07_decelerationWarning;
		}
	}

	verification def Verify_ACC08 {
		doc /* Method: test and analysis. Log commanded deceleration over all scenarios; verify maximum. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc08_decelerationLimit;
		}
	}

	verification def Verify_ACC09 {
		doc /* Method: inspection. Review safety plan and ISO 26262 work products for ASIL B compliance. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc09_isoAsilB;
		}
	}

	verification def Verify_ACC10 {
		doc /* Method: test. Inject cut-in vehicle; measure time from detection to commanded response. */
		subject sut : AccVehicle;
		objective {
			verify requirement acc10_cutInReaction;
		}
	}
}
```