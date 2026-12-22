```sysml
package ElevatorGroupSystemModel {

    // ---------- Scalar types ----------
    attribute def Real;
    attribute def Integer;

    // ---------- Items ----------
    item def HallCall;
    item def FireSignal;
    item def CarStatus;
    item def CallAssignment;
    item def ButtonPress;
    item def MotionCommand;
    item def PositionFeedback;
    item def DoorCommand;
    item def DoorStatus;
    item def LoadMeasurement;
    item def OverloadIndication;
    item def SpeedMeasurement;
    item def VoiceChannel;

    // ---------- Port definitions ----------
    port def HallCallPort { out item hallCall : HallCall; }
    port def FireSignalPort { out item fireSignal : FireSignal; }
    port def CarCoordinationPort {
        inout item carStatus : CarStatus;
        inout item callAssignment : CallAssignment;
        inout item fireSignal : FireSignal;
    }
    port def PassengerInputPort { out item buttonPress : ButtonPress; }
    port def DriveControlPort {
        inout item motionCommand : MotionCommand;
        inout item positionFeedback : PositionFeedback;
    }
    port def DoorControlPort {
        inout item doorCommand : DoorCommand;
        inout item doorStatus : DoorStatus;
    }
    port def LoadPort { out item loadMeasurement : LoadMeasurement; }
    port def IndicationPort { out item overloadIndication : OverloadIndication; }
    port def SpeedPort { out item speedMeasurement : SpeedMeasurement; }
    port def VoiceLinkPort { inout item voiceChannel : VoiceChannel; }

    // ---------- Interface definitions ----------
    interface def HallCallInterface {
        end supplier : HallCallPort;
        end consumer : ~HallCallPort;
    }
    interface def FireSignalInterface {
        end supplier : FireSignalPort;
        end consumer : ~FireSignalPort;
    }
    interface def CarCoordinationInterface {
        end endA : CarCoordinationPort;
        end endB : CarCoordinationPort;
    }
    interface def PassengerInputInterface {
        end supplier : PassengerInputPort;
        end consumer : ~PassengerInputPort;
    }
    interface def DriveControlInterface {
        end endA : DriveControlPort;
        end endB : DriveControlPort;
    }
    interface def DoorControlInterface {
        end endA : DoorControlPort;
        end endB : DoorControlPort;
    }
    interface def LoadInterface {
        end supplier : LoadPort;
        end consumer : ~LoadPort;
    }
    interface def IndicationInterface {
        end supplier : IndicationPort;
        end consumer : ~IndicationPort;
    }
    interface def SpeedInterface {
        end supplier : SpeedPort;
        end consumer : ~SpeedPort;
    }
    interface def VoiceLinkInterface {
        end endA : VoiceLinkPort;
        end endB : VoiceLinkPort;
    }

    // ---------- Part definitions ----------
    part def GroupController {
        port hallCallIn : ~HallCallPort;
        port fireIn : ~FireSignalPort;
        port carLink : CarCoordinationPort;
        // seconds
        attribute maxAverageHallWaitTime : Real = 30;
    }

    part def HallCallPanel {
        port passengerIn : ~PassengerInputPort;
        port callOut : HallCallPort;
    }

    part def CarController {
        port groupLink : CarCoordinationPort;
        port panelIn : ~PassengerInputPort;
        port driveCmd : DriveControlPort;
        port doorCmd : DoorControlPort;
        port loadIn : ~LoadPort;
        port overloadIndication : IndicationPort;
        // % of rated load
        attribute overloadThreshold : Real = 110;
        attribute fireRecallFloor : Integer = 0;
    }

    part def CarOperatingPanel {
        port passengerIn : ~PassengerInputPort;
        port callOut : PassengerInputPort;
        port indicationIn : ~IndicationPort;
    }

    part def DriveSubsystem {
        port driveCtrl : DriveControlPort;
        port speedOut : SpeedPort;
        // m/s^2
        attribute maxAcceleration : Real = 1.0;
        // mm
        attribute levellingTolerance : Real = 5;
    }

    part def DoorSystem {
        port doorCtrl : DoorControlPort;
    }

    part def LoadSensor {
        port loadOut : LoadPort;
        // kg
        attribute ratedLoad : Real;
    }

    part def SafetyChain {
        port speedIn : ~SpeedPort;
        // % of rated speed
        attribute safetyGearTripThreshold : Real = 115;
    }

    part def EmergencyIntercom {
        port serviceLink : VoiceLinkPort;
        // hours
        attribute serviceCentreAvailability : Integer = 24;
    }

    part def FireAlarmSystem {
        port fireOut : FireSignalPort;
    }

    part def ServiceCentre {
        port voiceLink : VoiceLinkPort;
    }

    part def ElevatorCar {
        port groupLink : CarCoordinationPort;

        part carController : CarController;
        part carOperatingPanel : CarOperatingPanel;
        part driveSubsystem : DriveSubsystem;
        part doorSystem : DoorSystem;
        part loadSensor : LoadSensor;
        part safetyChain : SafetyChain;
        part emergencyIntercom : EmergencyIntercom;

        bind groupLink = carController.groupLink;

        interface carPanelToController : PassengerInputInterface
            connect carOperatingPanel.callOut to carController.panelIn;
        interface controllerToDrive : DriveControlInterface
            connect carController.driveCmd to driveSubsystem.driveCtrl;
        interface controllerToDoors : DoorControlInterface
            connect carController.doorCmd to doorSystem.doorCtrl;
        interface loadToController : LoadInterface
            connect loadSensor.loadOut to carController.loadIn;
        interface overloadToPanel : IndicationInterface
            connect carController.overloadIndication to carOperatingPanel.indicationIn;
        interface speedToSafety : SpeedInterface
            connect driveSubsystem.speedOut to safetyChain.speedIn;
    }

    part def ElevatorGroupSystem {
        part groupController : GroupController;
        part hallCallPanel : HallCallPanel;
        part elevatorCar : ElevatorCar[1..*];
        part fireAlarmSystem : FireAlarmSystem;
        part serviceCentre : ServiceCentre;

        interface hallCallToGroup : HallCallInterface
            connect hallCallPanel.callOut to groupController.hallCallIn;
        interface fireToGroup : FireSignalInterface
            connect fireAlarmSystem.fireOut to groupController.fireIn;
        interface groupToCarController : CarCoordinationInterface
            connect groupController.carLink to elevatorCar.carController.groupLink;
        interface intercomToService : VoiceLinkInterface
            connect elevatorCar.emergencyIntercom.serviceLink to serviceCentre.voiceLink;
    }

    part elevatorGroupSystem : ElevatorGroupSystem;

    // ---------- Requirements ----------
    requirement <'EL-1.1'> hallCallAssignment {
        doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
    }

    requirement <'EL-1.2'> directionalServing {
        doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
    }

    requirement <'EL-1.3'> doorReopen {
        doc /* The doors shall reopen when an obstruction is detected while closing. */
    }

    requirement <'EL-1.4'> overloadInhibit {
        doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
        subject controller : CarController;
        require constraint { controller.overloadThreshold == 110 }
    }

    requirement <'EL-1.5'> fireRecall {
        doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
    }

    requirement <'EL-1.6'> emergencyIntercomContact {
        doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
        subject intercom : EmergencyIntercom;
        require constraint { intercom.serviceCentreAvailability == 24 }
    }

    requirement <'EL-2.1'> waitingTime {
        doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
        subject controller : GroupController;
        require constraint { controller.maxAverageHallWaitTime <= 30 }
    }

    requirement <'EL-2.2'> levellingAccuracy {
        doc /* The car shall stop level with the landing within ±5 mm. */
        subject drive : DriveSubsystem;
        require constraint { drive.levellingTolerance <= 5 }
    }

    requirement <'EL-2.3'> carAcceleration {
        doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
        subject drive : DriveSubsystem;
        require constraint { drive.maxAcceleration <= 1.0 }
    }

    requirement <'EL-2.4'> safetyGearEngagement {
        doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
        subject chain : SafetyChain;
        require constraint { chain.safetyGearTripThreshold == 115 }
    }

    requirement <'EL-2.5'> standardCompliance {
        doc /* The installation shall comply with EN 81-20. */
    }

    // ---------- Satisfy (allocations) ----------
    satisfy hallCallAssignment by elevatorGroupSystem.groupController;
    satisfy directionalServing by elevatorGroupSystem.elevatorCar.carController;
    satisfy doorReopen by elevatorGroupSystem.elevatorCar.doorSystem;
    satisfy overloadInhibit by elevatorGroupSystem.elevatorCar.carController;
    satisfy overloadInhibit by elevatorGroupSystem.elevatorCar.loadSensor;
    satisfy fireRecall by elevatorGroupSystem.elevatorCar.carController;
    satisfy emergencyIntercomContact by elevatorGroupSystem.elevatorCar.emergencyIntercom;
    satisfy waitingTime by elevatorGroupSystem.groupController;
    satisfy levellingAccuracy by elevatorGroupSystem.elevatorCar.driveSubsystem;
    satisfy carAcceleration by elevatorGroupSystem.elevatorCar.driveSubsystem;
    satisfy safetyGearEngagement by elevatorGroupSystem.elevatorCar.safetyChain;
    satisfy standardCompliance by elevatorGroupSystem.elevatorCar;

    // ---------- Verification cases ----------
    verification def verifyHallCallAssignment {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify hallCallAssignment; }
    }

    verification def verifyDirectionalServing {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify directionalServing; }
    }

    verification def verifyDoorReopen {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify doorReopen; }
    }

    verification def verifyOverload {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify overloadInhibit; }
    }

    verification def verifyFireRecall {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify fireRecall; }
    }

    verification def verifyIntercom {
        // method: demonstration
        subject sut : ElevatorGroupSystem;
        objective { verify emergencyIntercomContact; }
    }

    verification def verifyWaitingTime {
        // method: analysis
        subject sut : ElevatorGroupSystem;
        objective { verify waitingTime; }
    }

    verification def verifyLevelling {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify levellingAccuracy; }
    }

    verification def verifyAcceleration {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify carAcceleration; }
    }

    verification def verifySafetyGear {
        // method: test
        subject sut : ElevatorGroupSystem;
        objective { verify safetyGearEngagement; }
    }

    verification def verifyStandardCompliance {
        // method: inspection
        subject sut : ElevatorGroupSystem;
        objective { verify standardCompliance; }
    }
}
```