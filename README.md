<!-- Profile Header Banner -->
<div align="center">
  <img src="assets/branding/profile-banner.png" alt="Electrical Design Engineer: System-Level Hardware Development and Applied R&amp;D" width="100%"/>
</div>

<h1 align="center">Hi, I'm Ahmed</h1>

<h3 align="center">
  Electrical Design Engineer | System-Level Hardware Development &amp; Applied R&amp;D
</h3>

<p align="center">
  <a href="https://www.linkedin.com/in/amnlab/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://www.youtube.com/@AMNLab"><img src="https://img.shields.io/badge/YouTube-FF0000?style=flat&logo=youtube&logoColor=white" alt="YouTube"/></a>
</p>

<div align="center">

I'm an electrical engineer working at the system level, from architecture and modeling through hardware, firmware, integration and validation.

<strong>Design Engineer</strong> at LS ELECTRIC Utah, designing custom LV/MV switchgear, protection &amp; control, and power distribution equipment.<br/>
<strong>Hardware, embedded &amp; power systems R&amp;D lead</strong> for FIRE-ACT at the Southern Utah University AI/ML Lab, an ongoing AI-enabled UAV project for early wildfire source localization.<br/>
B.S. Electrical Engineering, Mathematics minor · FAA Part 107 Remote Pilot

</div>

---

## How I Engineer

I treat every project as one system, carried through the same five stages. Each repository below shows where in that cycle the work stands.

| Stage | What it means in my work |
|---|---|
| **1 · Architecture** | Define what the system must do, split it into parts, and fix the interfaces between them before building either side. |
| **2 · Modeling &amp; analysis** | Model the physics or the signal chain first, so parameters are derived and checked rather than guessed. |
| **3 · Hardware** | Turn the architecture into schematics, boards and wiring: power, protection, interfaces and layout. |
| **4 · Firmware** | Layered, documented embedded software that runs the hardware and talks to the rest of the system. |
| **5 · Integration &amp; validation** | Bring the parts together on real hardware or real data, and measure them against what they were meant to do. |

---

## Systems

### Lab attendance system &nbsp;·&nbsp; [RFID-ShiftMate-2](https://github.com/amnxlab/RFID-ShiftMate-2) + [AI-Portal](https://github.com/amnxlab/AI-Portal)
An RFID attendance system for the SUU AI/ML Lab, split into an ESP32 reader and a web portal that share only a written HTTPS interface. The portal is the single record; the reader holds no data and shows only what the portal answers.

**Design history:** [RFID-ShiftMate v1](https://github.com/amnxlab/RFID-ShiftMate) ran end to end as a standalone offline terminal. Version 2 reverses that design so one authoritative system holds every record.

**Status:** v2 firmware builds; hardware assembly is next, and integration testing on hardware has not started.

### DroneAtlas &nbsp;·&nbsp; [Atlas-Drone](https://github.com/amnxlab/Atlas-Drone)
A MATLAB tool that turns real drone measurements (thrust-stand runs, geometry and a bifilar-pendulum inertia test) into a complete parameter set and control allocation matrix for Simulink.

**Status:** v1.0 released, with fit-quality checks on the thrust data and unit tests.

### SmartBot Core &nbsp;·&nbsp; [Void-SmartBot](https://github.com/amnxlab/Void-SmartBot)
A 4-layer mobile-robotics control board: dual-battery input with automatic switching, over-voltage and over-current protection, four DC motor outputs and four encoder inputs, with internal ground and power planes.

**Status:** designed with a full fabrication package; not yet manufactured.

### Optical wireless link &nbsp;·&nbsp; [Optical-Wireless-Communication-System](https://github.com/amnxlab/Optical-Wireless-Communication-System)
A two-node laser link with OOK and Manchester coding, byte framing, CRC-8 error checking and adaptive receive thresholds for changing ambient light.

**Status:** working on hardware; the link has not yet been characterised for error rate against range and light.

### FMCW radar signal chain &nbsp;·&nbsp; [FMCW-Radar-MATLAB-Pipeline](https://github.com/amnxlab/FMCW-Radar-MATLAB-Pipeline)
The full FMCW processing chain in MATLAB: chirp generation, target scene, dechirping, range FFT and range–Doppler map, with physically consistent parameters.

**Status:** simulation only.

### Where each system sits in the cycle

<div align="center">

| System | Architecture | Modeling &amp; analysis | Hardware | Firmware | Integration &amp; validation |
|---|:---:|:---:|:---:|:---:|:---:|
| Lab attendance system | ● | | ◐ | ◐ | ○ |
| DroneAtlas | | ● | | | ● |
| SmartBot Core | ● | | ◐ | | |
| Optical wireless link | ● | | ● | ● | ◐ |
| FMCW radar signal chain | | ● | | | |

<sub>● shown in the repository &nbsp;·&nbsp; ◐ partly done &nbsp;·&nbsp; ○ planned &nbsp;·&nbsp; blank: not part of that project</sub>

</div>

---

## Engineering Tools &amp; Building Blocks

| Repository | What it is |
|---|---|
| [SwitchScope](https://github.com/amnxlab/SwitchScope) | Early-stage assistant that answers questions from MV switchgear specifications, BOMs, drawings and quotes, with verified citations. |
| [Block-Search-AutoCAD-Library](https://github.com/amnxlab/Block-Search-AutoCAD-Library) | Fast search and preview for AutoCAD DWG/DXF block libraries, for reusing electrical drawing content. |
| [Embedded-Drivers](https://github.com/amnxlab/Embedded-Drivers) | Bare-metal STM32 drivers in a layered interface / config / private / program structure. |
| [4-Bit-DAC-Driver](https://github.com/amnxlab/4-Bit-DAC-Driver) | GPIO-based 4-bit DAC driver for the STM32F411RE in the same layered structure. |
| [Antenna-Plotting-Toolkit](https://github.com/amnxlab/Antenna-Plotting-Toolkit) | Turns CST Studio simulation output into publication-quality VSWR, S-parameter and radiation-pattern plots. |
| [Radar-Fusion-Research](https://github.com/amnxlab/Radar-Fusion-Research) | Early research on multi-band (5.8/24 GHz) FMCW radar fusion for UAV detection: single-band models implemented, fusion planned. |
| [AODV-FreeSpace-Research](https://github.com/amnxlab/AODV-FreeSpace-Research) | NS-3 implementation of an energy- and distance-aware AODV routing protocol for free-space MANETs. |
| [NS3-Research](https://github.com/amnxlab/NS3-Research) | NS-3 / AquaSim-NG framework comparing 11 underwater sensor network routing protocols, including energy-aware variants. |
| [ArmAssemblyBasics](https://github.com/amnxlab/ArmAssemblyBasics) | ARMv7-M assembly notes and practice labs, from fundamentals to tooling. |

<sub>My switchgear design work at LS ELECTRIC is professional work and is not published here.</sub>

---

## Credentials

<div align="center">

<table>
  <tr>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/7b594939-c6e9-4466-ba42-cf0a031c2bb5" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-emerging.png?raw=true" width="110" height="110" alt="Altium Emerging Engineer"/>
      </a>
      <br/>
      <strong>Emerging Engineer</strong>
      <br/>
      <sub>Altium Education</sub>
    </td>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/c123c340-fff8-4993-9860-83d89547b033" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-skilled.png?raw=true" width="110" height="110" alt="Altium Skilled Engineer"/>
      </a>
      <br/>
      <strong>Skilled Engineer</strong>
      <br/>
      <sub>Altium Education</sub>
    </td>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/e616b525-899b-47c7-a776-21c2fe280ee0" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-advanced.png?raw=true" width="110" height="110" alt="Altium Advanced Engineer"/>
      </a>
      <br/>
      <strong>Advanced Engineer</strong>
      <br/>
      <sub>Altium Education</sub>
    </td>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/bcd9d9fe-fcf7-4aca-a709-5d6e5ab4e7f2" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-expert.png?raw=true" width="110" height="110" alt="Altium Expert Engineer"/>
      </a>
      <br/>
      <strong>Expert Engineer</strong>
      <br/>
      <sub>Altium Education</sub>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td align="center" width="170">
      <a href="https://certifications.certnexus.com/eac98840-0fe8-49a2-adbc-b1b10d91f117#acc.N7elx2vA" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/OrCAD_Capture_Badge.png?raw=true" width="110" height="110" alt="OrCAD Certified 23.1"/>
      </a>
      <br/>
      <strong>OrCAD Certified 23.1</strong>
      <br/>
      <sub>CertNexus</sub>
    </td>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/85f9e057-e5fb-4786-89b2-9ff4a3ca0ea9" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-pcb-essentials.png?raw=true" width="110" height="110" alt="Altium Accredited PCB Design Essentials"/>
      </a>
      <br/>
      <strong>PCB Design Essentials</strong>
      <br/>
      <sub>Altium Accredited</sub>
    </td>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/4e184d92-4714-4f20-917b-552c1fe88c5d" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-pcb-advanced.png?raw=true" width="110" height="110" alt="Altium Accredited PCB Design Advanced"/>
      </a>
      <br/>
      <strong>PCB Design Advanced</strong>
      <br/>
      <sub>Altium Accredited</sub>
    </td>
    <td align="center" width="170">
      <a href="https://www.credly.com/badges/64df2338-a867-4a31-a2a6-04bc463667ee" target="_blank" rel="noopener noreferrer">
        <img src="https://github.com/amnxlab/amnxlab/blob/main/assets/badges/altium-mixed-signal.png?raw=true" width="110" height="110" alt="Altium Accredited Mixed-Signal Simulation"/>
      </a>
      <br/>
      <strong>Mixed-Signal Simulation</strong>
      <br/>
      <sub>Altium Accredited</sub>
    </td>
  </tr>
</table>

</div>

---

## Tools

<div align="center">

| Stage | Tools |
|---|---|
| Modeling &amp; analysis | MATLAB · Simulink · GNU Octave · LabVIEW · ns-3 · GNU Radio |
| RF &amp; EM simulation | Ansys HFSS · CST Studio Suite · Keysight ADS · Antenna Magus |
| Hardware design | Altium Designer · KiCad · OrCAD · AutoCAD |
| Embedded &amp; firmware | C · C++ · STM32 · ESP32 · FreeRTOS · SPI · I2C · UART · Ethernet |
| Software &amp; tooling | Python · TypeScript · Bash · Linux · Git |

</div>

---

<details>
<summary><strong>Engineering Capability Map</strong> (milestone-based, with evidence for each level)</summary>

<br/>

<div align="center">
  <img src="assets/capability/capability-overview.svg" alt="Electronics and hardware engineering connected to embedded systems, test and validation, systems integration, AI and intelligent sensing, DSP and signal processing, and RF and communications" width="88%"/>
</div>

<div align="center">

Each level is unlocked by a milestone, and each milestone is a public repository you can open and check.

<table>
  <tr>
    <td valign="middle"><strong>Ladder</strong></td>
    <td valign="middle">
      <code>0</code> not assessed &nbsp;
      <code>1</code> foundation &nbsp;
      <code>2</code> designer &nbsp;
      <code>3</code> builder &nbsp;
      <code>4</code> integrator &nbsp;
      <code>5</code> validator &nbsp;
      <code>6</code> practitioner &nbsp;
      <code>7</code> specialist
    </td>
  </tr>
  <tr>
    <td valign="middle"><strong>Reading it</strong></td>
    <td valign="middle">A domain sits at its highest reached milestone, with none skipped below it. Simulation does not unlock a hardware milestone.</td>
  </tr>
  <tr>
    <td valign="middle"><strong>Detail</strong></td>
    <td valign="middle"><a href="docs/capability-evidence.md">Milestones and evidence</a></td>
  </tr>
</table>

<sub>Updated 1 December 2026 | Reviewed every six months</sub>

</div>

</details>

---

<div align="center">
  <sub><a href="https://www.linkedin.com/in/amnlab/">linkedin.com/in/amnlab</a></sub>
</div>
