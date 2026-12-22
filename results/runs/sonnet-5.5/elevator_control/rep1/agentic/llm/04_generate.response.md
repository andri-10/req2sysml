```sysml
package ElevatorGroupSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def HallCall;
    item def FireSignal;
    item def CarAssignment;
    item def FireRecallCommand;
    item def CarStatus;
    item def CarCall;
    item def OverloadIndication;
    item def LoadMeasurement;
    item def DoorCommand;
    item def DoorStatus;
    item def MotionCommand;
    item def PositionFeedback;
    item def SafetyGearStatus;
    item def VoiceChannel;

    // ---------------- Ports ----------------
    port def HallCallPort {
        out item hallCall : HallCall;
    }
    port def FireSignalPort {
        out item fireSignal : FireSignal;
    }
    port def DispatchPort {
        inout item carAssignment : CarAssignment;
        inout item fireRecallCommand : FireRecallCommand;
        inout item carStatus : CarStatus;
    }
    port def PanelPort {
        inout item carCall : CarCall;
        inout item overloadIndication : OverloadIndication;
    }
    port def LoadPort {
        out item loadMeasurement : LoadMeasurement;
    }
    port def DoorPort {
        inout item doorCommand : DoorCommand;
        inout item doorStatus : DoorStatus;
    }
    port def DrivePort {
        inout item motionCommand : MotionCommand;
        inout item positionFeedback : PositionFeedback;
    }
    port def SafetyStatusPort {
        out item safetyGearStatus : SafetyGearStatus;
    }
    port def VoicePort {
        inout item voiceChannel : VoiceChannel;
    }

    // ---------------- Interfaces ----------------
    interface def HallCallInterface {
        end callEnd : HallCallPort;
        end groupEnd : ~HallCallPort;
    }
    interface def FireSignalInterface {
        end fireEnd : FireSignalPort;
        end groupEnd : ~FireSignalPort;
    }
    interface def DispatchInterface {
        end groupEnd : DispatchPort;
        end carEnd : ~DispatchPort;
    }
    interface def CarPanelInterface {
        end panelEnd : PanelPort;
        end controllerEnd : ~PanelPort;
    }
    interface def LoadInterface {
        end loadEnd : LoadPort;
        end controllerEnd : ~LoadPort;
    }
    interface def DoorControlInterface {
        end controllerEnd : DoorPort;
        end doorEnd : ~DoorPort;
    }
    interface def DriveControlInterface {
        end controllerEnd : DrivePort;
        end driveEnd : ~DrivePort;
    }
    interface def SafetyStatusInterface {
        end safetyEnd : SafetyStatusPort;
        end controllerEnd : ~SafetyStatusPort;
    }
    interface def VoiceInterface {
        end carEnd : VoicePort;
        end centreEnd : ~VoicePort;
    }

    // ---------------- Structure ----------------
    part def GroupController {
        port hallCallIn : ~HallCallPort;
        port fireIn : ~FireSignalPort;
        port dispatchOut : DispatchPort;
        attribute maxAverageHallWaitPeak : DurationValue = 30 [s];
    }

    part def HallCallStation {
        port callOut : HallCallPort;
    }

    part def CarController {
        port dispatchIn : ~DispatchPort;
        port panelIn : ~PanelPort;
        port loadIn : ~LoadPort;
        port doorCmd : DoorPort;
        port driveCmd : DrivePort;
        port safetyIn : ~SafetyStatusPort;
        // overload threshold in percent of rated load
        attribute overloadThreshold : Real = 110;
    }

    part def DoorOperator {
        port ctrl : ~DoorPort;
    }

    part def DriveUnit {
        port ctrl : ~DrivePort;
        // maximum acceleration in m/s^2
        attribute maxAcceleration : Real = 1.0;
        attribute levellingTolerance : LengthValue = 0.005 [m];
    }

    part def LoadWeighingDevice {
        port loadOut : LoadPort;
    }

    part def SafetyGear {
        port statusOut : SafetyStatusPort;
        // engagement threshold in percent of rated speed
        attribute engagementSpeedThreshold : Real = 115;
    }

    part def CarOperatingPanel {
        port panelOut : PanelPort;
    }

    part def EmergencyIntercom {
        port voiceLink : VoicePort;
    }

    part def ElevatorCar {
        part carController : CarController;
        part doorOperator : DoorOperator;
        part driveUnit : DriveUnit;
        part loadWeigher : LoadWeighingDevice;
        part safetyGear : SafetyGear;
        part carPanel : CarOperatingPanel;
        part intercom : EmergencyIntercom;

        interface panelToCarController : CarPanelInterface connect
            panelEnd ::> carPanel.panelOut to controllerEnd ::> carController.panelIn;
        interface loadToCarController : LoadInterface connect
            loadEnd ::> loadWeigher.loadOut to controllerEnd ::> carController.loadIn;
        interface carControllerToDoor : DoorControlInterface connect
            controllerEnd ::> carController.doorCmd to doorEnd ::> doorOperator.ctrl;
        interface carControllerToDrive : DriveControlInterface connect
            controllerEnd ::> carController.driveCmd to driveEnd ::> driveUnit.ctrl;
        interface safetyToCarController : SafetyStatusInterface connect
            safetyEnd ::> safetyGear.statusOut to controllerEnd ::> carController.safetyIn;
    }

    // External actors
    part def Passenger;

    part def FireAlarmPanel {
        port fireOut : FireSignalPort;
    }

    part def ServiceCentre {
        port voiceLink : ~VoicePort;
    }

    part def ElevatorSystem {
        attribute applicableStandard : String = "EN 81-20";

        part groupController : GroupController;
        part hallCallStation : HallCallStation [1..*];
        part elevatorCar : ElevatorCar [1..*];

        // external actors
        part passenger : Passenger;
        part fireAlarmPanel : FireAlarmPanel;
        part serviceCentre : ServiceCentre;

        interface hallCallToGroup : HallCallInterface connect
            callEnd ::> hallCallStation.callOut to groupEnd ::> groupController.hallCallIn;
        interface fireToGroup : FireSignalInterface connect
            fireEnd ::> fireAlarmPanel.fireOut to groupEnd ::> groupController.fireIn;
        interface groupToCar : DispatchInterface connect
            groupEnd ::> groupController.dispatchOut to carEnd ::> elevatorCar.carController.dispatchIn;
        interface intercomToServiceCentre : VoiceInterface connect
            carEnd ::> elevatorCar.intercom.voiceLink to centreEnd ::> serviceCentre.voiceLink;
    }

    part elevatorSystem : ElevatorSystem;

    // ---------------- Requirements ----------------
    requirement <'EL-1.1'> hallCallAssignment {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
    }

    requirement <'EL-1.2'> directionalServing {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
    }

    requirement <'EL-1.3'> doorReopenOnObstruction {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
    }

    requirement <'EL-1.4'> overloadProtection {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
        subject overloadSubject : CarController;
        attribute overloadLimit : Real = 110;
        require constraint { overloadSubject.overloadThreshold == overloadLimit }
    }

    requirement <'EL-1.5'> fireRecall {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
    }

    requirement <'EL-1.6'> emergencyIntercom {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
    }

    requirement <'EL-2.1'> peakWaitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        subject waitSubject : GroupController;
        attribute maxWait : DurationValue = 30 [s];
        require constraint { waitSubject.maxAverageHallWaitPeak <= maxWait }
    }

    requirement <'EL-2.2'> levellingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        subject levellingSubject : DriveUnit;
        attribute levelLimit : LengthValue = 0.005 [m];
        require constraint { levellingSubject.levellingTolerance <= levelLimit }
    }

    requirement <'EL-2.3'> accelerationLimit {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        subject accelerationSubject : DriveUnit;
        attribute accelerationLimitValue : Real = 1.0;
        require constraint { accelerationSubject.maxAcceleration <= accelerationLimitValue }
    }

    requirement <'EL-2.4'> safetyGearEngagement {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
        subject gearSubject : SafetyGear;
        attribute engagementLimit : Real = 115;
        require constraint { gearSubject.engagementSpeedThreshold == engagementLimit }
    }

    requirement <'EL-2.5'> standardCompliance {
        doc /* The installation shall comply with EN 81-20. */
        subject installationSubject : ElevatorSystem;
        attribute requiredStandard : String = "EN 81-20";
        require constraint { installationSubject.applicableStandard == requiredStandard }
    }

    // ---------------- Satisfaction ----------------
    satisfy hallCallAssignment by elevatorSystem.groupController;
    satisfy directionalServing by elevatorSystem.elevatorCar.carController;
    satisfy doorReopenOnObstruction by elevatorSystem.elevatorCar.doorOperator;
    satisfy overloadProtection by elevatorSystem.elevatorCar.carController;
    satisfy overloadProtection by elevatorSystem.elevatorCar.loadWeigher;
    satisfy overloadProtection by elevatorSystem.elevatorCar.carPanel;
    satisfy fireRecall by elevatorSystem.groupController;
    satisfy fireRecall by elevatorSystem.elevatorCar.carController;
    satisfy emergencyIntercom by elevatorSystem.elevatorCar.intercom;
    satisfy peakWaitingTime by elevatorSystem.groupController;
    satisfy levellingAccuracy by elevatorSystem.elevatorCar.driveUnit;
    satisfy accelerationLimit by elevatorSystem.elevatorCar.driveUnit;
    satisfy safetyGearEngagement by elevatorSystem.elevatorCar.safetyGear;
    satisfy standardCompliance by elevatorSystem;

    // ---------------- Verification ----------------
    verification verifyHallCallAssignment {
        doc /* Test: inject hall calls with known car states and check assignment to the car with the lowest estimated arrival time. */
        subject testSubject : ElevatorSystem;
        objective {
            verify hallCallAssignment;
        }
    }

    verification verifyDirectionalServing {
        doc /* Test: register car calls above and below the car and check that the current direction is served before reversing. */
        subject testSubject : ElevatorSystem;
        objective {
            verify directionalServing;
        }
    }

    verification verifyDoorReopen {
        doc /* Test: place an obstruction in the door path during closing and check that the doors reopen. */
        subject testSubject : ElevatorSystem;
        objective {
            verify doorReopenOnObstruction;
        }
    }

    verification verifyOverload {
        doc /* Test: load the car just below and above 110 % of rated load and check departure inhibition and overload indication. */
        subject testSubject : ElevatorSystem;
        objective {
            verify overloadProtection;
        }
    }

    verification verifyFireRecall {
        doc /* Test: apply the fire signal with cars at various positions and check that all cars park at the ground floor with doors open. */
        subject testSubject : ElevatorSystem;
        objective {
            verify fireRecall;
        }
    }

    verification verifyIntercom {
        doc /* Demonstration: make an emergency call from the car and demonstrate two-way voice contact with the service centre. */
        subject testSubject : ElevatorSystem;
        objective {
            verify emergencyIntercom;
        }
    }

    verification verifyPeakWaitingTime {
        doc /* Analysis: traffic simulation with a peak traffic profile showing an average hall call waiting time of at most 30 s. */
        subject testSubject : ElevatorSystem;
        objective {
            verify peakWaitingTime;
        }
    }

    verification verifyLevelling {
        doc /* Test: measure car-to-landing offset over repeated stops at all floors, empty and loaded. */
        subject testSubject : ElevatorSystem;
        objective {
            verify levellingAccuracy;
        }
    }

    verification verifyAcceleration {
        doc /* Test: record car acceleration with an accelerometer over full travel profiles. */
        subject testSubject : ElevatorSystem;
        objective {
            verify accelerationLimit;
        }
    }

    verification verifySafetyGearTrip {
        doc /* Test: governor tripping speed test and safety gear test. */
        subject testSubject : ElevatorSystem;
        objective {
            verify safetyGearEngagement;
        }
    }

    verification verifyStandardCompliance {
        doc /* Inspection: EN 81-20 conformity assessment by review of design documentation and certificates. */
        subject testSubject : ElevatorSystem;
        objective {
            verify standardCompliance;
        }
    }
}
```