```sysml
package ChargingStationModel {
    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    // ===== Attribute and item definitions =====
    attribute def Percent :> Real;

    item def ChargingSession {
        attribute sessionId : String;
        attribute deliveredEnergy : EnergyValue;
        attribute elapsedTime : TimeValue;
        attribute stateOfCharge : Real;
    }
    attribute def EnergyValue :> Real;
    attribute def TimeValue :> Real;
    attribute def PowerValue :> Real;
    attribute def TemperatureValue :> Real;

    item def AuthorisationRequest;
    item def RemoteStartCommand :> AuthorisationRequest;
    item def RfidCredential :> AuthorisationRequest;
    item def ChargingParameters;
    item def OcppMessage;
    item def MeterValue;
    item def DisplayContent;
    item def DCPower;
    item def StopCommand;
    item def FaultSignal;

    // ===== Port definitions =====
    port def RfidPort { out item credential : RfidCredential; }
    port def VehiclePort {
        out item power : DCPower;
        inout item params : ChargingParameters;
    }
    port def CpoPort {
        inout item messages : OcppMessage;
    }
    port def GridPort { in item acPower; }
    port def DisplayPort { in item content : DisplayContent; }
    port def StopPort { out item stop : StopCommand; }
    port def MeterPort { out item reading : MeterValue; }
    port def InternalControlPort { inout item signals; }
    port def FaultPort { out item fault : FaultSignal; }

    // ===== Part definitions =====
    part def ChargingStation;
    part def RfidReader { port rfid : RfidPort; }
    part def StopButton { port stop : StopPort; }
    part def Display {
        port content : DisplayPort;
        attribute supportedLanguages : String[2..*];
    }
    part def PowerModule {
        attribute maxPower : PowerValue;
        port grid : GridPort;
        port vehicleOut : VehiclePort;
        port ctrl : InternalControlPort;
    }
    part def EnergyMeter {
        attribute accuracyClass : String;
        port reading : MeterPort;
    }
    part def InsulationMonitor {
        attribute reactionTime : TimeValue;
        port fault : FaultPort;
    }
    part def StationController {
        attribute availability : Real;
        port rfidIn : RfidPort;
        port stopIn : StopPort;
        port meterIn : MeterPort;
        port faultIn : FaultPort;
        port displayOut : DisplayPort;
        port cpo : CpoPort;
        port vehicle : VehiclePort;
        port power : InternalControlPort;
    }
    part def CommunicationUnit {
        port cpo : CpoPort;
        attribute tlsClientCertificate : Boolean;
    }
    part def CpoBackend { port station : CpoPort; }
    part def ElectricVehicle { port charge : VehiclePort; }
    part def ElectricalGrid { port out_ : GridPort; }

    // ===== Requirement definitions =====
    requirement def StationRequirement { doc /* Base requirement */ }

    // ===== Requirements =====
    requirement <'EVC-001'> authoriseSession : StationRequirement {
        doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
    }
    requirement <'EVC-002'> negotiateParameters : StationRequirement {
        doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
    }
    requirement <'EVC-003'> deliverPower : StationRequirement {
        doc /* The station shall deliver DC charging power of up to 150 kW. */
        attribute maxPower : PowerValue;
        require constraint { maxPower >= 150 }
    }
    requirement <'EVC-004'> measureEnergy : StationRequirement {
        doc /* The station shall measure the energy delivered in each session. */
    }
    requirement <'EVC-005'> displayChargingInfo : StationRequirement {
        doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
    }
    requirement <'EVC-006'> reportToCpo : StationRequirement {
        doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
    }
    requirement <'EVC-007'> stopOnUserAction : StationRequirement {
        doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
    }
    requirement <'EVC-008'> insulationFaultInterrupt : StationRequirement {
        doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
        attribute interruptTime : TimeValue;
        require constraint { interruptTime <= 0.1 }
    }
    requirement <'EVC-009'> meterCompliance : StationRequirement {
        doc /* The energy meter shall be calibration-law compliant (MID class B). */
    }
    requirement <'EVC-010'> availabilityReq : StationRequirement {
        doc /* The station shall achieve an availability of at least 97 % per calendar year. */
        attribute availability : Real;
        require constraint { availability >= 97.0 }
    }
    requirement <'EVC-011'> operatingTemperature : StationRequirement {
        doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
        attribute minTemp : TemperatureValue;
        attribute maxTemp : TemperatureValue;
        require constraint { minTemp <= -25 and maxTemp >= 45 }
    }
    requirement <'EVC-012'> tlsCommunication : StationRequirement {
        doc /* Communication with the CPO back-end shall use TLS with client certificates. */
    }
    requirement <'EVC-013'> multiLanguage : StationRequirement {
        doc /* User instructions on the display shall be available in at least English and German. */
    }

    // ===== System structure =====
    part chargingStationSystem : ChargingStation {
        part rfidReader : RfidReader;
        part stopButton : StopButton;
        part display : Display {
            attribute :>> supportedLanguages = ("English", "German");
        }
        part powerModule : PowerModule { attribute :>> maxPower = 150; }
        part energyMeter : EnergyMeter { attribute :>> accuracyClass = "MID B"; }
        part insulationMonitor : InsulationMonitor { attribute :>> reactionTime = 0.05; }
        part controller : StationController;
        part commUnit : CommunicationUnit { attribute :>> tlsClientCertificate = true; }

        port vehiclePort : VehiclePort;
        port gridPort : GridPort;

        connection rfidToCtrl connect rfidReader.rfid to controller.rfidIn;
        connection stopToCtrl connect stopButton.stop to controller.stopIn;
        connection meterToCtrl connect energyMeter.reading to controller.meterIn;
        connection faultToCtrl connect insulationMonitor.fault to controller.faultIn;
        connection ctrlToDisplay connect controller.displayOut to display.content;
        connection ctrlToComm connect controller.cpo to commUnit.cpo;
        connection ctrlToPower connect controller.power to powerModule.ctrl;
        connection powerToVehicle connect powerModule.vehicleOut to vehiclePort;
        connection ctrlToVehicle connect controller.vehicle to vehiclePort;
    }

    // ===== External context =====
    part cpoBackend : CpoBackend;
    part vehicle : ElectricVehicle;
    part grid : ElectricalGrid;

    connection cpoLink connect chargingStationSystem.commUnit.cpo to cpoBackend.station;
    connection vehicleLink connect chargingStationSystem.vehiclePort to vehicle.charge;

    // ===== Satisfaction =====
    satisfy 'EVC-001' by chargingStationSystem.controller;
    satisfy 'EVC-002' by chargingStationSystem.controller;
    satisfy 'EVC-003' by chargingStationSystem.powerModule;
    satisfy 'EVC-004' by chargingStationSystem.energyMeter;
    satisfy 'EVC-005' by chargingStationSystem.display;
    satisfy 'EVC-006' by chargingStationSystem.commUnit;
    satisfy 'EVC-007' by chargingStationSystem.controller;
    satisfy 'EVC-008' by chargingStationSystem.insulationMonitor;
    satisfy 'EVC-009' by chargingStationSystem.energyMeter;
    satisfy 'EVC-010' by chargingStationSystem;
    satisfy 'EVC-011' by chargingStationSystem;
    satisfy 'EVC-012' by chargingStationSystem.commUnit;
    satisfy 'EVC-013' by chargingStationSystem.display;

    // ===== Verification =====
    import VerificationCases::*;

    part def TestSubject;

    verification def VerificationCase_Base {
        subject sut : ChargingStation;
        return verdict : VerdictKind;
    }

    verification def VerifyAuthorisation :> VerificationCase_Base {
        objective { verify 'EVC-001'; }
    }
    verification def VerifyNegotiation :> VerificationCase_Base {
        objective { verify 'EVC-002'; }
    }
    verification def VerifyPower :> VerificationCase_Base {
        objective { verify 'EVC-003'; }
    }
    verification def VerifyEnergyMeasurement :> VerificationCase_Base {
        objective { verify 'EVC-004'; }
    }
    verification def VerifyDisplay :> VerificationCase_Base {
        objective { verify 'EVC-005'; }
    }
    verification def VerifyReporting :> VerificationCase_Base {
        objective { verify 'EVC-006'; }
    }
    verification def VerifyStop :> VerificationCase_Base {
        objective { verify 'EVC-007'; }
    }
    verification def VerifyInsulationFault :> VerificationCase_Base {
        objective { verify 'EVC-008'; }
    }
    verification def VerifyMeterCompliance :> VerificationCase_Base {
        objective { verify 'EVC-009'; }
    }
    verification def VerifyAvailability :> VerificationCase_Base {
        objective { verify 'EVC-010'; }
    }
    verification def VerifyTemperature :> VerificationCase_Base {
        objective { verify 'EVC-011'; }
    }
    verification def VerifyTls :> VerificationCase_Base {
        objective { verify 'EVC-012'; }
    }
    verification def VerifyLanguages :> VerificationCase_Base {
        objective { verify 'EVC-013'; }
    }

    verification verifyAuthorisation : VerifyAuthorisation;
    verification verifyNegotiation : VerifyNegotiation;
    verification verifyPower : VerifyPower;
    verification verifyEnergyMeasurement : VerifyEnergyMeasurement;
    verification verifyDisplay : VerifyDisplay;
    verification verifyReporting : VerifyReporting;
    verification verifyStop : VerifyStop;
    verification verifyInsulationFault : VerifyInsulationFault;
    verification verifyMeterCompliance : VerifyMeterCompliance;
    verification verifyAvailability : VerifyAvailability;
    verification verifyTemperature : VerifyTemperature;
    verification verifyTls : VerifyTls;
    verification verifyLanguages : VerifyLanguages;
}
```