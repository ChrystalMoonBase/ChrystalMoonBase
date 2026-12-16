# CMB Excavator — Wiring concept

**Status:** block-level concept **[W]**. Voltages and connectors are not chosen. The CMB8LF prototype uses 24 V BLDC with moteus controllers on CAN ([CMB8LF BOM v6](../CMB8LF_v1/CMB8LF_v1_BOM_v6.md)); a common bus approach is proposed here only for fleet consistency.

```mermaid
flowchart LR
  subgraph SEALED[Sealed body]
    B1[Battery pack A] --- BUS
    B2[Battery pack B] --- BUS
    BUS[Isolated power bus + fuses]
    C1[Computer 1] --- CAN
    C2[Computer 2] --- CAN
    CAN[CAN bus]
    BUS --> MC[Motor controllers x6]
    CAN --> MC
    MC --> M[Motors x6]
    BUS --> H[Zone heaters]
    CAN --> S[Sensors, thermal, tilt]
    BUS --> R[Radiator loop / heat switch]
  end
  M == magnetic coupling through wall ==> W[Wheel modules x6]
  S --- EYES[Cameras / lidar behind windows]
```

Principles **[W]**:

* Every pack can be isolated; a failed pack or short must not take down the bus.
* Two computers, each able to run the robot; a watchdog decides who is in charge.
* No electrical connector crosses the outer wall except sensor windows and the charging contact. Charging contact is a dust route **[?]**; inductive charging is an alternative.
* Hibernation: computers and battery are isolated from the bus; a minimal wake circuit restarts them at dawn (concept from NASA Glenn work, see [`thermal-and-power.md`](thermal-and-power.md)).
