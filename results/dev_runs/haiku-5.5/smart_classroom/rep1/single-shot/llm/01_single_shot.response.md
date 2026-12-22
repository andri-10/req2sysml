```sysml
package SmartClassroomModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def OccupancyReading;
    item def DaylightReading;
    item def AttendanceRecord;
    item def RoomStatus;
    item def LightCommand;

    port def OccupancyPort {
        out item reading : OccupancyReading;
    }
    port def DaylightPort {
        out item reading : DaylightReading;
    }
    port def AttendancePort {
        out item record : AttendanceRecord;
    }
    port def StatusPort {
        out item status : RoomStatus;
    }
    port def LightCommandPort {
        out item command : LightCommand;
    }

    // ---------------- Component structure ----------------
    part def PresenceSensor {
        port occOut : OccupancyPort;
    }
    part def DaylightSensor {
        port dayOut : DaylightPort;
    }
    part def Co2Sensor {
        attribute co2Level : Real;
    }
    part def Hvac;
    part def ClimateController {
        attribute setPoint : Real;
        attribute temperatureDeviation : Real;
        attribute ventilationThreshold : Real;
    }
    part def LightingController {
        port occIn : ~OccupancyPort;
        port dayIn : ~DaylightPort;
        port cmdOut : LightCommandPort;
        attribute responseTime : DurationValue;
        attribute offDelay : DurationValue;
        attribute lightIntensity : Real;
    }
    part def Luminaire {
        port cmdIn : ~LightCommandPort;
    }
    part def AttendanceReader {
        port attOut : AttendancePort;
    }
    part def NetworkGateway {
        port attIn : ~AttendancePort;
    }
    part def LecternControlPanel {
        port statusIn : ~StatusPort;
    }
    part def ProjectorController {
        attribute projectorOn : Boolean;
        attribute videoInput : String;
    }
    part def ConfigurationService {
        attribute remoteConfigEnabled : Boolean;
    }

    part def SmartClassroomSystem {
        attribute availability : Real;

        part occupancySensor : PresenceSensor;
        part daylightSensor : DaylightSensor;
        part co2Sensor : Co2Sensor;
        part lightingController : LightingController;
        part luminaire : Luminaire;
        part climateController : ClimateController;
        part hvac : Hvac;
        part attendanceReader : AttendanceReader;
        part networkGateway : NetworkGateway;
        part lecternPanel : LecternControlPanel;
        part projectorController : ProjectorController;
        part configurationService : ConfigurationService;

        connect occupancySensor.occOut to lightingController.occIn;
        connect daylightSensor.dayOut to lightingController.dayIn;
        connect lightingController.cmdOut to luminaire.cmdIn;
        connect attendanceReader.attOut to networkGateway.attIn;
    }

    part smartClassroom : SmartClassroomSystem;

    // ---------------- Requirements ----------------
    requirement <'SC-F01'> occupancyDetection {
        doc /* The system shall detect whether the classroom is occupied using presence sensors. */
    }

    requirement <'SC-F02'> lightsSwitching {
        doc /* The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. */
        subject lightingController : LightingController;
        attribute offDelayLimit : DurationValue = 10 [min];
        require constraint { lightingController.offDelay <= offDelayLimit }
    }

    requirement <'SC-F03'> daylightDimming {
        doc /* The system shall adjust the light intensity according to the measured daylight level. */
    }

    requirement <'SC-F04'> temperatureRegulation {
        doc /* The system shall regulate the room temperature to the set point configured by the facility manager. */
    }

    requirement <'SC-F05'> attendanceRecording {
        doc /* The system shall record student attendance by reading student ID cards at the classroom entrance. */
    }

    requirement <'SC-F06'> attendanceReporting {
        doc /* The system shall send attendance records to the campus identity management service at the end of each lecture. */
    }

    requirement <'SC-F07'> projectorControl {
        doc /* The lecturer shall be able to start the projector and select the video input from the lectern control panel. */
    }

    requirement <'SC-F08'> co2Ventilation {
        doc /* The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm. */
        subject climateController : ClimateController;
        attribute co2Limit : Real = 1000;
        require constraint { climateController.ventilationThreshold == co2Limit }
    }

    requirement <'SC-F09'> roomStatusDisplay {
        doc /* The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. */
    }

    requirement <'SC-F10'> remoteConfiguration {
        doc /* The system shall allow the facility manager to configure schedules and set points remotely. */
    }

    requirement <'SC-N01'> lightResponseTime {
        doc /* The lights shall respond to an occupancy change within 2 seconds. */
        subject lightingController : LightingController;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { lightingController.responseTime <= maxLatency }
    }

    requirement <'SC-N02'> temperatureTolerance {
        doc /* The room temperature shall be kept within ±1 °C of the set point during lectures. */
        subject climateController : ClimateController;
        attribute tolerance : Real = 1;
        require constraint { climateController.temperatureDeviation <= tolerance }
    }

    requirement <'SC-N03'> attendanceEncryption {
        doc /* Attendance data shall be encrypted in transit and at rest. */
    }

    requirement <'SC-N04'> configurationAccessControl {
        doc /* Only authenticated facility managers shall be able to change configuration settings. */
    }

    requirement <'SC-N05'> lecternUsability {
        doc /* The lectern control panel shall be usable by a first-time lecturer without training. */
    }

    requirement <'SC-N06'> systemAvailability {
        doc /* The system shall be available 99.5 % of the time during teaching hours. */
        subject sys : SmartClassroomSystem;
        attribute minAvailability : Real = 99.5;
        require constraint { sys.availability >= minAvailability }
    }

    requirement <'SC-N07'> basicLightingFallback {
        doc /* The system shall continue basic lighting control if the network connection to the campus services is lost. */
    }

    requirement <'SC-N08'> maintainability {
        doc /* The system should be easy to maintain. */
    }

    // ---------------- Satisfaction ----------------
    satisfy occupancyDetection by smartClassroom.occupancySensor;

    satisfy lightsSwitching by smartClassroom.lightingController;
    satisfy lightsSwitching by smartClassroom.occupancySensor;

    satisfy daylightDimming by smartClassroom.lightingController;
    satisfy daylightDimming by smartClassroom.daylightSensor;

    satisfy temperatureRegulation by smartClassroom.climateController;
    satisfy temperatureRegulation by smartClassroom.hvac;

    satisfy attendanceRecording by smartClassroom.attendanceReader;

    satisfy attendanceReporting by smartClassroom.attendanceReader;
    satisfy attendanceReporting by smartClassroom.networkGateway;

    satisfy projectorControl by smartClassroom.lecternPanel;
    satisfy projectorControl by smartClassroom.projectorController;

    satisfy co2Ventilation by smartClassroom.climateController;
    satisfy co2Ventilation by smartClassroom.co2Sensor;
    satisfy co2Ventilation by smartClassroom.hvac;

    satisfy roomStatusDisplay by smartClassroom.lecternPanel;

    satisfy remoteConfiguration by smartClassroom.configurationService;
    satisfy remoteConfiguration by smartClassroom.networkGateway;

    satisfy lightResponseTime by smartClassroom.lightingController;

    satisfy temperatureTolerance by smartClassroom.climateController;

    satisfy attendanceEncryption by smartClassroom.attendanceReader;
    satisfy attendanceEncryption by smartClassroom.networkGateway;

    satisfy configurationAccessControl by smartClassroom.configurationService;

    satisfy lecternUsability by smartClassroom.lecternPanel;

    satisfy systemAvailability by smartClassroom;

    satisfy basicLightingFallback by smartClassroom.lightingController;

    satisfy maintainability by smartClassroom;

    // ---------------- Verification ----------------
    verification lightingTest {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify occupancyDetection;
            verify lightsSwitching;
            verify daylightDimming;
            verify lightResponseTime;
            verify basicLightingFallback;
        }
    }

    verification climateTest {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify temperatureRegulation;
            verify co2Ventilation;
            verify temperatureTolerance;
        }
    }

    verification attendanceTest {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify attendanceRecording;
            verify attendanceReporting;
            verify attendanceEncryption;
        }
    }

    verification lecternTest {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify projectorControl;
            verify roomStatusDisplay;
            verify lecternUsability;
        }
    }

    verification administrationTest {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify remoteConfiguration;
            verify configurationAccessControl;
            verify maintainability;
        }
    }

    verification availabilityTest {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify systemAvailability;
        }
    }
}
```