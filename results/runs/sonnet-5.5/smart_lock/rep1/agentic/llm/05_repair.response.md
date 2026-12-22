```sysml
package SmartLockSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def NfcFrame;
    item def BleFrame;
    item def CredentialPresentation;
    item def AccessRightsUpdate;
    item def ActuationCommand;
    item def AccessLogRecord;
    item def ElectricalPower;
    item def MechanicalRelease;

    // ---------------- Port definitions ----------------
    port def NfcRfPort {
        inout item nfcData : NfcFrame;
    }
    port def BlePort {
        inout item bleData : BleFrame;
    }
    port def CredentialPort {
        out item presentation : CredentialPresentation;
    }
    port def RightsPort {
        out item update : AccessRightsUpdate;
    }
    port def ActuationPort {
        out item command : ActuationCommand;
    }
    port def LogPort {
        out item record : AccessLogRecord;
    }
    port def PowerPort {
        out item power : ElectricalPower;
    }
    port def MechanicalPort {
        out item release : MechanicalRelease;
    }
    port def BackhaulPort {
        inout item logRecord : AccessLogRecord;
        inout item rightsUpdate : AccessRightsUpdate;
    }

    // ---------------- Interface definitions ----------------
    interface def NfcInterface {
        end badgeEnd : NfcRfPort;
        end readerEnd : NfcRfPort;
    }
    interface def BleInterface {
        end endA : BlePort;
        end endB : BlePort;
    }
    interface def CredentialInterface {
        end producerEnd : CredentialPort;
        end consumerEnd : ~CredentialPort;
    }
    interface def RightsInterface {
        end producerEnd : RightsPort;
        end consumerEnd : ~RightsPort;
    }
    interface def ActuationInterface {
        end producerEnd : ActuationPort;
        end consumerEnd : ~ActuationPort;
    }
    interface def LogInterface {
        end producerEnd : LogPort;
        end consumerEnd : ~LogPort;
    }
    interface def PowerInterface {
        end supplyEnd : PowerPort;
        end loadEnd : ~PowerPort;
    }
    interface def MechanicalInterface {
        end producerEnd : MechanicalPort;
        end consumerEnd : ~MechanicalPort;
    }
    interface def BackhaulInterface {
        end gatewayEnd : BackhaulPort;
        end cloudEnd : BackhaulPort;
    }

    // ---------------- Part definitions ----------------
    part def NfcReader {
        port rf : NfcRfPort;
        port credentialOut : CredentialPort;
        port powerIn : ~PowerPort;
    }
    part def BleRadio {
        port air : BlePort;
        port commandOut : CredentialPort;
        port rightsOut : RightsPort;
        port uploadIn : ~LogPort;
        port gatewayLink : BlePort;
        port powerIn : ~PowerPort;
    }
    part def AccessController {
        port nfcIn : ~CredentialPort;
        port bleIn : ~CredentialPort;
        port rightsIn : ~RightsPort;
        port actuationOut : ActuationPort;
        port logOut : LogPort;
        port powerIn : ~PowerPort;
        attribute relockDelay : DurationValue = 5 [s];
        attribute maxRightsPropagationTime : DurationValue = 60 [s];
    }
    part def AccessLogger {
        port eventIn : ~LogPort;
        port uploadOut : LogPort;
    }
    part def LockActuator {
        port cmdIn : ~ActuationPort;
        port mechIn : ~MechanicalPort;
        port powerIn : ~PowerPort;
    }
    part def InsideRelease {
        port mechOut : MechanicalPort;
    }
    part def Battery {
        port powerOut : PowerPort;
        attribute minOpeningsPerCharge : Integer = 40000;
    }
    part def LockUnit {
        part nfcReader : NfcReader;
        part bleRadio : BleRadio;
        part accessController : AccessController;
        part accessLogger : AccessLogger;
        part lockActuator : LockActuator;
        part insideRelease : InsideRelease;
        part battery : Battery;

        interface readerToController : CredentialInterface connect
            producerEnd ::> nfcReader.credentialOut to consumerEnd ::> accessController.nfcIn;
        interface radioToController : CredentialInterface connect
            producerEnd ::> bleRadio.commandOut to consumerEnd ::> accessController.bleIn;
        interface radioRightsToController : RightsInterface connect
            producerEnd ::> bleRadio.rightsOut to consumerEnd ::> accessController.rightsIn;
        interface controllerToActuator : ActuationInterface connect
            producerEnd ::> accessController.actuationOut to consumerEnd ::> lockActuator.cmdIn;
        interface controllerToLogger : LogInterface connect
            producerEnd ::> accessController.logOut to consumerEnd ::> accessLogger.eventIn;
        interface loggerToRadio : LogInterface connect
            producerEnd ::> accessLogger.uploadOut to consumerEnd ::> bleRadio.uploadIn;
        interface insideReleaseToActuator : MechanicalInterface connect
            producerEnd ::> insideRelease.mechOut to consumerEnd ::> lockActuator.mechIn;
        interface batteryToReader : PowerInterface connect
            supplyEnd ::> battery.powerOut to loadEnd ::> nfcReader.powerIn;
        interface batteryToRadio : PowerInterface connect
            supplyEnd ::> battery.powerOut to loadEnd ::> bleRadio.powerIn;
        interface batteryToController : PowerInterface connect
            supplyEnd ::> battery.powerOut to loadEnd ::> accessController.powerIn;
        interface batteryToActuator : PowerInterface connect
            supplyEnd ::> battery.powerOut to loadEnd ::> lockActuator.powerIn;
    }
    part def Gateway {
        port lockLink : BlePort;
        port cloudLink : BackhaulPort;
    }
    part def CloudService {
        port gatewayLink : BackhaulPort;
    }
    part def NfcBadge {
        port rf : NfcRfPort;
    }
    part def Smartphone {
        port ble : BlePort;
    }

    part def SmartLockSystem {
        part lockUnit : LockUnit;
        part gateway : Gateway;
        // External actors
        part cloudService : CloudService;
        part nfcBadge : NfcBadge;
        part smartphone : Smartphone;

        interface badgeToReader : NfcInterface connect
            badgeEnd ::> nfcBadge.rf to readerEnd ::> lockUnit.nfcReader.rf;
        interface phoneToRadio : BleInterface connect
            endA ::> smartphone.ble to endB ::> lockUnit.bleRadio.air;
        interface radioToGateway : BleInterface connect
            endA ::> lockUnit.bleRadio.gatewayLink to endB ::> gateway.lockLink;
        interface gatewayToCloud : BackhaulInterface connect
            gatewayEnd ::> gateway.cloudLink to cloudEnd ::> cloudService.gatewayLink;
    }

    part smartLockSystem : SmartLockSystem;

    // ---------------- Requirements ----------------
    requirement <'LK-1'> nfcBadgeOpen {
        doc /* LK-1: The lock shall open when an authorised NFC badge is presented. */
    }

    requirement <'LK-2'> bleSmartphoneOpen {
        doc /* LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
    }

    requirement <'LK-3'> automaticRelock {
        doc /* LK-3: The lock shall relock automatically 5 seconds after opening. */
        subject controller : AccessController;
        attribute requiredRelockDelay : DurationValue = 5 [s];
        require constraint { controller.relockDelay == requiredRelockDelay }
    }

    requirement <'LK-4'> accessAttemptLogging {
        doc /* LK-4: The lock shall record every access attempt and upload it via the gateway. */
    }

    requirement <'LK-5'> rightsPropagation {
        doc /* LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
        subject controller : AccessController;
        attribute maxPropagationTime : DurationValue = 60 [s];
        require constraint { controller.maxRightsPropagationTime <= maxPropagationTime }
    }

    requirement <'LK-6'> batteryLife {
        doc /* LK-6: The battery shall last for at least 40,000 openings. */
        subject lockBattery : Battery;
        attribute requiredOpenings : Integer = 40000;
        require constraint { lockBattery.minOpeningsPerCharge >= requiredOpenings }
    }

    requirement <'LK-7'> insideOpenAlways {
        doc /* LK-7: The door shall always be openable from the inside without a credential. */
    }

    requirement <'LK-8'> credentialProtection {
        doc /* LK-8: Credentials shall be protected against cloning and replay attacks. */
    }

    // ---------------- Satisfaction ----------------
    satisfy nfcBadgeOpen by smartLockSystem.lockUnit.nfcReader;
    satisfy nfcBadgeOpen by smartLockSystem.lockUnit.accessController;

    satisfy bleSmartphoneOpen by smartLockSystem.lockUnit.bleRadio;
    satisfy bleSmartphoneOpen by smartLockSystem.lockUnit.accessController;

    satisfy automaticRelock by smartLockSystem.lockUnit.accessController;

    satisfy accessAttemptLogging by smartLockSystem.lockUnit.accessLogger;
    satisfy accessAttemptLogging by smartLockSystem.gateway;

    satisfy rightsPropagation by smartLockSystem.gateway;
    satisfy rightsPropagation by smartLockSystem.lockUnit.accessController;

    satisfy batteryLife by smartLockSystem.lockUnit.battery;

    satisfy insideOpenAlways by smartLockSystem.lockUnit.insideRelease;

    satisfy credentialProtection by smartLockSystem.lockUnit.accessController;

    // ---------------- Verification ----------------
    verification nfcOpenTest {
        subject testSubject : SmartLockSystem;
        objective {
            verify nfcBadgeOpen;
        }
    }

    verification bleOpenTest {
        subject testSubject : SmartLockSystem;
        objective {
            verify bleSmartphoneOpen;
        }
    }

    verification relockTimingTest {
        subject testSubject : SmartLockSystem;
        objective {
            verify automaticRelock;
        }
    }

    verification accessLogUploadTest {
        subject testSubject : SmartLockSystem;
        objective {
            verify accessAttemptLogging;
        }
    }

    verification rightsPropagationTest {
        subject testSubject : SmartLockSystem;
        objective {
            verify rightsPropagation;
        }
    }

    verification batteryLifeAnalysis {
        subject testSubject : SmartLockSystem;
        objective {
            verify batteryLife;
        }
    }

    verification insideReleaseDemonstration {
        subject testSubject : SmartLockSystem;
        objective {
            verify insideOpenAlways;
        }
    }

    verification securityAnalysisAndPenTest {
        subject testSubject : SmartLockSystem;
        objective {
            verify credentialProtection;
        }
    }
}
```