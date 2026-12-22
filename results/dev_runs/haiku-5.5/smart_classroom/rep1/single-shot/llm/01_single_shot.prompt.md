# SYSTEM

[stage:single_shot] You are an expert SysML v2 modeler and requirements engineer. You write
syntactically valid SysML v2 textual notation accepted by the OMG SysML v2 Pilot Implementation. You
never use SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



# USER

Read the requirements document below and produce, in one step, a complete SysML v2 model of the system:
requirements (one requirement usage per source requirement, with the original requirement ID as the
short name, e.g. `requirement <'REQ-001'> name`, or `<'R-001'>`, `<'R-002'>` ... in document order when
the source has no IDs), part definitions and usages, ports, connections, attributes and constraints,
satisfaction relationships for every requirement and verification cases for every requirement.

<document name="requirements.md">
# Smart Classroom System — Requirements Specification

> **Provenance:** SYNTHETIC example written for the Req2SysML project (2026). It is *not* the
> original Smart Classroom requirements document referenced in the literature, which was not
> available to the authors. License: CC BY 4.0.

## 1. Purpose and scope

The Smart Classroom System (SCS) automates lighting, climate, attendance and presentation equipment
in a university classroom with up to 60 students. The campus identity management service and the
building management system are external to the SCS.

## 2. Functional requirements

- **SC-F01**: The system shall detect whether the classroom is occupied using presence sensors.
- **SC-F02**: The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.
- **SC-F03**: The system shall adjust the light intensity according to the measured daylight level.
- **SC-F04**: The system shall regulate the room temperature to the set point configured by the facility manager.
- **SC-F05**: The system shall record student attendance by reading student ID cards at the classroom entrance.
- **SC-F06**: The system shall send attendance records to the campus identity management service at the end of each lecture.
- **SC-F07**: The lecturer shall be able to start the projector and select the video input from the lectern control panel.
- **SC-F08**: The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm.
- **SC-F09**: The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.
- **SC-F10**: The system shall allow the facility manager to configure schedules and set points remotely.

## 3. Non-functional requirements

- **SC-N01**: The lights shall respond to an occupancy change within 2 seconds.
- **SC-N02**: The room temperature shall be kept within ±1 °C of the set point during lectures.
- **SC-N03**: Attendance data shall be encrypted in transit and at rest.
- **SC-N04**: Only authenticated facility managers shall be able to change configuration settings.
- **SC-N05**: The lectern control panel shall be usable by a first-time lecturer without training.
- **SC-N06**: The system shall be available 99.5 % of the time during teaching hours.
- **SC-N07**: The system shall continue basic lighting control if the network connection to the campus services is lost.
- **SC-N08**: The system should be easy to maintain.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

