```sysml
package SmartDoorLockModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def Credential;
    item def UnlockCommand;
    item def AccessRights;
    item def CloudUpdate;
    item def AccessDecision;
    item def AccessRecord;
    item def ActuatorCommand;
    item def Energy;

    // ---------------- Ports ----------------
    port def NfcRadioPort {
        out item credential : Credential;
    }
    port def BleRadioPort {
        out item command : UnlockCommand;
    }
    port def CredentialPort {
        out item credential : Credential;
    }
    port def CommandPort {
        out item command : UnlockCommand;
    }
    port def RightsPort {
        out item rights : AccessRights;
    }
    port def AccessDecisionPort {
        out item decision : AccessDecision;
    }
    port def RecordPort {
        out item record : AccessRecord;
    }
    port def ActuatorPort {
        out item actuatorCommand : ActuatorCommand;
    }
    port def PowerPort {
        out item energy : Energy;
    }
    port def GatewayPort {
        inout item cloudUpdate : CloudUpdate;
        inout item accessRecord : AccessRecord;
    }

    // ---------------- Components ----------------
    part def NfcReader {
        port radioIn : NfcRadioPort;
        port credentialOut : CredentialPort;
    }

    part def BleInterface {
        port radioIn : BleRadioPort;
        port commandOut : CommandPort;
    }

    part def CredentialVerifier {
        port nfcIn : ~CredentialPort;
        port bleIn : ~CommandPort;
        port rightsIn : ~RightsPort;
        port decisionOut : AccessDecisionPort;
        port attemptOut : RecordPort;
    }

    part def AccessRightsStore {
        attribute propagationLimit : DurationValue = 1 [min];
        port updateIn : ~RightsPort;
        port rightsOut : RightsPort;
    }

    part def LockController {
        attribute relockDelay : DurationValue = 5 [s];
        port decisionIn : ~AccessDecisionPort;
        port actuatorOut : ActuatorPort;
    }

    part def LockActuator {
        port commandIn : ~ActuatorPort;
        port powerIn : ~PowerPort;
    }

    part def AccessLogger {
        port attemptIn : ~RecordPort;
        port recordOut : RecordPort;
    }

    part def GatewayLink {
        port recordIn : ~RecordPort;
        port rightsOut : RightsPort;
        port cloudPort : GatewayPort;
    }

    part def BatteryPack {
        attribute openingCapacity : Real = 40000;
        port powerOut : PowerPort;
    }

    part def NfcBadge {
        port radioOut : NfcRadioPort;
    }

    part def Smartphone {
        port radioOut : BleRadioPort;
    }

    part def CloudService {
        port link : GatewayPort;
    }

    part def SmartDoorLock {
        part nfcReader : NfcReader;
        part bleInterface : BleInterface;
        part credentialVerifier : CredentialVerifier;
        part accessRightsStore : AccessRightsStore;
        part lockController : LockController;
        part lockActuator : LockActuator;
        part accessLogger : AccessLogger;
        part gatewayLink : GatewayLink;
        part batteryPack : BatteryPack;

        connect nfcReader.credentialOut to credentialVerifier.nfcIn;
        connect bleInterface.commandOut to credentialVerifier.bleIn;
        connect accessRightsStore.rightsOut to credentialVerifier.rightsIn;
        connect gatewayLink.rightsOut to accessRightsStore.updateIn;
        connect credentialVerifier.decisionOut to lockController.decisionIn;
        connect lockController.actuatorOut to lockActuator.commandIn;
        connect credentialVerifier.attemptOut to accessLogger.attemptIn;
        connect accessLogger.recordOut to gatewayLink.recordIn;
        connect batteryPack.powerOut to lockActuator.powerIn;
    }

    // ---------------- Top-level usages ----------------
    part smartDoorLock : SmartDoorLock;

    part nfcBadge : NfcBadge;
    part smartphone : Smartphone;
    part cloudService : CloudService;

    // ---------------- Requirements ----------------
    requirement <'LK-1'> nfcUnlock {
        doc /* The lock shall open when an authorised NFC badge is presented. */
    }

    requirement <'LK-2'> bleUnlock {
        doc /* The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
    }

    requirement <'LK-3'> autoRelock {
        doc /* The lock shall relock automatically 5 seconds after opening. */
        subject lockController : LockController;
        attribute relockDelayLimit : DurationValue = 5 [s];
        require constraint { lockController.relockDelay == relockDelayLimit }
    }

    requirement <'LK-4'> accessLogging {
        doc /* The lock shall record every access attempt and upload the record via the gateway. */
    }

    requirement <'LK-5'> rightsPropagationLatency {
        doc /* The lock shall apply updated access rights within 1 minute of a change in the cloud service. */
        subject accessRightsStore : AccessRightsStore;
        attribute maxPropagationTime : DurationValue = 1 [min];
        require constraint { accessRightsStore.propagationLimit <= maxPropagationTime }
    }

    requirement <'LK-6'> batteryOpenings {
        doc /* The battery shall support at least 40,000 openings. */
        subject batteryPack : BatteryPack;
        attribute minOpenings : Real = 40000;
        require constraint { batteryPack.openingCapacity >= minOpenings }
    }

    requirement <'LK-7'> insideRelease {
        doc /* The lock shall keep the door openable from the inside without a credential at all times. */
    }

    requirement <'LK-8'> credentialProtection {
        doc /* The lock shall protect credentials against cloning and replay attacks. */
    }

    // ---------------- Satisfaction ----------------
    satisfy nfcUnlock by smartDoorLock.nfcReader;
    satisfy nfcUnlock by smartDoorLock.credentialVerifier;
    satisfy nfcUnlock by smartDoorLock.lockController;

    satisfy bleUnlock by smartDoorLock.bleInterface;
    satisfy bleUnlock by smartDoorLock.credentialVerifier;
    satisfy bleUnlock by smartDoorLock.lockController;

    satisfy autoRelock by smartDoorLock.lockController;

    satisfy accessLogging by smartDoorLock.accessLogger;
    satisfy accessLogging by smartDoorLock.gatewayLink;

    satisfy rightsPropagationLatency by smartDoorLock.accessRightsStore;
    satisfy rightsPropagationLatency by smartDoorLock.gatewayLink;

    satisfy batteryOpenings by smartDoorLock.batteryPack;

    satisfy insideRelease by smartDoorLock.lockActuator;

    satisfy credentialProtection by smartDoorLock.credentialVerifier;

    // ---------------- Verification ----------------
    verification verifyNfcUnlock {
        subject testSubject : SmartDoorLock;
        objective {
            verify nfcUnlock;
        }
    }

    verification verifyBleUnlock {
        subject testSubject : SmartDoorLock;
        objective {
            verify bleUnlock;
        }
    }

    verification verifyRelockDelay {
        subject testSubject : SmartDoorLock;
        objective {
            verify autoRelock;
        }
    }

    verification verifyAccessLogging {
        subject testSubject : SmartDoorLock;
        objective {
            verify accessLogging;
        }
    }

    verification verifyRightsLatency {
        subject testSubject : SmartDoorLock;
        objective {
            verify rightsPropagationLatency;
        }
    }

    verification verifyBatteryCycles {
        subject testSubject : SmartDoorLock;
        objective {
            verify batteryOpenings;
        }
    }

    verification verifyInsideRelease {
        subject testSubject : SmartDoorLock;
        objective {
            verify insideRelease;
        }
    }

    verification verifyCredentialSecurity {
        subject testSubject : SmartDoorLock;
        objective {
            verify credentialProtection;
        }
    }
}
```