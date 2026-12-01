# Engineering Capability Evidence Report

**Assessment date:** 1 December 2026
**Next scheduled review:** June 2027
**Scope:** 41 public repositories under [`github.com/amnxlab`](https://github.com/amnxlab)
**Assessed by:** repository audit — README files, source trees, commit history, documentation, tests and published artifacts

> These are **evidence maturity levels**, not certified skill ratings. They describe how far a
> discipline has been carried in work that is published and inspectable. They are deliberately
> conservative. A level that cannot be defended in a technical interview, with the artifact open
> on screen, does not belong on this map.

---

## 1. Methodology

### 1.1 What was assessed

Every public repository was reviewed for file tree, source size and structure, documentation depth,
test presence, commit count and activity, and — where it mattered — the actual contents of headers,
drivers, models and board files.

### 1.2 Rules applied

| Rule | Consequence in this report |
|---|---|
| Evidence must be published and inspectable | Private repositories, unpublished local projects and employment experience are excluded |
| Forks count only if this account authored commits | 5 forks excluded — see §4.4 |
| Simulation is never reported as hardware validation | Radar, antenna and network work caps below L4 regardless of depth |
| A fabrication package is not a fabricated board | PCB design is capped at L2 until a board is built and brought up |
| A proposed architecture is not an implemented system | The radar fusion roadmap and ShiftMate-2's unflashed firmware are scored on what exists, not what is planned |
| Certifications are training, not evidence | Altium and OrCAD credentials are listed on the profile as training; they do not move a level |
| A README is not a working project | Repositories with documentation ahead of code are flagged in §5 |
| Breadth is not depth | Nine domains with L2 evidence would still be an L2 profile |

### 1.3 Maturity scale

| Level | Name | Meaning |
|---|---|---|
| **L0** | Not assessed | No sufficient evidence reviewed |
| **L1** | Fundamentals | Theoretical understanding and basic exercises |
| **L2** | Implementation | Independently implemented a working project |
| **L3** | Integration | Integrated the technology into a larger functional system |
| **L4** | Validation | Measured, tested, debugged and verified performance against requirements |
| **L5** | Advanced | Advanced technical ownership across multiple substantial, validated projects |

Each level **includes** the ones below it. The jump that is hardest — and the one this profile is
currently missing almost everywhere — is **L3 → L4**: producing numbers, from instruments or
measured runs, compared against a stated requirement.

---

## 2. Summary

| # | Domain | Level | One-line basis |
|---|---|---|---|
| 1 | Electronics & PCB Design | **L2** | Complete 4-layer fabrication package; nothing fabricated |
| 2 | Electronics Test & Validation | **L1** | Procedures and one debugged fault; no measurement data |
| 3 | Embedded Systems & Firmware | **L3** | Full ESP32 appliance plus bare-metal STM32 driver set |
| 4 | RF Engineering & Communications | **L2** | Working optical link; simulation post-processing only |
| 5 | Radar & Signal Processing | **L2** | Complete FMCW chain in simulation; fusion not implemented |
| 6 | Analog & Digital Electronics | **L2** | Protection, power and conversion designed, never measured |
| 7 | AI & Computer Vision | **L3** | CV system that ran for weeks on real cameras; no benchmark |
| 8 | Systems Integration & HW/SW Co-Design | **L3** | Firmware ↔ portal integrated over a versioned contract |
| 9 | Electrical Systems & Protection Engineering | **L1** | Tooling over switchgear documents only |
| 10 | Engineering Software & Automation | **L4** | Swept, instrumented and baseline-verified research software |

**Profile shape:** one domain at L4, three at L3, four at L2, two at L1.

**The honest reading.** The strongest published evidence is in *software that serves engineering*
and in *embedded systems integration*. The intended professional identity — electronics and
hardware — is currently the **weakest-evidenced part of the profile relative to its importance**.
That is the gap this map exists to close, and it is what §6 is organised around.

---

## 3. Domain assessments

### 3.1 Electronics & PCB Design — **L2 (Implementation)**

**Supporting repositories:** [`Void-SmartBot`](https://github.com/amnxlab/Void-SmartBot) · [`RFID-ShiftMate`](https://github.com/amnxlab/RFID-ShiftMate)

**Specific evidence**

- `Void-SmartBot` — a 130 × 133 mm, **4-layer FR4** control board for mobile robotics, designed in
  KiCad and authored on the silkscreen. The repository contains the real design output, not just
  pictures: `PCB Board.kicad_sch` (326 KB), `PCB Board.kicad_pcb` (4.1 MB), a **complete
  fabrication package** — 8 Gerber layers including both inner copper layers, 6 drill files
  covering through and layer-pair spans, a `.gbrjob` and a CSV BOM.
- Stack-up intent is deliberate and documented: internal GND reference and power planes, GND
  stitching vias called out for EMI control, a defined Arduino-Mega-compatible mechanical footprint.
- Circuit content is non-trivial: dual-battery input with automatic power MUX switchover, TVS diode
  and SMD fuse protection, integrated L298N H-bridge drive with flyback diodes, four quadrature
  encoder inputs, per-rail diagnostic LEDs (12 V / 5 V / MCU).
- `RFID-ShiftMate` — a second, simpler carrier board for the ESP32 / MFRC522 / SSD1306 / DS3231
  stack, with schematic, both copper layers and 3D views published, plus a pre-fabrication checklist
  (dimensions, orientation, return paths, DRC/ERC, output generation).

**Limitations of the evidence**

- **No board has been fabricated.** Every image in both repositories is a CAD 3D render. There are
  no photographs of a physical board, no assembly notes, no bring-up log, no rework notes.
- `RFID-ShiftMate` publishes **images only** — no schematic source, no layout source, no Gerbers,
  no BOM. It cannot be independently reviewed or manufactured from the repository.
- No published DRC report, no stack-up or impedance definition, no controlled-impedance routing,
  no thermal analysis for the L298N, no design-review record.
- No high-speed or RF layout work anywhere in the public record.

**To advance to L3 (Integration)**

Fabricate and assemble the SmartBot board (or a smaller purpose-built board), bring it up, and
publish the bring-up record: photographs, a power-on sequence, what failed, what was reworked, and
the board functioning inside the robot it was designed for.

**To advance to L4 (Validation)**

Add measured results against stated requirements — rail voltages and ripple under motor load,
current draw and fuse/TVS behaviour, thermal rise on the H-bridge at rated current, encoder signal
integrity at speed — in a short test report with instrument captures.

---

### 3.2 Electronics Test & Validation — **L1 (Fundamentals)**

**Supporting repositories:** [`RFID-ShiftMate`](https://github.com/amnxlab/RFID-ShiftMate) · [`Atlas-Drone`](https://github.com/amnxlab/Atlas-Drone) · [`RFID-ShiftMate-2`](https://github.com/amnxlab/RFID-ShiftMate-2)

**Specific evidence**

- `RFID-ShiftMate` contains the only genuine **hardware debugging finding** in the public record:
  the 220 µF bulk plus 100 nF HF decoupling on the 3V3 rail is documented as *required*, because
  without it the Wi-Fi TX burst browns out the OLED and the RFID reader. That is a measured-behaviour
  fix written down as a design rule.
- The same repository ships a **bench validation procedure** before deployment (wiring check,
  decoupling check, bench flash, AP broadcast check, scan test, RTC sync) plus an in-firmware RFID
  diagnostic endpoint (`/api/rfid/diagnose`) and a scanner test mode.
- `Atlas-Drone` is the closest thing to a measurement workflow: it ingests real thrust-stand CSV
  data, fits `T = bω²` and `Q = dω²` by least squares, reports R² and **warns when R² < 0.95**, and
  implements a bifilar-pendulum inertia measurement routine. Nine MATLAB unit tests cover the
  numerical paths.
- A troubleshooting guide with symptom → cause → action structure exists for the ShiftMate hardware.

**Limitations of the evidence**

- **No instrument data is published anywhere.** No oscilloscope captures, no logic-analyser traces,
  no multimeter or power-analyser logs, no VNA sweeps, no thermal images.
- No test plan, no requirement-to-test traceability, no pass/fail criteria, no measurement
  uncertainty, no repeatability or sample-size discussion.
- `RFID-ShiftMate-2` has `tests/hardware/`, `tests/display/`, `tests/ethernet/` and
  `tests/integration/` directories that contain **only `.gitkeep`** — the structure is there, the
  testing is not. Its README states plainly that the firmware has not been run on hardware.
- `Atlas-Drone`'s measurement work is propulsion and inertia characterisation, not electronics test.

**To advance to L2 (Implementation)**

Publish one real measurement exercise end to end: an instrument, a procedure, raw captures, and a
short write-up of what the numbers mean. A rail-noise or DAC-linearity measurement on an existing
board would do it.

**To advance to L3 (Integration)**

Make the test procedure part of a project's workflow rather than a one-off — a documented
bring-up and acceptance test that every build of a board must pass before it ships.

---

### 3.3 Embedded Systems & Firmware — **L3 (Integration)**

**Supporting repositories:** [`RFID-ShiftMate`](https://github.com/amnxlab/RFID-ShiftMate) · [`RFID-ShiftMate-2`](https://github.com/amnxlab/RFID-ShiftMate-2) · [`Embedded-Drivers`](https://github.com/amnxlab/Embedded-Drivers) · [`4-Bit-DAC-Driver`](https://github.com/amnxlab/4-Bit-DAC-Driver) · [`ArmAssemblyBasics`](https://github.com/amnxlab/ArmAssemblyBasics)

**Specific evidence**

- `RFID-ShiftMate` is a **complete, self-contained embedded appliance**: ~160 KB of ESP32 C++ across
  eleven modules (RFID, display, storage, web server, Wi-Fi manager, time manager, buttons, buzzer,
  enrolment). It demonstrates real firmware engineering judgement, not sketch-level work:
  - FreeRTOS mutex and critical-section protection of LittleFS and enrolment state shared between
    the Arduino loop and an async web server task;
  - an **atomic write pattern** (temp → promote old to backup → rename) so the filesystem survives
    power loss mid-write;
  - a custom 4 MB partition table with OTA deliberately omitted and the reason recorded;
  - a documented field-update procedure distinguishing non-destructive firmware flashes from
    destructive filesystem flashes.
- `RFID-ShiftMate-2` is a clean architectural rewrite with layered modules (`net/`, `rfid/`,
  `time/`, `ui/`), **W5500 SPI Ethernet over LWIP**, HTTPS with a pinned CA, and secrets kept out of
  version control with a build that fails loudly when they are missing. The toolchain is pinned to
  an exact `arduino-esp32` 3.x release via pioarduino, with the reasoning written down: PlatformIO's
  own platform is still on core 2.x, which has no SPI-Ethernet support, and TLS on this part only
  works over LWIP sockets rather than the W5500's own TCP stack. That is a genuine, hard-won
  platform insight.
- `Embedded-Drivers` — fifteen **bare-metal register-level STM32F4 drivers** written from the
  reference manual (GPIO, RCC, EXTI, NVIC, SysTick, USART, DAC, IR, LCD, LED matrix, shift register,
  7-segment, plus a small cooperative scheduler), consistently layered as
  `*_interface.h` / `*_config.h` / `*_private.h` / `*_program.c` (MCAL style).
- `4-Bit-DAC-Driver` applies the same MCAL pattern on a NUCLEO-F411RE.
- `ArmAssemblyBasics` — an ARMv7-M assembly course of nine modules with graded labs and three
  final projects implemented in assembly: a matrix keypad driver, a 7-segment display driver, and a
  water-sensor alarm with piezo output.

**Limitations of the evidence**

- **No automated firmware testing anywhere** — no unit tests, no host-side test harness, no CI,
  no static analysis configuration.
- **No measured firmware performance**: no task timing, no interrupt latency, no stack-usage
  figures, no flash/RAM budget, no current consumption per mode.
- `RFID-ShiftMate-2`'s firmware has never been run on hardware (stated in its own README).
- `Embedded-Drivers` has a **documentation/code mismatch**: the README documents a
  `yourlib_gpio_init()`-style API and an `include/yourlib/` layout that do not exist — the code
  exposes `GPIO_voidSetPinMode()` and a flat folder layout. Include paths inside the sources point
  at `../include/00-LIB/STD_TYPES.h` while the file actually lives at `core_lib/STD_TYPES.h`, so the
  repository as published will not build. There is no build system and no example project.
- `RFID-ShiftMate` publishes default credentials in its README (admin account and Wi-Fi password);
  for a device intended for a real lab these should be first-boot-generated, not documented values.

**To advance to L4 (Validation)**

Pick the ShiftMate firmware and measure it: scan-to-feedback latency, web-server response time
under concurrent load, behaviour across a few hundred power-cut cycles against the atomic-write
claim, current draw per mode, and worst-case stack usage — then state each against a requirement.
Fix the `Embedded-Drivers` build and add a minimal test harness while doing so.

---

### 3.4 RF Engineering & Communications — **L2 (Implementation)**

**Supporting repositories:** [`Optical-Wireless-Communication-System`](https://github.com/amnxlab/Optical-Wireless-Communication-System) · [`Antenna-Plotting-Toolkit`](https://github.com/amnxlab/Antenna-Plotting-Toolkit)

**Specific evidence**

- `Optical-Wireless-Communication-System` is a **physical-layer link implemented and working on real
  hardware** between two microcontroller nodes:
  - both **OOK and Manchester** line coding, with the self-clocking and DC-balance rationale for
    Manchester written out properly;
  - byte-oriented framing with 0xAA preamble / 0x55 postamble;
  - **CRC-8** error detection with the polynomial stated (x⁸+x²+x+1, 0x07);
  - **adaptive thresholding** against ambient light — noise-floor sampling at init, decision
    threshold computed relative to it;
  - a separate `test_lasers.ino` bring-up sketch, and a troubleshooting section that reasons
    correctly about receiver saturation, clock drift at higher rates and photodiode rise time.
- `Antenna-Plotting-Toolkit` — four command-line tools that parse **CST Studio** far-field,
  S-parameter and VSWR exports into IEEE-style publication figures, with automatic VSWR-minimum
  detection, beamwidth indicators, configurable centre frequency, sample datasets, example outputs
  and a Python test file with a runner script. It demonstrates working familiarity with EM
  simulation outputs and the metrics that matter.

**Limitations of the evidence**

- **No measured RF data of any kind.** No VNA S₁₁ or S₂₁ sweeps, no spectrum-analyser captures, no
  measured radiation patterns, no return-loss or impedance-match measurements.
- `Antenna-Plotting-Toolkit` contains **no antenna** — no CST model, no design study, no geometry,
  no parameter sweep. It post-processes simulation output; it does not produce it.
- The optical link is characterised nowhere: the default bit duration is 250 ms (4 bps), and there
  is no BER-versus-range or BER-versus-ambient-light data, no link budget, no alignment tolerance.
  Forward error correction and full duplex remain unticked on its roadmap.
- The profile lists GNU Radio, HFSS, ADS and Antenna Magus; **no repository demonstrates any of
  them**.

**To advance to L3 (Integration)**

Design an antenna of your own in CST or HFSS, publish the model and the design study, and plot it
with your own toolkit — closing the loop between design, simulation and presentation. Or integrate
the optical link into a system that does something with the data it carries.

**To advance to L4 (Validation)**

Bench-characterise something: a VNA sweep of a fabricated or commercial antenna against its
simulated S₁₁, or a measured BER curve for the optical link versus range and ambient light, with
the measurement setup documented.

---

### 3.5 Radar & Signal Processing — **L2 (Implementation)**

**Supporting repositories:** [`FMCW-Radar-MATLAB-Pipeline`](https://github.com/amnxlab/FMCW-Radar-MATLAB-Pipeline) · [`Radar-Fusion-Research`](https://github.com/amnxlab/Radar-Fusion-Research)

**Specific evidence**

- `FMCW-Radar-MATLAB-Pipeline` implements the **complete FMCW chain** as seven modular scripts —
  the most iterated repository in the account at 67 commits:
  - centralised parameterisation with derived chirp slope and expected beat frequency, so the
    parameter set is physically self-consistent;
  - chirp-train generation via `phased.FMCWWaveform`;
  - free-space two-way propagation with RCS, receive-chain gain and controlled AWGN;
  - dechirp mixing against the conjugate transmit signal, reshaped into fast-time × slow-time, with
    up-chirps identified by **instantaneous phase slope**;
  - Hann-windowed range FFT with peak-picking and conversion to range via R ≈ c·f_b / (2µ);
  - 2D FFT range–Doppler map with physical axes;
  - an explicit scoping statement that the repository is simulation-driven and contains no
    proprietary hardware data or system-specific calibration.
- `Radar-Fusion-Research` holds two FMCW models (5.8 GHz and 24 GHz, ~16.5 KB each) for multi-band
  UAV detection, and documents **two real modelling corrections**: removing a redundant Jacobsen FFT
  interpolator, and moving AWGN injection ahead of the LNA gain so thermal noise is amplified
  correctly. The second is a genuine RF-chain insight, not a code tidy-up.
- Its roadmap is unusually literate — ICZT in place of the range FFT, a shared delay-axis grid,
  harmonic phase alignment across the 18.2 GHz spectral gap, Swerling II fluctuating RCS,
  CFAR-based adaptive fusion selection, fuzzy weighting, a sequential Kalman tracker, and CBD/IoU
  continuity metrics — each with references, dependencies and effort estimates.

**Limitations of the evidence**

- **All of it is simulation.** No IQ captures from a real radar, no hardware, no field data.
- `Radar-Fusion-Research` is **Phase 0 of 6**. The `fusion/`, `calibration/` and `evaluation/`
  directories contain README stubs describing files that do not exist. The fusion system is
  designed, not implemented — it must not be presented as a working multi-band radar.
- No detection performance anywhere: no Pd/Pfa, no ROC curves, no CFAR implementation, no
  range-resolution verification against the theoretical c/2B, no Monte Carlo runs.
- `FMCW-Radar-MATLAB-Pipeline`'s README references a `figures/` directory and
  `docs/signal_chain_explained.md`; **neither exists in the repository**, so the plots it promises
  to a reader who will not run MATLAB are missing.

**To advance to L3 (Integration)**

Finish enough of the fusion chain that two bands produce one range estimate end to end — the shared
grid, phase alignment and a fused estimator — or drive the FMCW pipeline from captured data off a
low-cost radar module.

**To advance to L4 (Validation)**

Verify measured range resolution against c/2B, produce Pd/Pfa curves over Monte Carlo runs with
fluctuating RCS, and state the result against the stated requirement (the roadmap already defines
CBD > 95 %, IoU > 0.90 — meet them and report them).

---

### 3.6 Analog & Digital Electronics — **L2 (Implementation)**

**Supporting repositories:** [`Void-SmartBot`](https://github.com/amnxlab/Void-SmartBot) · [`4-Bit-DAC-Driver`](https://github.com/amnxlab/4-Bit-DAC-Driver) · [`RFID-ShiftMate`](https://github.com/amnxlab/RFID-ShiftMate) · [`ArmAssemblyBasics`](https://github.com/amnxlab/ArmAssemblyBasics)

**Specific evidence**

- **Power and protection design** (`Void-SmartBot`): dual-source input with automatic power MUX
  switchover, TVS diode for over-voltage and SMD fuse for over-current, H-bridge motor drive with
  flyback diodes, separate 12 V / 5 V / 3V3 rails each with a diagnostic indicator, and a 4-layer
  stack-up with dedicated ground and power planes plus stitching vias for EMI control.
- **Data conversion** (`4-Bit-DAC-Driver`): a GPIO-driven 4-bit resistor-ladder DAC on PB12–PB15
  with a configurable VREF, step-to-binary clamping, and a documented verification approach
  (oscilloscope on the output, `GPIOB->ODR` inspection).
- **Power integrity** (`RFID-ShiftMate`): bulk and high-frequency decoupling specified with a
  justification derived from observed brownout behaviour; LED current limiting sized explicitly.
- **Digital interfacing** (`ArmAssemblyBasics` final projects): 7-segment multiplexing, matrix
  keypad scanning, sensor-to-piezo alarm logic, all at register level.

**Limitations of the evidence**

- **Nothing has been measured.** No DAC transfer curve, no INL/DNL, no settling time, no rail ripple
  or transient response, no thermal data, no efficiency figures.
- **No circuit simulation is published** — no SPICE, no mixed-signal simulation, no operating-point
  or transient analysis, despite the Altium Mixed-Signal Simulation accreditation on the profile.
- No signal-integrity work: no termination analysis, no crosstalk or return-path study.
- No discrete analog design of its own — no amplifier, filter, reference or sensor front-end
  designed from requirements.

**To advance to L3 (Integration)**

Design an analog front end to a requirement — a photodiode transimpedance amplifier for the optical
link, or a motor-current sense chain for the SmartBot — simulate it, and integrate it into a board.

**To advance to L4 (Validation)**

Measure the 4-bit DAC's actual transfer curve, extract INL/DNL and settling time, compare against
the ideal, and publish the captures alongside the driver.

---

### 3.7 AI & Computer Vision — **L3 (Integration)**

**Supporting repositories:** [`Employee-Monitoring-System`](https://github.com/amnxlab/Employee-Monitoring-System) · [`OBSBOT-Tiny2-Intelligent-Security-Monitor`](https://github.com/amnxlab/OBSBOT-Tiny2-Intelligent-Security-Monitor)

**Specific evidence**

- `Employee-Monitoring-System` is a **complete vision system that actually ran**, not a demo:
  - InsightFace/DeepFace face embeddings with a registration workflow;
  - ByteTrack multi-object tracking with ID persistence;
  - a 22.5 KB **global ID binder** reconciling transient track IDs with known identities across
    re-entries — the hard part of this problem, and it is solved explicitly;
  - an attendance state machine with grace periods, an event logger and a timer module;
  - OBSBOT PTZ camera control, shift-schedule reading, Discord webhook reporting, a watchdog
    process, and a log-migration script;
  - **~150 KB of real operational logs** spanning six employee IDs across ISO weeks W09–W13 of 2026.
    This is sustained real-world operation against live camera hardware, which is what separates L3
    from L2 here;
  - versioned documentation including architecture, data flow, module reference and a
    **known-issues** document.
- `OBSBOT-Tiny2-Intelligent-Security-Monitor` — YOLOv8 human detection driving event-based
  recording, with a cooldown buffer to avoid fragmented clips and periodic timestamped snapshots
  explicitly designed as evidence survival if the camera link drops mid-recording. Packaged into a
  distributable build.

**Limitations of the evidence**

- **No quantified performance.** No precision/recall, no false-accept or false-reject rates for the
  face recognition, no detection accuracy, no benchmark dataset, no confusion matrix — despite
  months of logged operation that could supply ground truth.
- No latency or throughput measurement (frames per second, end-to-end delay, GPU utilisation).
- No model training or fine-tuning: stock YOLOv8n weights and off-the-shelf embedding models.
- No evaluation harness or regression set, so a model or threshold change cannot be assessed.
- No edge deployment — everything targets a desktop with a discrete GPU rather than embedded
  hardware, which is where this capability would reinforce the electronics identity.

**To advance to L4 (Validation)**

Label a held-out slice of the existing logs and report precision, recall and FRR/FAR against a
stated requirement, with end-to-end latency measured. The data already exists.

---

### 3.8 Systems Integration & Hardware-Software Co-Design — **L3 (Integration)**

**Supporting repositories:** [`RFID-ShiftMate`](https://github.com/amnxlab/RFID-ShiftMate) · [`RFID-ShiftMate-2`](https://github.com/amnxlab/RFID-ShiftMate-2) + [`AI-Portal`](https://github.com/amnxlab/AI-Portal) · [`Employee-Monitoring-System`](https://github.com/amnxlab/Employee-Monitoring-System) · [`Atlas-Drone`](https://github.com/amnxlab/Atlas-Drone)

**Specific evidence**

- `RFID-ShiftMate` integrates sensing (MFRC522 over SPI), display (SSD1306 over I²C), timekeeping
  (DS3231), local persistence (LittleFS), a browser admin application served by the device itself,
  and a REST API — with an **explicitly documented concurrency contract** between the Arduino loop
  and the async web-server task.
- `RFID-ShiftMate-2` + `AI-Portal` is the clearest systems-engineering artifact in the account: a
  deliberate **two-repository split joined by a versioned HTTP contract**
  (`api-specification.md` v2.0), with the architectural reasoning written out — the terminal is
  deliberately stateless and the portal is the single authoritative record, so a tap is never shown
  as recorded until the portal has committed it. Per-device API keys are issued once and stored
  hashed; the CA is pinned on the device. The feasibility assessment, project plan, network/DNS
  design and a phase-by-phase status table are all published, including the honest entries
  *"firmware done, builds clean; not yet run on hardware"* and *"PCB design: not started"*.
- `Employee-Monitoring-System` spans camera hardware and vendor SDK, GPU inference, persistence and
  external notification.
- `Atlas-Drone` closes a hardware-to-model loop: physical measurements (thrust stand, bifilar
  pendulum, geometry) become a validated parameter set exported straight into Simulink.

**Limitations of the evidence**

- **No end-to-end integration testing.** ShiftMate-2's `tests/integration/` is empty; there is no
  hardware-in-the-loop setup, no interface conformance test, no contract test against the portal API.
- No failure-mode analysis: what the terminal does during portal outage is designed, but not
  exercised or measured.
- No timing budget across the interface (tap → portal round trip → displayed result).
- The most complete integration (`RFID-ShiftMate`) targets a module-level breadboard/carrier design
  rather than custom hardware of its own.

**To advance to L4 (Validation)**

Run the ShiftMate-2 terminal against the live portal, measure the tap-to-response time, deliberately
fail the network and the portal and record the observed behaviour against the specified behaviour,
and publish that as an integration test report.

---

### 3.9 Electrical Systems & Protection Engineering — **L1 (Fundamentals)**

**Supporting repositories:** [`SwitchScope`](https://github.com/amnxlab/SwitchScope) · [`Block-Search-AutoCAD-Library`](https://github.com/amnxlab/Block-Search-AutoCAD-Library) · [`Void-SmartBot`](https://github.com/amnxlab/Void-SmartBot)

**Specific evidence**

- `SwitchScope` is a retrieval assistant over **medium-voltage switchgear** project material —
  specifications, BOMs, drawings, quotes and notes — with document extractors for PDF, DOCX, Excel
  and drawings, hybrid BM25 + vector retrieval with reranking, and **citation verification** so
  answers are traceable to source documents. It shows fluent working knowledge of what switchgear
  project documentation contains and how engineers need to query it.
- `Block-Search-AutoCAD-Library` indexes DWG/DXF block libraries for reuse in electrical drawing
  work.
- `Void-SmartBot` contributes **board-level** protection practice (fuse, TVS, flyback, rail
  indication) — not system-level protection engineering.

**Limitations of the evidence**

This is the thinnest domain in the profile, and the gap is specific: **the published evidence is
software about the domain, not engineering within it.** There are no single-line diagrams, no
short-circuit or fault-level calculations, no protection coordination or relay settings, no
arc-flash study, no cable sizing or voltage-drop calculations, no earthing design, and no
standards-referenced design notes (IEC 61439, IEC 60909, IEC 60255 or equivalent).

> **Deliberate exclusion.** Professional employment in this field is not assessed here. This map
> scores published, inspectable artifacts only, and treating a job title as evidence of mastery is
> exactly the inflation this framework exists to prevent. The level reflects the public record, not
> the career.

**To advance to L2 (Implementation)**

Publish one worked, self-contained engineering study using non-confidential or synthetic data: a
single-line diagram with a fault-level calculation and a protection coordination curve for a small
distribution system, with the standard and assumptions stated.

**To advance to L3 (Integration)**

Extend that study into a complete small system design — switchgear specification, protection
settings, cable schedule and earthing — reviewed as one coherent package.

---

### 3.10 Engineering Software & Automation — **L4 (Validation)**

**Supporting repositories:** [`NS3-Research`](https://github.com/amnxlab/NS3-Research) · [`AODV-FreeSpace-Research`](https://github.com/amnxlab/AODV-FreeSpace-Research) · [`Block-Search-AutoCAD-Library`](https://github.com/amnxlab/Block-Search-AutoCAD-Library) · [`Atlas-Drone`](https://github.com/amnxlab/Atlas-Drone) · [`Antenna-Plotting-Toolkit`](https://github.com/amnxlab/Antenna-Plotting-Toolkit)

**Specific evidence**

- `NS3-Research` (84 commits) — **eleven routing protocols** implemented or extended in AquaSim-NG
  C++ (~300 KB of model code: VBF, DBR, Flooding, plus energy-aware EDBR/EVBF families and
  SNR+energy-aware v3/v4 variants), each with its forwarding-threshold formula stated explicitly.
  Around it: automated parameter sweeping (`run_all.py`, 23 KB), an installation script that patches
  the protocols into AquaSim, a real-time dashboard, and a documented **PDR calculation
  methodology**.
- `AODV-FreeSpace-Research` (57 commits) — a G-AODV variant implemented and compared against AODV,
  DSDV and DSR baselines, with the regression test suite retained, **eight validation shell
  scripts** (energy-model connection, G-AODV routing logic, RREQ-EF logic, max-range, dashboard),
  a 21.9 KB energy-model investigation document, a TX-power verification write-up, and comparative
  results CSVs from dated sweep sessions.
- This is the one domain that genuinely reaches **L4**: the work is swept, instrumented, compared
  against baselines, and the models are corrected when verification shows they are wrong. The
  energy-model investigation and TX-power verification documents are validation artifacts in the
  proper sense.
- `Block-Search-AutoCAD-Library` — a production-shaped desktop tool: SQLite FTS5 full-text indexing
  with RapidFuzz fuzzy matching over DWG/DXF block libraries, ODA File Converter integration,
  preview rendering, an alias dictionary, and a packaged PyInstaller build.
- `Atlas-Drone` — nine unit tests, least-squares fitting with R² gating, report generation and
  reusable profiles.

**Limitations of the evidence**

- **Validation here is of simulations, not of hardware.** Protocol performance is verified against
  models, never against a deployed network.
- No continuous integration anywhere in the account, no measured test coverage, no release tagging,
  no packaging to an index (PyPI), no external users or contributors.
- `aminx-vldr` is MIT-licensed and cleanly scoped but tiny (20 KB), so it does not yet demonstrate
  maintained library ownership.
- Results are published as CSVs and a dashboard rather than a reproducible analysis with stated
  confidence intervals or seed control.

**To advance to L5 (Advanced)**

Take one tool — `Block-Search` is the strongest candidate, since it solves a real daily engineering
problem — and carry it to maintained-product standard: CI, tests with measured coverage, tagged
releases, installable packaging, and documented adoption beyond its author. A second validated,
substantial project at the same standard would complete the case.

---

## 4. Repository inventory and status

### 4.1 Active (pushed within six months)

| Repository | Status | Relevance |
|---|---|---|
| `RFID-ShiftMate-2` | Active — firmware complete, hardware assembly pending | Embedded, Integration |
| `AI-Portal` | Active — portal side of the attendance system | Integration (software) |
| `RFID-ShiftMate` | Active — v1 terminal, maintained | Embedded, PCB, Integration |
| `Atlas-Drone` | Active — v1.0 tool released | Engineering software, UAV |
| `SwitchScope` | Active — early (2 commits) | Electrical (adjacent) |
| `Block-Search-AutoCAD-Library` | Active — packaged and usable | Engineering software |

### 4.2 Paused but substantive

`NS3-Research`, `AODV-FreeSpace-Research`, `FMCW-Radar-MATLAB-Pipeline`, `Employee-Monitoring-System`,
`Antenna-Plotting-Toolkit`, `Void-SmartBot`, `Embedded-Drivers`, `Optical-Wireless-Communication-System`,
`ArmAssemblyBasics`, `OBSBOT-Tiny2-Intelligent-Security-Monitor`, `4-Bit-DAC-Driver`, `aminx-vldr`.

### 4.3 Explicitly incomplete — must not be presented as finished

| Repository | Stated state |
|---|---|
| `Radar-Fusion-Research` | Phase 0 of 6. Fusion, calibration and evaluation directories are README stubs |
| `RFID-ShiftMate-2` | Phase 4 of 6. Firmware builds clean but has never run on hardware; PCB not started |
| `Optical-Wireless-Communication-System` | FEC and full duplex unimplemented; link never characterised |

### 4.4 Forks — **excluded from assessment**

| Fork | Upstream | Commits by this account |
|---|---|---|
| `sentinel-uhf-radar` | `ajisrawi/sentinel-uhf-radar` | **0** |
| `VENDETTAFC` | `Caped-Crussader/VENDETTAFC` | **0** |
| `Pi.MX8`, `easyeda2kicad.py`, `pyaedt-toolkits-antenna` | upstream projects | **0** |

These contribute no evidence. `sentinel-uhf-radar` (a UHF phased-array radar reference design with
seven KiCad projects) and `VENDETTAFC` (a 4-in-1 ESC / F7 flight controller stack) are the two most
hardware-impressive repositories in the account and **neither is this account's work**. On a profile
page they are easy to mistake for original work; §5 recommends making that unmistakable.

### 4.5 Legacy — not representative of current capability

`VoidNetScan`, `VoidCrusader`, `VoidCryptoServer`, `VoidPortScan`, `VoidKeylogger` (2023–2024),
`Breadth-First-Search-Algorithm`, `Hospital-Database`, `University-Database`, `ClearRAM-Script-Linux`
(2020–2022).

---

## 5. Repositories that need better documentation

Ordered by how much the gap costs when someone technical opens the repository.

| # | Repository | Problem | Fix |
|---|---|---|---|
| 1 | `Embedded-Drivers` | README documents an API (`yourlib_gpio_init`) and a layout (`include/yourlib/`) that do not exist; source include paths point at `../include/00-LIB/` while files live in `core_lib/`. **Will not build as published.** | Rewrite the README against the real API, fix include paths, add one buildable example and a Makefile/CMake |
| 2 | `RFID-ShiftMate` | PCB published as **images only** — no schematic source, layout source, Gerbers or BOM. Default admin and Wi-Fi credentials printed in the README | Publish the CAD source and fabrication outputs; replace fixed defaults with first-boot-generated credentials |
| 3 | `FMCW-Radar-MATLAB-Pipeline` | README references `figures/` and `docs/signal_chain_explained.md`; **neither exists**, so a reader without MATLAB sees nothing | Commit the generated figures and write the missing explainer — it is the strongest DSP repository and currently shows least |
| 4 | `Radar-Fusion-Research` | Directory READMEs describe `calibration_procedure.m`, `fusion_alignment.m` and others that do not exist. Reads as a fusion system until the tree is inspected | Add a prominent status banner to the top-level README and mark stub directories as planned |
| 5 | `Void-SmartBot` | No README statement that the board is **unfabricated**; all images are renders and can be mistaken for photographs | One line: "designed and fabrication-ready; not yet manufactured". Add the design rationale (power MUX logic, protection sizing, stack-up) |
| 6 | `Radar-Fusion-Research`, `Antenna-Plotting-Toolkit`, `Optical-Wireless-Communication-System` | No licence file in some, no results in others | Add licences; add the measured or simulated results that justify the claims |
| 7 | Forks (`sentinel-uhf-radar`, `VENDETTAFC`, `Pi.MX8`, `easyeda2kicad.py`, `pyaedt-toolkits-antenna`) | Indistinguishable from own work at a glance on the profile page | Add a one-line "fork — upstream by *X*, studied for reference" note at the top of each, or unpin/archive |
| 8 | `AI-Portal`, `HexGuard`, `VoidPWN` | Security and portal tooling framed in "tactical / field operations" language that sits oddly next to an electronics-engineering profile | Reframe descriptions in engineering terms, or archive the ones no longer representative |
| 9 | `ArmAssemblyBasics` | Strong teaching material with no landing summary of what the final projects demonstrate | Add short demo notes, wiring diagrams and output photos for the three final projects |

---

## 6. Next development milestones

Priority is given to milestones that strengthen **Electronics & Hardware Engineering**, because that
is the intended professional identity and currently the weakest-evidenced part of the profile
relative to its importance. Secondary interests stay visible but do not lead.

### Tier 1 — hardware evidence (next 6 months)

| # | Milestone | Closes | Moves |
|---|---|---|---|
| 1 | **Fabricate and bring up one board.** `Void-SmartBot` or the `RFID-ShiftMate-2` carrier. Publish photographs, a power-on sequence, every fault found and every rework done | The single largest gap: no fabricated hardware exists in the public record | PCB Design L2 → **L3** |
| 2 | **Write and execute a board bring-up and acceptance test.** Rail voltages and ripple under load, current draw, thermal rise, continuity and DRC sign-off, pass/fail per line, with instrument captures | No measurement data exists anywhere in the account | Test & Validation L1 → **L2/L3** |
| 3 | **Measure the 4-bit DAC.** Transfer curve, INL/DNL, settling time, compared against ideal; captures published beside the driver | Converts an existing, finished project into validated evidence for very little work | Analog & Digital L2 → **L3/L4** |
| 4 | **Instrument the ShiftMate firmware.** Scan-to-feedback latency, web response under load, power-cut cycling against the atomic-write claim, current per mode, stack headroom — each against a requirement | The firmware is strong; nothing about it is measured | Embedded L3 → **L4** |

### Tier 2 — RF and signals (6–12 months)

| # | Milestone | Closes | Moves |
|---|---|---|---|
| 5 | **Design an antenna, simulate it, build it, measure it.** CST/HFSS model → fabricated board → VNA S₁₁ measured against simulated, plotted with the existing toolkit | The antenna toolkit has no antenna; no measured RF data exists | RF L2 → **L3/L4** |
| 6 | **Characterise the optical link.** BER versus range and ambient light, link budget, alignment tolerance; implement the Hamming (7,4) FEC already on its roadmap | A working link with no performance data | RF L2 → **L3** |
| 7 | **Complete one fusion path in `Radar-Fusion-Research`.** Shared delay grid + harmonic phase alignment + fused estimator, verified against c/2B, with Pd/Pfa over Monte Carlo runs | Phase 0 of 6; the design is strong and unimplemented | Radar L2 → **L3** |

### Tier 3 — consolidation (12–18 months)

| # | Milestone | Closes | Moves |
|---|---|---|---|
| 8 | **Publish one electrical engineering study.** Single-line diagram, fault-level calculation, protection coordination curves, standards and assumptions stated, synthetic or non-confidential data | The only domain with no engineering artifact of its own | Electrical L1 → **L2** |
| 9 | **Quantify the vision system.** Label a held-out slice of the existing W09–W13 logs; report precision, recall, FAR/FRR and end-to-end latency against a requirement | Months of ground truth already collected and unused | AI & CV L3 → **L4** |
| 10 | **Carry `Block-Search` to product standard.** CI, tests with measured coverage, tagged releases, installable packaging, documented adoption | The clearest route from L4 to L5 in the strongest domain | Eng. Software L4 → **L5** |
| 11 | **Fix the documentation debt in §5**, starting with `Embedded-Drivers` (items 1–3) | Repositories that currently undersell or misrepresent real work | Credibility across all domains |

### Explicitly not a priority

Starting new projects in new domains. The profile already has forty-one repositories and breadth is
not the constraint — **measured evidence in the core discipline is**. Items 1–4 use hardware and
code that already exist.

---

## 7. Keeping this map honest over time

### Review cadence

Every six months: **June 2027**, December 2027, and so on.

### Review procedure

1. Re-audit every public repository — tree, commits, documentation, tests, published results.
2. For each domain ask one question: **what artifact appeared since the last review, and does it
   satisfy the advancement criterion written in §3?** If the answer is no, the level does not move.
3. A level may go **down** if a repository is archived, deleted or found to overstate its contents.
4. Update `scripts/build_capability_map.py` (levels, evidence lines, dates) and re-run it:
   `python scripts/build_capability_map.py`
5. Update this document to match, and append a row to §7.3.
6. Update the development priorities in the profile README.

### Rules that must not be relaxed

- A new interest is not a new level. Levels move on artifacts, not on enthusiasm.
- Simulation never becomes hardware validation by being thorough.
- A certification or a course never moves a level; it is listed as training.
- A level with no written-down evidence in §3 does not exist.
- If a domain stalls for two review cycles, say so rather than quietly restating the level —
  honesty about a plateau is more credible than a map where everything always rises.

### 7.3 Revision history

| Date | Change |
|---|---|
| 1 Dec 2026 | Initial assessment. 41 repositories audited, 5 forks excluded. L4 ×1, L3 ×3, L2 ×4, L1 ×2 |

---

*Levels describe the maturity of published evidence, not certified skill.
Simulation is not reported as hardware validation. A proposed architecture is not reported as an
implemented system. Professional employment is not assessed here — only what is published and
inspectable.*
