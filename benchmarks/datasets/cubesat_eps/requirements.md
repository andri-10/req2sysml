# CubeSat Electrical Power Subsystem - Requirements

The electrical power subsystem (EPS) of a 3U CubeSat generates, stores and distributes electrical power. The on-board computer (OBC) and the payload are external to the EPS.

## 1. Context

The satellite will operate in a 550 km sun-synchronous orbit.

## 2. System requirements

EPS-010 The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.

EPS-020 The EPS shall store energy in a lithium-ion battery pack for eclipse operation.

EPS-030 The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.

EPS-040 Each payload output shall have an individually switchable, current-limited channel.

EPS-050 The EPS shall report bus voltages, currents and battery temperature to the OBC on request.

EPS-060 The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.

EPS-070 The EPS shall heat the battery when its temperature falls below 0 °C.

EPS-080 The EPS shall provide an orbit-average power of at least 6 W at end of life.

EPS-090 The EPS boards and battery shall have a total mass not exceeding 350 g.

EPS-100 The EPS shall recover automatically from a single-event latch-up.

EPS-110 The EPS shall withstand a total ionising dose of 10 krad.
