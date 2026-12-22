```sysml
package AdaptiveTrafficSignalController {

    private import ScalarValues::*;

    // ---------------- Enumerations ----------------

    enum def SignalAspect {
        enum red;
        enum amber;
        enum green;
        enum flashingAmber;
    }

    enum def ControlMode {
        enum adaptive;
        enum fixedTime;
        enum flashingAmber;
    }

    // ---------------- Items ----------------

    item def DetectorReading {
        attribute detectorId : Natural;
        attribute vehicleCount : Natural;
    }

    item def SignalPlanStatus {
        attribute controlMode : ControlMode;
        attribute reportTimestamp : Natural;
        attribute detectorCountTotal : Natural;
    }

    item def FixedTimePlanCommand {
        attribute planId : Natural;
    }

    item def PedestrianRequest {
        attribute approachArm : Natural;
    }

    item def TramApproach {
        attribute distanceToStopLineM : Real;
        attribute etaSeconds : Real;
    }

    item def SignalCommand {
        attribute aspect : SignalAspect;
    }

    // ---------------- Port definitions ----------------

    port def DetectorPort {
        out item reading : DetectorReading;
    }

    port def PushButtonPort {
        out item request : PedestrianRequest;
    }

    port def TramDetectorPort {
        out item approach : TramApproach;
    }

    port def TMCPort {
        out item status : SignalPlanStatus;
        in item command : FixedTimePlanCommand;
    }

    port def SignalPort {
        out item command : SignalCommand;
    }

    // ---------------- Part definitions ----------------

    part def VehicleDetector {
        attribute detectorId : Natural;
        attribute operational : Boolean = true;
        port reportPort : DetectorPort;
    }

    part def PedestrianPushButton {
        port requestPort : PushButtonPort;
    }

    part def TramDetector {
        port approachPort : TramDetectorPort;
    }

    part def SignalHead {
        attribute currentAspect : SignalAspect;
        port commandPort : ~SignalPort;
    }

    part def TrafficManagementCentre {
        port tmcPort : ~TMCPort;
    }

    part def TrafficSignalController {
        // Operating state
        attribute controlMode : ControlMode;
        attribute fixedTimePlanId : Natural = 1;
        attribute allDetectorsFailed : Boolean = false;
        attribute tramPriorityApplied : Boolean = false;

        // Timing and performance measures
        attribute statusIntervalSeconds : Real = 60.0;
        attribute flashingAmberSwitchTimeMs : Real;
        attribute pedestrianServiceDelayCycles : Natural;
        attribute pedestrianWalkingSpeed : Real = 1.2;       // m/s
        attribute crossingDistanceM : Real;                  // m
        attribute pedestrianGreenSeconds : Real;             // s

        // Environment and standards
        attribute ambientTemperatureC : Real;
        attribute operatingTempMinC : Real = -25.0;
        attribute operatingTempMaxC : Real = 60.0;
        attribute standardCompliance : String = "EN 12675";

        // Interfaces
        port detectorPort[4] : ~DetectorPort;
        port pushButtonPort[4] : ~PushButtonPort;
        port tramPort : ~TramDetectorPort;
        port tmcPort : TMCPort;
        port signalPort[4] : SignalPort;
    }

    part def IntersectionControlSystem {
        part controller : TrafficSignalController;
        part vehicleDetector : VehicleDetector [4];
        part pedestrianButton : PedestrianPushButton [4];
        part tramDetector : TramDetector;
        part signalHead : SignalHead [4];
        part tmc : TrafficManagementCentre;

        // Connections: detectors to controller
        connect vehicleDetector[1].reportPort to controller.detectorPort[1];
        connect vehicleDetector[2].reportPort to controller.detectorPort[2];
        connect vehicleDetector[3].reportPort to controller.detectorPort[3];
        connect vehicleDetector[4].reportPort to controller.detectorPort[4];

        // Connections: pedestrian push buttons to controller
        connect pedestrianButton[1].requestPort to controller.pushButtonPort[1];
        connect pedestrianButton[2].requestPort to controller.pushButtonPort[2];
        connect pedestrianButton[3].requestPort to controller.pushButtonPort[3];
        connect pedestrianButton[4].requestPort to controller.pushButtonPort[4];

        // Connection: tram detector to controller
        connect tramDetector.approachPort to controller.tramPort;

        // Connections: controller to signal heads
        connect controller.signalPort[1] to signalHead[1].commandPort;
        connect controller.signalPort[2] to signalHead[2].commandPort;
        connect controller.signalPort[3] to signalHead[3].commandPort;
        connect controller.signalPort[4] to signalHead[4].commandPort;

        // Connection: controller to external TMC
        connect controller.tmcPort to tmc.tmcPort;

        // ---------- Requirements (one usage per source requirement) ----------

        requirement <'TS-01'> adaptGreenTimes {
            doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
        }

        requirement <'TS-02'> servePedestrianRequestNextCycle {
            doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.pedestrianServiceDelayCycles <= 1
            }
        }

        requirement <'TS-03'> tramPriority {
            doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.tramPriorityApplied
            }
        }

        requirement <'TS-04'> tmcStatusReporting {
            doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.statusIntervalSeconds <= 60.0
            }
        }

        requirement <'TS-05'> tmcRemoteFixedTimeSwitch {
            doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
        }

        requirement <'TS-06'> flashingAmberOnConflict {
            doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.flashingAmberSwitchTimeMs <= 300.0
            }
        }

        requirement <'TS-07'> pedestrianGreenTime {
            doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.pedestrianWalkingSpeed == 1.2 and
                controller.pedestrianGreenSeconds >= controller.crossingDistanceM / controller.pedestrianWalkingSpeed
            }
        }

        requirement <'TS-08'> detectorFailureFallback {
            doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                not controller.allDetectorsFailed or controller.controlMode == ControlMode::fixedTime
            }
        }

        requirement <'TS-09'> environmentalOperatingRange {
            doc /* The equipment shall operate between -25 °C and 60 °C. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.operatingTempMinC == -25.0 and
                controller.operatingTempMaxC == 60.0 and
                controller.ambientTemperatureC >= controller.operatingTempMinC and
                controller.ambientTemperatureC <= controller.operatingTempMaxC
            }
        }

        requirement <'TS-10'> functionalSafetyCompliance {
            doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
            attribute priority : String = "M";
            subject controller : TrafficSignalController;
            require constraint {
                controller.standardCompliance == "EN 12675"
            }
        }

        // ---------- Satisfaction relationships ----------

        satisfy requirement adaptGreenTimes by controller;
        satisfy requirement servePedestrianRequestNextCycle by controller;
        satisfy requirement tramPriority by controller;
        satisfy requirement tmcStatusReporting by controller;
        satisfy requirement tmcRemoteFixedTimeSwitch by controller;
        satisfy requirement flashingAmberOnConflict by controller;
        satisfy requirement pedestrianGreenTime by controller;
        satisfy requirement detectorFailureFallback by controller;
        satisfy requirement environmentalOperatingRange by controller;
        satisfy requirement functionalSafetyCompliance by controller;
    }

    // ---------------- Verification cases (one per requirement) ----------------

    verification verifyAdaptGreenTimes {
        doc /* Method: Test. Feed simulated detector volumes and check that green splits change with measured volumes. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement adaptGreenTimes;
        }
    }

    verification verifyServePedestrianRequestNextCycle {
        doc /* Method: Test. Press push button in a cycle and check service in the following cycle. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement servePedestrianRequestNextCycle;
        }
    }

    verification verifyTramPriority {
        doc /* Method: Test. Simulate tram approach and check green extension or advance. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement tramPriority;
        }
    }

    verification verifyTmcStatusReporting {
        doc /* Method: Test. Monitor TMC link for status and detector count messages at 60 s intervals. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement tmcStatusReporting;
        }
    }

    verification verifyTmcRemoteFixedTimeSwitch {
        doc /* Method: Test. Send fixed-time plan command from TMC and confirm controller mode change. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement tmcRemoteFixedTimeSwitch;
        }
    }

    verification verifyFlashingAmberOnConflict {
        doc /* Method: Test. Inject conflicting green signals and measure time to flashing amber. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement flashingAmberOnConflict;
        }
    }

    verification verifyPedestrianGreenTime {
        doc /* Method: Analysis and Test. Compare pedestrian green times with crossing distance at 1.2 m/s. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement pedestrianGreenTime;
        }
    }

    verification verifyDetectorFailureFallback {
        doc /* Method: Test. Disable all detectors and confirm fallback to fixed-time plan. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement detectorFailureFallback;
        }
    }

    verification verifyEnvironmentalOperatingRange {
        doc /* Method: Test. Perform environmental chamber test at -25 °C and 60 °C. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement environmentalOperatingRange;
        }
    }

    verification verifyFunctionalSafetyCompliance {
        doc /* Method: Inspection and Analysis. Review EN 12675 compliance evidence. */
        subject sut : IntersectionControlSystem;
        objective {
            verify requirement functionalSafetyCompliance;
        }
    }
}
```