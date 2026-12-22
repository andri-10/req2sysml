```sysml
package EpsSubsystemModel {

    // ------------------------------------------------------------
    // Items
    // ------------------------------------------------------------
    item def PowerFlow;
    item def HeatFlow;
    item def StatusData;
    item def BatteryStatus :> StatusData;
    item def BusStatus :> StatusData;
    item def SwitchCommand;
    item def TelemetryRequest;
    item def TelemetryFrame;

    // ------------------------------------------------------------
    // Port definitions
    // ------------------------------------------------------------
    port def SolarPowerPort {
        ref item powerFlow : PowerFlow;
    }

    port def BatteryPowerPort {
        ref item powerFlow : PowerFlow;
    }

    port def BusPowerPort {
        ref item powerFlow : PowerFlow;
    }

    port def PayloadPowerPort {
        ref item powerFlow : PowerFlow;
    }

    port def ThermalPort {
        ref item heatFlow : HeatFlow;
    }

    port def StatusPort {
        ref item statusData : StatusData;
    }

    port def SwitchControlPort {
        ref item switchCommand : SwitchCommand;
    }

    port def CommandPort {
        ref item telemetryRequest : TelemetryRequest;
    }

    port def TelemetryPort {
        ref item telemetryFrame : TelemetryFrame;
    }

    // ------------------------------------------------------------
    // Interface definition (OBC data interface)
    // ------------------------------------------------------------
    interface def ObcDataInterface {
        doc /* OBC data interface: housekeeping telemetry request and report. Protocol, data rates and message formats are not specified. */
        end obcSide;
        end epsSide;
    }

    // ------------------------------------------------------------
    // Requirements
    // ------------------------------------------------------------
    requirement <'EPS-010'> eps010Mppt {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
    }

    requirement <'EPS-020'> eps020Storage {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
    }

    requirement <'EPS-030'> eps030BusRegulation {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
        attribute regulated3v3Voltage : ScalarValues::Real;
        attribute regulated5vVoltage : ScalarValues::Real;
        require constraint { regulated3v3Voltage == 3.3 }
        require constraint { regulated5vVoltage == 5 }
    }

    requirement <'EPS-040'> eps040ChannelSwitching {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
    }

    requirement <'EPS-050'> eps050Telemetry {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
    }

    requirement <'EPS-060'> eps060LoadShed {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        attribute batteryVoltage : ScalarValues::Real;
        require constraint { batteryVoltage < 6.4 }
    }

    requirement <'EPS-070'> eps070BatteryHeating {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        attribute batteryTemperature : ScalarValues::Real;
        require constraint { batteryTemperature < 0 }
    }

    requirement <'EPS-080'> eps080OrbitAveragePower {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        attribute orbitAveragePower : ScalarValues::Real;
        require constraint { orbitAveragePower >= 6 }
    }

    requirement <'EPS-090'> eps090MassBudget {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        attribute totalMass : ScalarValues::Real;
        require constraint { totalMass <= 350 }
    }

    requirement <'EPS-100'> eps100LatchUpRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
    }

    requirement <'EPS-110'> eps110TotalIonisingDose {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        attribute totalIonisingDose : ScalarValues::Real;
        require constraint { totalIonisingDose == 10 }
    }

    // ------------------------------------------------------------
    // Part definitions: EPS internal components
    // ------------------------------------------------------------
    part def MpptHarvester {
        doc /* Maximum-power-point-tracking converter that harvests power from the solar arrays and charges the battery pack. */
        in port solarIn : SolarPowerPort;
        out port batteryOut : BatteryPowerPort;
        attribute orbitAveragePowerEol : ScalarValues::Real = 6; // W
    }

    part def BatteryPack {
        doc /* Lithium-ion battery pack that stores energy for eclipse operation and reports its voltage and temperature. */
        in port chargeIn : BatteryPowerPort;
        out port powerOut : BatteryPowerPort;
        in port heatIn : ThermalPort;
        out port statusOut : StatusPort;
        attribute chemistry : ScalarValues::String = "lithium-ion";
    }

    part def BatteryHeater {
        doc /* Heater that warms the battery pack when its temperature falls below 0 °C. */
        in port powerIn : BatteryPowerPort;
        out port heatOut : ThermalPort;
        attribute heatOnTemperature : ScalarValues::Real = 0; // °C
    }

    part def BusRegulator {
        doc /* Produces the regulated 3.3 V and 5 V buses, passes the unregulated battery bus through, detects and recovers from single-event latch-up, and reports bus status. */
        in port batteryIn : BatteryPowerPort;
        out port regulated3v3Out : BusPowerPort;
        out port regulated5vOut : BusPowerPort;
        out port batteryBusOut : BatteryPowerPort;
        out port statusOut : StatusPort;
        attribute regulated3v3Voltage : ScalarValues::Real = 3.3; // V
        attribute regulated5vVoltage : ScalarValues::Real = 5; // V
    }

    part def PayloadSwitchArray {
        doc /* Provides each payload output with an individually switchable, current-limited channel. */
        in port busIn : BusPowerPort;
        out port payloadOut : PayloadPowerPort;
        in port commandIn : SwitchControlPort;
    }

    part def LoadShedController {
        doc /* Monitors battery voltage and commands the payload switch channels off when the voltage falls below 6.4 V. */
        in port batteryStatusIn : StatusPort;
        out port switchCmdOut : SwitchControlPort;
        attribute undervoltageThreshold : ScalarValues::Real = 6.4; // V
    }

    part def HousekeepingTelemetry {
        doc /* Collects bus voltages, bus currents and battery temperature and returns them to the OBC when requested. */
        in port busStatusIn : StatusPort;
        in port batteryStatusIn : StatusPort;
        in port requestIn : CommandPort;
        out port telemetryOut : TelemetryPort;
    }

    // ------------------------------------------------------------
    // Part definitions: electronics assembly
    // ------------------------------------------------------------
    part def EpsBoardAssembly {
        doc /* Electronics assembly that groups the EPS boards. Carries the total mass budget for boards and battery, and the total ionising dose tolerance for the electronics. */
        attribute totalMassLimit : ScalarValues::Real = 350; // g
        attribute totalIonisingDoseTolerance : ScalarValues::Real = 10; // krad

        part mpptHarvester : MpptHarvester;
        part busRegulator : BusRegulator;
        part payloadSwitchArray : PayloadSwitchArray;
        part loadShedController : LoadShedController;
        part housekeepingTelemetry : HousekeepingTelemetry;
    }

    // ------------------------------------------------------------
    // Part definitions: EPS subsystem
    // ------------------------------------------------------------
    part def EpsSubsystem {
        doc /* Electrical power subsystem of the spacecraft. */

        part epsBoardAssembly : EpsBoardAssembly;
        part batteryPack : BatteryPack;
        part batteryHeater : BatteryHeater;

        // Internal connections
        connection batteryCharge connect epsBoardAssembly.mpptHarvester.batteryOut to batteryPack.chargeIn;
        connection batteryToRegulator connect batteryPack.powerOut to epsBoardAssembly.busRegulator.batteryIn;
        connection regulated5vToSwitch connect epsBoardAssembly.busRegulator.regulated5vOut to epsBoardAssembly.payloadSwitchArray.busIn;
        connection heaterPower connect epsBoardAssembly.busRegulator.batteryBusOut to batteryHeater.powerIn;
        connection heatToBattery connect batteryHeater.heatOut to batteryPack.heatIn;
        connection batteryStatusToLoadShed connect batteryPack.statusOut to epsBoardAssembly.loadShedController.batteryStatusIn;
        connection loadShedCommand connect epsBoardAssembly.loadShedController.switchCmdOut to epsBoardAssembly.payloadSwitchArray.commandIn;
        connection batteryStatusToTelemetry connect batteryPack.statusOut to epsBoardAssembly.housekeepingTelemetry.batteryStatusIn;
        connection busStatusToTelemetry connect epsBoardAssembly.busRegulator.statusOut to epsBoardAssembly.housekeepingTelemetry.busStatusIn;

        // Allocations (requirement satisfaction)
        satisfy eps010Mppt by epsBoardAssembly.mpptHarvester;
        satisfy eps020Storage by batteryPack;
        satisfy eps030BusRegulation by epsBoardAssembly.busRegulator;
        satisfy eps040ChannelSwitching by epsBoardAssembly.payloadSwitchArray;
        satisfy eps050Telemetry by epsBoardAssembly.housekeepingTelemetry;
        satisfy eps060LoadShed by epsBoardAssembly.loadShedController;
        satisfy eps070BatteryHeating by batteryHeater;
        satisfy eps080OrbitAveragePower by epsBoardAssembly.mpptHarvester;
        satisfy eps090MassBudget by epsBoardAssembly;
        satisfy eps090MassBudget by batteryPack;
        satisfy eps100LatchUpRecovery by epsBoardAssembly.busRegulator;
        satisfy eps110TotalIonisingDose by epsBoardAssembly;
        satisfy eps110TotalIonisingDose by batteryPack;
    }

    // ------------------------------------------------------------
    // External actors and system context
    // ------------------------------------------------------------
    part def SolarArrays {
        doc /* External body-mounted solar arrays supplying power to the harvester. */
        out port powerOut : SolarPowerPort;
    }

    part def Obc {
        doc /* External on-board computer that requests telemetry and may command payload switch channels. */
        out port requestOut : CommandPort;
        in port telemetryIn : TelemetryPort;
        out port switchCmdOut : SwitchControlPort;
    }

    part def Payloads {
        doc /* External payloads consuming power through the switched channels. */
        in port powerIn : PayloadPowerPort;
    }

    part def EpsContext {
        doc /* System context: EPS subsystem with its external actors. */
        part eps : EpsSubsystem;
        part solarArrays : SolarArrays;
        part obc : Obc;
        part payloads : Payloads;

        connection solarHarvest connect solarArrays.powerOut to eps.epsBoardAssembly.mpptHarvester.solarIn;
        connection payloadFeed connect eps.epsBoardAssembly.payloadSwitchArray.payloadOut to payloads.powerIn;
        connection obcSwitchCommand connect obc.switchCmdOut to eps.epsBoardAssembly.payloadSwitchArray.commandIn;
        interface telemetryRequest : ObcDataInterface connect obc.requestOut to eps.epsBoardAssembly.housekeepingTelemetry.requestIn;
        interface telemetryReport : ObcDataInterface connect eps.epsBoardAssembly.housekeepingTelemetry.telemetryOut to obc.telemetryIn;
    }

    // ------------------------------------------------------------
    // Verification cases
    // ------------------------------------------------------------
    verification verifyMpptTracking {
        doc /* Method: test. Sweep the solar array simulator I-V curve and confirm the harvester operates at maximum power point. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps010Mppt;
        }
    }

    verification verifyEclipseStorage {
        doc /* Method: demonstration. Run a simulated eclipse discharge cycle on the battery pack and confirm energy supply to the bus. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps020Storage;
        }
    }

    verification verifyBusRegulation {
        doc /* Method: test. Measure the 3.3 V and 5 V outputs across input range and load, and confirm the unregulated battery bus is present. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps030BusRegulation;
        }
    }

    verification verifyChannelSwitching {
        doc /* Method: test. Switch each channel on and off individually and confirm current limiting at the set limit. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps040ChannelSwitching;
        }
    }

    verification verifyHousekeepingReport {
        doc /* Method: test. Request telemetry from the OBC and compare the reported bus voltages, currents and battery temperature with reference measurements. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps050Telemetry;
        }
    }

    verification verifyLoadShedding {
        doc /* Method: test. Lower the battery voltage in a test fixture and confirm non-essential loads switch off below 6.4 V. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps060LoadShed;
        }
    }

    verification verifyBatteryHeating {
        doc /* Method: test. Cool the battery pack in a thermal chamber below 0 °C and confirm the heater activates. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps070BatteryHeating;
        }
    }

    verification verifyOrbitAveragePower {
        doc /* Method: analysis. Compute end-of-life orbit-average power from array degradation and eclipse profile, and confirm at least 6 W. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps080OrbitAveragePower;
        }
    }

    verification verifyMassBudget {
        doc /* Method: inspection. Weigh the EPS boards and battery pack and confirm the total does not exceed 350 g. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps090MassBudget;
        }
    }

    verification verifyLatchUpRecovery {
        doc /* Method: test. Inject a latch-up event with a heavy-ion or pulsed-laser source and confirm automatic recovery. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps100LatchUpRecovery;
        }
    }

    verification verifyTidTolerance {
        doc /* Method: test. Irradiate representative electronics and battery samples to 10 krad and confirm functional performance afterwards. */
        subject testedSystem : EpsSubsystem;
        objective {
            verify eps110TotalIonisingDose;
        }
    }
}
```