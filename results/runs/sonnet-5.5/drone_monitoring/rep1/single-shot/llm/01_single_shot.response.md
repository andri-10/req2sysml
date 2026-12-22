```sysml
package PipelineInspectionDroneModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def GnssWaypoint;
    item def ThermalImage;
    item def AnomalyReport;
    item def AbortCommand;
    item def GnssPosition;
    item def ObstacleInfo;
    item def FlightCommand;
    item def DatalinkMessage;

    // ---------------- Ports ----------------
    port def GnssPort {
        out item position : GnssPosition;
    }
    port def ImagePort {
        out item image : ThermalImage;
    }
    port def AnomalyPort {
        out item report : AnomalyReport;
    }
    port def ObstaclePort {
        out item obstacle : ObstacleInfo;
    }
    port def FlightCommandPort {
        out item command : FlightCommand;
    }
    port def DatalinkPort {
        out item downlink : DatalinkMessage;
        in item uplink : DatalinkMessage;
    }
    port def AbortPort {
        out item abortCmd : AbortCommand;
    }

    // ---------------- Structure ----------------
    part def GnssReceiver {
        port positionOut : GnssPort;
    }
    part def ThermalCamera {
        port imageOut : ImagePort;
    }
    part def AnomalyDetector {
        port imageIn : ~ImagePort;
        port positionIn : ~GnssPort;
        port anomalyOut : AnomalyPort;
    }
    part def ObstacleSensor {
        port obstacleOut : ObstaclePort;
        attribute minDetectableSize : LengthValue;
    }
    part def Battery {
        attribute chargeLevel : Real;
        attribute capacityEndurance : DurationValue;
    }
    part def FlightController {
        port positionIn : ~GnssPort;
        port obstacleIn : ~ObstaclePort;
        port commandOut : FlightCommandPort;
        attribute returnBatteryThreshold : Real;
        attribute linkLossTimeout : DurationValue;
        attribute maxAltitude : LengthValue;
        attribute maxWindSpeed : SpeedValue;
        attribute flightAltitude : LengthValue;
        attribute operableWindSpeed : SpeedValue;
    }
    part def PropulsionUnit {
        port commandIn : ~FlightCommandPort;
    }
    part def Datalink {
        port anomalyIn : ~AnomalyPort;
        port groundLink : DatalinkPort;
        attribute range : LengthValue;
    }
    part def Drone {
        part gnss : GnssReceiver;
        part camera : ThermalCamera;
        part detector : AnomalyDetector;
        part obstacleSensor : ObstacleSensor;
        part battery : Battery;
        part flightController : FlightController;
        part propulsion : PropulsionUnit;
        part datalink : Datalink;
        attribute flightEndurance : DurationValue;

        connect gnss.positionOut to detector.positionIn;
        connect gnss.positionOut to flightController.positionIn;
        connect camera.imageOut to detector.imageIn;
        connect obstacleSensor.obstacleOut to flightController.obstacleIn;
        connect flightController.commandOut to propulsion.commandIn;
        connect detector.anomalyOut to datalink.anomalyIn;
    }
    part def GroundControlStation {
        port droneLink : ~DatalinkPort;
        port abortOut : AbortPort;
    }
    part def OperatorAssetDatabase;
    part def AirTrafficControl;

    part def PipelineInspectionSystem {
        part drone : Drone;
        part groundStation : GroundControlStation;
        part assetDatabase : OperatorAssetDatabase;
        part airTrafficControl : AirTrafficControl;

        connect drone.datalink.groundLink to groundStation.droneLink;
    }

    part pipelineInspectionSystem : PipelineInspectionSystem;

    // ---------------- Requirements ----------------
    requirement <'DM-1'> autonomousRouteFlight {
        doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
    }

    requirement <'DM-2'> captureThermalImages {
        doc /* The drone shall capture thermal images of the pipeline during flight. */
    }

    requirement <'DM-3'> detectTemperatureAnomalies {
        doc /* The system shall detect temperature anomalies that indicate possible leaks. */
    }

    requirement <'DM-4'> transmitAnomalies {
        doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
    }

    requirement <'DM-5'> returnOnLowBattery {
        doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
        subject flightController : FlightController;
        attribute batteryLimit : Real = 25;
        require constraint { flightController.returnBatteryThreshold >= batteryLimit }
    }

    requirement <'DM-6'> returnOnLinkLoss {
        doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
        subject flightController : FlightController;
        attribute maxLinkLoss : DurationValue = 10 [s];
        require constraint { flightController.linkLossTimeout <= maxLinkLoss }
    }

    requirement <'DM-7'> operatorAbort {
        doc /* The operator shall be able to abort the mission from the ground control station at any time. */
    }

    requirement <'DM-8'> flightEndurance {
        doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
        subject drone : Drone;
        attribute minEndurance : DurationValue = 40 [min];
        require constraint { drone.flightEndurance >= minEndurance }
    }

    requirement <'DM-9'> datalinkRange {
        doc /* The datalink shall have a range of at least 5 km in line of sight. */
        subject datalink : Datalink;
        attribute minRange : LengthValue = 5 [km];
        require constraint { datalink.range >= minRange }
    }

    requirement <'DM-10'> collisionAvoidance {
        doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
        subject obstacleSensor : ObstacleSensor;
        attribute obstacleSize : LengthValue = 0.5 [m];
        require constraint { obstacleSensor.minDetectableSize <= obstacleSize }
    }

    requirement <'DM-11'> windOperation {
        doc /* The drone shall be operable in wind speeds up to 12 m/s. */
        subject flightController : FlightController;
        attribute requiredWind : SpeedValue = 12 [m/s];
        require constraint { flightController.maxWindSpeed >= requiredWind }
    }

    requirement <'DM-12'> maxAltitudeLimit {
        doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
        subject flightController : FlightController;
        attribute altitudeLimit : LengthValue = 120 [m];
        require constraint { flightController.maxAltitude <= altitudeLimit }
    }

    // ---------------- Satisfaction ----------------
    satisfy autonomousRouteFlight by pipelineInspectionSystem.drone.flightController;
    satisfy autonomousRouteFlight by pipelineInspectionSystem.drone.gnss;
    satisfy captureThermalImages by pipelineInspectionSystem.drone.camera;
    satisfy detectTemperatureAnomalies by pipelineInspectionSystem.drone.detector;
    satisfy transmitAnomalies by pipelineInspectionSystem.drone.datalink;
    satisfy transmitAnomalies by pipelineInspectionSystem.drone.detector;
    satisfy returnOnLowBattery by pipelineInspectionSystem.drone.flightController;
    satisfy returnOnLowBattery by pipelineInspectionSystem.drone.battery;
    satisfy returnOnLinkLoss by pipelineInspectionSystem.drone.flightController;
    satisfy returnOnLinkLoss by pipelineInspectionSystem.drone.datalink;
    satisfy operatorAbort by pipelineInspectionSystem.groundStation;
    satisfy operatorAbort by pipelineInspectionSystem.drone.flightController;
    satisfy flightEndurance by pipelineInspectionSystem.drone.battery;
    satisfy flightEndurance by pipelineInspectionSystem.drone.propulsion;
    satisfy datalinkRange by pipelineInspectionSystem.drone.datalink;
    satisfy collisionAvoidance by pipelineInspectionSystem.drone.obstacleSensor;
    satisfy collisionAvoidance by pipelineInspectionSystem.drone.flightController;
    satisfy windOperation by pipelineInspectionSystem.drone.flightController;
    satisfy windOperation by pipelineInspectionSystem.drone.propulsion;
    satisfy maxAltitudeLimit by pipelineInspectionSystem.drone.flightController;

    // ---------------- Verification ----------------
    verification routeFlightTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify autonomousRouteFlight;
        }
    }

    verification imagingTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify captureThermalImages;
        }
    }

    verification anomalyDetectionTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify detectTemperatureAnomalies;
        }
    }

    verification anomalyTransmissionTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify transmitAnomalies;
        }
    }

    verification lowBatteryReturnTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify returnOnLowBattery;
        }
    }

    verification linkLossReturnTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify returnOnLinkLoss;
        }
    }

    verification abortTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify operatorAbort;
        }
    }

    verification enduranceTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify flightEndurance;
        }
    }

    verification datalinkRangeTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify datalinkRange;
        }
    }

    verification collisionAvoidanceTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify collisionAvoidance;
        }
    }

    verification windOperationTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify windOperation;
        }
    }

    verification altitudeLimitTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify maxAltitudeLimit;
        }
    }
}
```