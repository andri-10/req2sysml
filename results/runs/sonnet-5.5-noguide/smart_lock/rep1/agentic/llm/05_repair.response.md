```sysml
package SmartDoorLockModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------- Items ----------
    item def NfcCredentialExchange;
    item def BleUnlockCommand;
    item def CredentialPresentation;
    item def UnlockCommand;
    item def LockCommand;
    item def MechanicalRelease;
    item def ElectricalPower;
    item def AccessLogRecord;
    item def AccessRightsUpdate;

    // ---------- Port definitions ----------
    port def NfcRfPort {
        inout item exchange : NfcCredentialExchange;
    }
    port def BleRadioPort {
        inout item command : BleUnlockCommand;
    }
    port def CredentialPort {
        out item presentation : CredentialPresentation;
    }
    port def ActuationPort {
        out item unlock : UnlockCommand;
        out item lock : LockCommand;
    }
    port def MechanicalPort {
        out item release : MechanicalRelease;
    }
    port def PowerPort {
        out item power : ElectricalPower;
    }
    port def BackhaulPort {
        inout item logRecord : AccessLogRecord;
        inout item rightsUpdate : AccessRightsUpdate;
    }
    port def CloudLinkPort {
        inout item logRecord : AccessLogRecord;
        inout item rightsUpdate : AccessRightsUpdate;
    }

    // ---------- Interface definitions ----------
    interface def NfcRfInterface {
        end badgeSide : NfcRfPort;
        end readerSide : NfcRfPort;
    }
    interface def BleRadioInterface {
        end phoneSide : BleRadioPort;
        end lockSide : BleRadioPort;
    }
    interface def CredentialInterface {
        end source : CredentialPort;
        end sink : ~CredentialPort;
    }
    interface def ActuationInterface {
        end source : ActuationPort;
        end sink : ~ActuationPort;
    }
    interface def MechanicalInterface {
        end source : MechanicalPort;
        end sink : ~MechanicalPort;
    }
    interface def PowerInterface {
        end source : PowerPort;
        end sink : ~PowerPort;
    }
    interface def BackhaulInterface {
        end lockSide : BackhaulPort;
        end gatewaySide : BackhaulPort;
    }
    interface def CloudLinkInterface {
        end gatewaySide : CloudLinkPort;
        end cloudSide : CloudLinkPort;
    }

    // ---------- Part definitions ----------
    part def NfcReader {
        port rfPort : NfcRfPort;
        port credentialOut : CredentialPort;
    }
    part def BleInterface {
        port radioPort : BleRadioPort;
        port credentialOut : CredentialPort;
    }
    part def AccessController {
        port nfcIn : ~CredentialPort;
        port bleIn : ~CredentialPort;
        port actuationOut : ActuationPort;
        port backhaulPort : BackhaulPort;
        port powerIn : ~PowerPort;
        attribute relockDelay : ISQ::DurationValue = 5 [SI::s];
    }
    part def LockActuator {
        port actuationIn : ~ActuationPort;
        port mechIn : ~MechanicalPort;
    }
    part def InsideHandle {
        port handleIn : ~MechanicalPort;
        port mechOut : MechanicalPort;
    }
    part def PowerSupply {
        port powerOut : PowerPort;
        attribute minimumOpenings : ScalarValues::Integer = 40000;
    }
    part def LockUnit {
        part nfcReader : NfcReader;
        part bleInterface : BleInterface;
        part accessController : AccessController;
        part lockActuator : LockActuator;
        part insideHandle : InsideHandle;
        part powerSupply : PowerSupply;
    }
    part def Gateway {
        port lockSidePort : BackhaulPort;
        port cloudSidePort : CloudLinkPort;
    }
    part def CloudService {
        port gatewayPort : CloudLinkPort;
        attribute maxRightsPropagationTime : ISQ::DurationValue = 60 [SI::s];
    }
    part def NfcBadge {
        port nfcPort : NfcRfPort;
    }
    part def Smartphone {
        port blePort : BleRadioPort;
    }
    part def Occupant {
        port handleOut : MechanicalPort;
    }

    part def SmartDoorLockSystem {
        part lockUnit : LockUnit;
        part gateway : Gateway;
        part cloudService : CloudService;

        // external actors
        part nfcBadge : NfcBadge;
        part smartphone : Smartphone;
        part occupant : Occupant;

        interface badgeToReader : NfcRfInterface
            connect badgeSide ::> nfcBadge.nfcPort to readerSide ::> lockUnit.nfcReader.rfPort;
        interface phoneToBle : BleRadioInterface
            connect phoneSide ::> smartphone.blePort to lockSide ::> lockUnit.bleInterface.radioPort;
        interface readerToController : CredentialInterface
            connect source ::> lockUnit.nfcReader.credentialOut to sink ::> lockUnit.accessController.nfcIn;
        interface bleToController : CredentialInterface
            connect source ::> lockUnit.bleInterface.credentialOut to sink ::> lockUnit.accessController.bleIn;
        interface controllerToActuator : ActuationInterface
            connect source ::> lockUnit.accessController.actuationOut to sink ::> lockUnit.lockActuator.actuationIn;
        interface occupantToHandle : MechanicalInterface
            connect source ::> occupant.handleOut to sink ::> lockUnit.insideHandle.handleIn;
        interface handleToActuator : MechanicalInterface
            connect source ::> lockUnit.insideHandle.mechOut to sink ::> lockUnit.lockActuator.mechIn;
        interface batteryToController : PowerInterface
            connect source ::> lockUnit.powerSupply.powerOut to sink ::> lockUnit.accessController.powerIn;
        interface controllerToGateway : BackhaulInterface
            connect lockSide ::> lockUnit.accessController.backhaulPort to gatewaySide ::> gateway.lockSidePort;
        interface gatewayToCloud : CloudLinkInterface
            connect gatewaySide ::> gateway.cloudSidePort to cloudSide ::> cloudService.gatewayPort;
    }

    part smartDoorLockSystem : SmartDoorLockSystem;

    // ---------- Requirements ----------
    requirement <'LK-1'> nfcOpen {
        doc /* LK-1: The lock shall open when an authorised NFC badge is presented. */
    }

    requirement <'LK-2'> bleOpen {
        doc /* LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
    }

    requirement <'LK-3'> autoRelock {
        doc /* LK-3: The lock shall relock automatically 5 seconds after opening. */
        subject controller : AccessController;
        require constraint { controller.relockDelay == 5 [SI::s] }
    }

    requirement <'LK-4'> accessLogging {
        doc /* LK-4: The lock shall record every access attempt and upload it via the gateway. */
    }

    requirement <'LK-5'> rightsUpdateLatency {
        doc /* LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
        subject cloud : CloudService;
        require constraint { cloud.maxRightsPropagationTime <= 60 [SI::s] }
    }

    requirement <'LK-6'> batteryLife {
        doc /* LK-6: The battery shall last for at least 40,000 openings. */
        subject supply : PowerSupply;
        require constraint { supply.minimumOpenings >= 40000 }
    }

    requirement <'LK-7'> insideOpenable {
        doc /* LK-7: The door shall always be openable from the inside without a credential. */
    }

    requirement <'LK-8'> credentialProtection {
        doc /* LK-8: Credentials shall be protected against cloning and replay attacks. */
    }

    // ---------- Allocations (satisfy) ----------
    satisfy nfcOpen by smartDoorLockSystem.lockUnit.nfcReader;
    satisfy nfcOpen by smartDoorLockSystem.lockUnit.accessController;
    satisfy nfcOpen by smartDoorLockSystem.lockUnit.lockActuator;

    satisfy bleOpen by smartDoorLockSystem.lockUnit.bleInterface;
    satisfy bleOpen by smartDoorLockSystem.lockUnit.accessController;
    satisfy bleOpen by smartDoorLockSystem.lockUnit.lockActuator;

    satisfy autoRelock by smartDoorLockSystem.lockUnit.accessController;

    satisfy accessLogging by smartDoorLockSystem.lockUnit.accessController;
    satisfy accessLogging by smartDoorLockSystem.gateway;

    satisfy rightsUpdateLatency by smartDoorLockSystem.cloudService;
    satisfy rightsUpdateLatency by smartDoorLockSystem.gateway;
    satisfy rightsUpdateLatency by smartDoorLockSystem.lockUnit.accessController;

    satisfy batteryLife by smartDoorLockSystem.lockUnit.powerSupply;

    satisfy insideOpenable by smartDoorLockSystem.lockUnit.insideHandle;

    satisfy credentialProtection by smartDoorLockSystem.lockUnit.accessController;
    satisfy credentialProtection by smartDoorLockSystem.lockUnit.nfcReader;
    satisfy credentialProtection by smartDoorLockSystem.lockUnit.bleInterface;

    // ---------- Verification cases ----------
    verification def VerifyNfcOpen {
        doc /* Method: test. Present authorised and unauthorised NFC badges; the lock must open only for authorised ones. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify nfcOpen;
        }
    }

    verification def VerifyBleOpen {
        doc /* Method: test. Send unlock commands from authorised and unauthorised smartphones over BLE; the lock must open only for authorised ones. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify bleOpen;
        }
    }

    verification def VerifyRelockDelay {
        doc /* Method: test. Measure the time from opening to relock for both credential types; it must equal 5 s within timer tolerance. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify autoRelock;
        }
    }

    verification def VerifyAccessLogging {
        doc /* Method: test. Perform granted and denied attempts on both interfaces; every attempt must appear in the cloud log via the gateway, including attempts made while the gateway is offline. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify accessLogging;
        }
    }

    verification def VerifyRightsUpdateLatency {
        doc /* Method: test. Change or revoke a right in the cloud service and measure the time until the lock applies it; it must be at most 1 minute over repeated trials. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify rightsUpdateLatency;
        }
    }

    verification def VerifyBatteryLife {
        doc /* Method: analysis. Energy budget analysis supported by per-opening current measurement; show at least 40,000 openings. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify batteryLife;
        }
    }

    verification def VerifyInsideRelease {
        doc /* Method: demonstration. With the lock locked, with the battery removed and with the controller faulted, check that the door opens from inside using only the handle. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify insideOpenable;
        }
    }

    verification def VerifyCredentialSecurity {
        doc /* Method: test. Attempt to open with cloned badge or phone credentials and with replayed NFC and BLE exchanges; all must be rejected. Complement with a cryptographic design review. */
        subject sut : SmartDoorLockSystem;
        objective {
            verify credentialProtection;
        }
    }
}
```