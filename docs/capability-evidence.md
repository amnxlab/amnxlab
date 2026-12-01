# Engineering Capability Evidence

**Assessed:** 1 December 2026 | **Next review:** June 2027
**Scope:** 41 public repositories under [github.com/amnxlab](https://github.com/amnxlab)

Levels describe the maturity of published evidence, not skill ratings.

---

## Scale

| Level | Meaning |
|---|---|
| L0 | Not assessed. No public artifact to review |
| L1 | Fundamentals. Theory and basic exercises |
| L2 | Built and working. Independently implemented |
| L3 | Works inside a system. Integrated with other subsystems |
| L4 | Measured and verified against a stated requirement |
| L5 | L4 repeated across several substantial projects |

## Rules used

1. A level moves on a published artifact, not on a course, a job title, or an interest.
2. Code volume is not a level. L4 needs measurement against a stated requirement.
3. Simulation is not hardware validation.
4. A planned architecture is not an implemented system.
5. Forks with no commits from this account are not evidence.
6. Professional experience with no public artifact is marked L0, not a low level.

---

## Summary

| Domain | Level | What the evidence shows | What is missing |
|---|---|---|---|
| Embedded Systems & Firmware | **L3** | Complete ESP32 appliance, 15 bare-metal STM32 drivers | Timing, current and stack measurements |
| Systems Integration & HW/SW | **L3** | Firmware and portal joined by a versioned API contract | End to end integration testing |
| AI & Computer Vision | **L3** | Detection and tracking running for weeks on real cameras | Accuracy and latency figures |
| Engineering Software & Automation | **L3** | Research frameworks and desktop tools in working use | Acceptance criteria, CI, reproducible results |
| Electronics & PCB Design | **L2** | 4-layer board with full fabrication package | Fabrication and bring-up |
| Analog & Digital Electronics | **L2** | Power MUX, protection, H-bridge, R-2R DAC in real designs | Measured curves, ripple, thermal data |
| Electronics Test & Validation | **L2** | Bench procedure, in-firmware diagnostics, measured drone data | Instrument captures and a test report |
| Radar & Signal Processing | **L2** | Full FMCW chain, chirp to range-Doppler | Real data, detection metrics, fusion build |
| RF Engineering & Communications | **L2** | Working optical link, CST post-processing toolkit | Own antenna design, VNA measurements |
| Electrical Systems & Protection | **L0** | Not assessed from repositories. See note in §10 | Published engineering study |

Four domains at L3, five at L2, one not assessed.

**Nothing reaches L4 yet.** The work builds complete, integrated systems. What is not published anywhere is measurement: no oscilloscope, VNA, power analyser or thermal data in any repository. That single gap is what the milestones in §12 target.

---

## 1. Embedded Systems & Firmware (L3)

**Repos:** RFID-ShiftMate, RFID-ShiftMate-2, Embedded-Drivers, 4-Bit-DAC-Driver, ArmAssemblyBasics

**Shows**
- Complete ESP32 appliance, about 160 KB of C++ across 11 modules, running as a real device.
- FreeRTOS mutex and critical-section protection of LittleFS and enrolment state shared between the main loop and an async web server.
- Atomic write pattern (temp, promote to backup, rename) so the filesystem survives power loss mid-write.
- Custom 4 MB partition table, OTA deliberately omitted with the reason recorded.
- ShiftMate-2: layered rewrite with W5500 SPI Ethernet over LWIP, HTTPS with a pinned CA, toolchain pinned to an exact arduino-esp32 3.x release because core 2.x has no SPI-Ethernet support and TLS on this part only works over LWIP sockets.
- 15 bare-metal STM32F4 drivers written from the reference manual, consistent MCAL layering.
- ARMv7-M assembly: keypad driver, 7-segment driver, water sensor with piezo.

**Not shown**
- No firmware tests, no CI, no static analysis.
- No timing, interrupt latency, stack usage, or current per mode.
- ShiftMate-2 firmware has not been run on hardware yet (stated in its own README).
- Embedded-Drivers does not build as published (see §11).

**To reach L4:** measure the ShiftMate firmware. Scan to feedback latency, web response under load, power-cut cycling against the atomic-write claim, current per mode, worst-case stack. State each against a requirement.

---

## 2. Systems Integration & HW/SW Co-Design (L3)

**Repos:** RFID-ShiftMate-2 + AI-Portal, RFID-ShiftMate, Employee-Monitoring-System, Atlas-Drone

**Shows**
- Two-repository split joined by a versioned HTTP contract (api-specification.md v2.0), with the reasoning written down: the terminal is deliberately stateless, the portal is the single authoritative record, a tap is never shown as recorded until the portal commits it.
- Per-device API keys issued once and stored hashed. CA pinned on the device.
- Feasibility assessment, project plan, network and DNS design, and an honest phase status table.
- ShiftMate v1 integrates SPI RFID, I2C display, RTC, local storage, a self-hosted browser admin app and a REST API, with the concurrency contract documented.
- Atlas-Drone closes a hardware to model loop: thrust stand, bifilar pendulum and geometry measurements become a Simulink parameter set.

**Not shown**
- tests/integration is empty. No hardware-in-the-loop, no contract test against the portal API.
- Portal outage behaviour is designed but never exercised.
- No timing budget across the interface.

**To reach L4:** run the terminal against the live portal, measure tap to response time, deliberately fail the network and the portal, and record observed against specified behaviour.

---

## 3. AI & Computer Vision (L3)

**Repos:** Employee-Monitoring-System, OBSBOT-Tiny2-Intelligent-Security-Monitor

**Shows**
- Face embeddings, ByteTrack multi-object tracking, and a 22.5 KB global ID binder that reconciles transient track IDs with known identities across re-entries. That is the hard part of the problem and it is solved explicitly.
- Attendance state machine with grace periods, event logger, PTZ camera control, shift schedule reader, Discord reporting, watchdog process.
- About 150 KB of real operating logs across six IDs, ISO weeks W09 to W13 of 2026. Sustained operation on live camera hardware, not a demo.
- Versioned docs including architecture, data flow, module reference and known issues.
- YOLOv8 event-driven recorder with cooldown logic and periodic snapshots as camera-dropout insurance.

**Not shown**
- No precision, recall, FAR or FRR. No benchmark set, no confusion matrix.
- No FPS, latency or GPU utilisation figures.
- Stock weights, no training or fine-tuning.
- Desktop GPU only, no embedded deployment.

**To reach L4:** label a held-out slice of the existing logs and report precision, recall, FAR/FRR and end-to-end latency against a requirement. The data already exists.

---

## 4. Engineering Software & Automation (L3)

**Repos:** NS3-Research, AODV-FreeSpace-Research, Block-Search-AutoCAD-Library, Atlas-Drone, Antenna-Plotting-Toolkit

**Shows**
- 11 routing protocols implemented or extended in AquaSim-NG C++, each with its forwarding threshold formula stated, plus automated parameter sweeping and a results dashboard.
- G-AODV variant compared against AODV, DSDV and DSR baselines, with 8 validation scripts, an energy-model investigation and a TX-power verification write-up.
- Block-Search: SQLite FTS5 indexing with fuzzy matching over DWG/DXF libraries, ODA converter integration, preview rendering, packaged build. Solves a real daily engineering problem.
- Atlas-Drone: 9 unit tests, least-squares fits with R² gating, report generation.

**Not shown**
- Verification is against models and baselines, never against a stated requirement or acceptance criterion. That is the reason this stays at L3 and not L4.
- No CI, no measured coverage, no tagged releases, no packaging to an index.
- Results published as CSVs and a dashboard, no seed control or confidence intervals.

**To reach L4:** state acceptance criteria for one framework and verify against them, with reproducible runs.

---

## 5. Electronics & PCB Design (L2)

**Repos:** Void-SmartBot, RFID-ShiftMate

**Shows**
- Void-SmartBot: 130 x 133 mm **4-layer** control board designed in KiCad, with the real design output in the repo, not just images. Schematic (326 KB), layout (4.1 MB), 8 Gerber layers including both inner coppers, 6 drill files covering through and layer-pair spans, job file and CSV BOM. A complete, manufacturable package.
- Deliberate stack-up: internal ground reference and power planes, stitching vias called out for EMI, defined mechanical footprint.
- Non-trivial circuit content: dual-battery input with automatic power MUX switchover, TVS and SMD fuse protection, L298N H-bridge drive with flyback diodes, 4 quadrature encoder inputs, per-rail diagnostic LEDs.
- RFID-ShiftMate: second carrier board for the ESP32, MFRC522, SSD1306 and DS3231 stack, with a pre-fabrication checklist.

**Not shown**
- No board has been fabricated. Every image is a CAD render, not a photograph.
- RFID-ShiftMate publishes images only. No schematic source, layout source, Gerbers or BOM.
- No DRC report, stack-up or impedance definition, thermal analysis, or design review record.
- No high-speed or RF layout.

**To reach L3:** fabricate and assemble one board, bring it up, and publish the record: photographs, power-on sequence, what failed, what was reworked.

**To reach L4:** add measured results against requirements. Rail voltage and ripple under motor load, current draw, fuse and TVS behaviour, thermal rise on the H-bridge at rated current.

---

## 6. Analog & Digital Electronics (L2)

**Repos:** Void-SmartBot, 4-Bit-DAC-Driver, RFID-ShiftMate, ArmAssemblyBasics

**Shows**
- Power and protection designed into a real board: dual-source MUX with auto switchover, TVS for over-voltage, SMD fuse for over-current, H-bridge with flyback diodes, three rails each with a diagnostic indicator.
- Data conversion: GPIO-driven 4-bit resistor ladder DAC on PB12 to PB15 with configurable VREF and step clamping.
- Power integrity: 220 µF bulk plus 100 nF HF decoupling specified with a justification derived from observed brownout behaviour, not copied from a reference design.
- Digital interfacing at register level: 7-segment multiplexing, matrix keypad scanning, sensor to piezo alarm logic.

**Not shown**
- Nothing measured. No DAC transfer curve, INL/DNL, settling time, rail ripple, transient response or thermal data.
- No SPICE or mixed-signal simulation published.
- No signal integrity work.
- No discrete analog block designed from requirements (amplifier, filter, reference, sensor front end).

**To reach L3:** design an analog front end to a requirement, for example a transimpedance amplifier for the optical link or current sense for the SmartBot, simulate it, and put it on a board.

**To reach L4:** measure the 4-bit DAC. Transfer curve, INL/DNL, settling time against ideal, captures published beside the driver.

---

## 7. Electronics Test & Validation (L2)

**Repos:** RFID-ShiftMate, Atlas-Drone

**Shows**
- Test instrumentation built into a product: an RFID diagnostic endpoint and a scanner test mode shipped in the firmware and exposed in the admin UI.
- A bench validation procedure run before deployment: wiring check, decoupling check, bench flash, AP broadcast check, scan test, RTC sync.
- A real debugging result written up as a design rule: Wi-Fi TX bursts browning out the OLED and RFID reader, fixed with specified bulk and HF decoupling.
- Troubleshooting guide structured as symptom, cause, action.
- Atlas-Drone processes real measured data: thrust-stand CSV ingestion, least-squares fit of T = bω² and Q = dω², R² reported with a warning below 0.95, bifilar pendulum inertia measurement, 9 unit tests.

**Not shown**
- No instrument data published anywhere in 41 repositories. No scope captures, logic analyser traces, power analyser logs, VNA sweeps or thermal images.
- No test plan, no requirement to test traceability, no pass/fail criteria, no measurement uncertainty.
- ShiftMate-2 test directories exist but contain only .gitkeep.
- Atlas-Drone's measurement work is propulsion and inertia, not electronics.

**To reach L3:** make a bring-up and acceptance test part of a project's workflow, with every board build required to pass it.

**To reach L4:** publish one measurement exercise end to end: instrument, procedure, raw captures, pass/fail against stated limits.

---

## 8. Radar & Signal Processing (L2)

**Repos:** FMCW-Radar-MATLAB-Pipeline, Radar-Fusion-Research

**Shows**
- Complete FMCW chain in 7 modular scripts, the most iterated repository in the account at 67 commits.
- Centralised parameters with derived chirp slope and expected beat frequency, so the parameter set is physically self-consistent.
- Chirp train generation, free-space two-way propagation with RCS, receive gain and controlled AWGN.
- Dechirp mixing against the conjugate transmit, reshaped to fast-time by slow-time, up-chirps identified by instantaneous phase slope.
- Hann-windowed range FFT with peak pick and conversion via R = c·f_b / (2µ). 2D FFT range-Doppler map with physical axes.
- Explicit scoping statement that the repo is simulation-driven and holds no proprietary data.
- Radar-Fusion-Research: two FMCW models (5.8 and 24 GHz) and two real modelling corrections, including moving AWGN ahead of the LNA gain so thermal noise is amplified correctly. That is an RF chain insight, not a code tidy-up.

**Not shown**
- All simulation. No IQ captures, no hardware, no field data.
- Radar-Fusion-Research is Phase 0 of 6. The fusion, calibration and evaluation directories are README stubs. It must not be presented as a working multi-band radar.
- No Pd/Pfa, no ROC curves, no CFAR implementation, no range resolution verified against c/2B.
- The FMCW README points to a figures/ directory and a signal chain explainer that do not exist.

**To reach L3:** drive the pipeline from captured data off a low-cost radar module, or finish enough of the fusion chain that two bands produce one range estimate end to end.

**To reach L4:** verify measured range resolution against c/2B and produce Pd/Pfa curves over Monte Carlo runs with fluctuating RCS.

---

## 9. RF Engineering & Communications (L2)

**Repos:** Optical-Wireless-Communication-System, Antenna-Plotting-Toolkit

**Shows**
- A physical-layer link implemented and working on real hardware between two nodes: OOK and Manchester line coding with the self-clocking and DC-balance reasoning written out, 0xAA/0x55 framing, CRC-8 with the polynomial stated, and adaptive thresholding that samples the noise floor at init and sets the decision level relative to it.
- A separate bring-up sketch for the lasers, and troubleshooting that reasons correctly about receiver saturation, clock drift and photodiode rise time.
- Antenna-Plotting-Toolkit: four CLI tools parsing CST far-field, S-parameter and VSWR exports into IEEE-style figures, with automatic VSWR minimum detection, beamwidth indicators, sample data and tests.

**Not shown**
- No measured RF data. No VNA sweeps, no spectrum captures, no measured patterns, no match measurements.
- The antenna toolkit contains no antenna. It post-processes simulation output, it does not produce it.
- The optical link is uncharacterised: default 250 ms bit duration, no BER against range or ambient light, no link budget. FEC and full duplex are unticked on its roadmap.
- GNU Radio, HFSS, ADS and Antenna Magus appear on the profile but in no repository.

**Note on the split:** the communications side (line coding, framing, error detection, adaptive receive) is the stronger half. The RF-specific side is simulation post-processing only. The level reflects both.

**To reach L3:** design an antenna in CST or HFSS, publish the model and the design study, and plot it with your own toolkit.

**To reach L4:** measure it. VNA S11 against simulated, or a BER curve for the optical link against range and ambient light.

---

## 10. Electrical Systems & Protection Engineering (L0, not assessed)

**Repos with adjacent content:** SwitchScope, Block-Search-AutoCAD-Library

This domain is **not assessed**, because there is no public engineering artifact to assess. That is a statement about the repositories, not about the capability.

**Why it is L0 and not L1.** Professional work in power systems and medium-voltage switchgear is real experience, and it belongs on a CV and on LinkedIn where it can be described properly. This map scores published, inspectable artifacts only. Scoring that experience as "L1 fundamentals" would misrepresent it, and scoring it higher would break the rule that levels follow artifacts. L0 keeps the two separate, which is the honest option.

**What the adjacent repos do show:** SwitchScope is a retrieval assistant over MV switchgear specifications, BOMs, drawings and quotes with citation verification, which demonstrates fluent working knowledge of what that documentation contains and how engineers query it. Block-Search indexes DWG/DXF libraries for electrical drawing reuse. Both are software built for the domain, not engineering within it.

**To reach L2:** publish one self-contained study using synthetic or non-confidential data. A single-line diagram with a fault level calculation and a protection coordination curve, with the standard and assumptions stated.

---

## 11. Repository status

### Active (pushed in the last six months)

| Repo | State |
|---|---|
| RFID-ShiftMate-2 | Firmware complete, hardware assembly pending |
| AI-Portal | Portal side of the attendance system |
| RFID-ShiftMate | v1 terminal, maintained |
| Atlas-Drone | v1.0 released |
| SwitchScope | Early, 2 commits |
| Block-Search-AutoCAD-Library | Packaged and usable |

### Paused but substantive

NS3-Research, AODV-FreeSpace-Research, FMCW-Radar-MATLAB-Pipeline, Employee-Monitoring-System,
Antenna-Plotting-Toolkit, Void-SmartBot, Embedded-Drivers, Optical-Wireless-Communication-System,
ArmAssemblyBasics, OBSBOT-Tiny2-Intelligent-Security-Monitor, 4-Bit-DAC-Driver, aminx-vldr.

### Incomplete, do not present as finished

| Repo | Stated state |
|---|---|
| Radar-Fusion-Research | Phase 0 of 6. Fusion, calibration and evaluation are stubs |
| RFID-ShiftMate-2 | Phase 4 of 6. Never run on hardware, PCB not started |
| Optical-Wireless-Communication-System | FEC and full duplex unimplemented, link never characterised |

### Forks, excluded

sentinel-uhf-radar, VENDETTAFC, Pi.MX8, easyeda2kicad.py, pyaedt-toolkits-antenna.
Zero commits from this account in each, so none of them count as evidence.

### Legacy, not representative

VoidNetScan, VoidCrusader, VoidCryptoServer, VoidPortScan, VoidKeylogger (2023 to 2024),
Breadth-First-Search-Algorithm, Hospital-Database, University-Database, ClearRAM-Script-Linux (2020 to 2022).

---

## 12. Documentation to fix

| # | Repo | Problem | Fix |
|---|---|---|---|
| 1 | Embedded-Drivers | README documents an API (`yourlib_gpio_init`) and a layout (`include/yourlib/`) that do not exist. Sources include `../include/00-LIB/STD_TYPES.h` while the file is at `core_lib/STD_TYPES.h`. Will not build as published | Rewrite the README against the real API, fix include paths, add one buildable example |
| 2 | RFID-ShiftMate | PCB published as images only. Default admin and WiFi credentials printed in the README | Publish CAD source and fabrication outputs. Generate credentials on first boot |
| 3 | FMCW-Radar-MATLAB-Pipeline | README points to a figures/ directory and a signal chain explainer that do not exist | Commit the figures and write the explainer. Strongest DSP repo, currently shows least |
| 4 | Radar-Fusion-Research | Directory READMEs describe files that do not exist. Reads as a working fusion system | Status banner at the top, mark stub directories as planned |
| 5 | Void-SmartBot | No statement that the board is unfabricated. Renders can be mistaken for photographs | One line: designed and fabrication-ready, not yet manufactured. Add the design rationale |
| 6 | Antenna-Plotting-Toolkit, Optical-Wireless | Missing licences in places, no results where results are claimed | Add licences and the data behind the claims |
| 7 | All forks | Indistinguishable from own work on the profile page | One line at the top naming the upstream author, or unpin |
| 8 | ArmAssemblyBasics | Final projects have no demo notes or output | Add wiring diagrams and photos for the three projects |

---

## 13. Next milestones

Ordered to strengthen electronics and hardware first. Items 1 to 4 use hardware and code that already exist.

### Next six months

| # | Milestone | Moves |
|---|---|---|
| 1 | Fabricate, assemble and bring up the SmartBot board. Publish photographs, power-on sequence, faults found, rework done | PCB Design L2 to L3 |
| 2 | Write and run a board acceptance test. Rails and ripple under load, current draw, thermal rise, pass/fail per line, with instrument captures | Test & Validation L2 to L3 |
| 3 | Measure the 4-bit DAC. Transfer curve, INL/DNL, settling time against ideal | Analog & Digital L2 to L3 |
| 4 | Instrument the ShiftMate firmware. Latency, response under load, power-cut cycling, current per mode, stack headroom, each against a requirement | Embedded L3 to L4 |

### Six to twelve months

| # | Milestone | Moves |
|---|---|---|
| 5 | Design an antenna in CST, fabricate it, measure S11 on a VNA against simulated, plot with your own toolkit | RF L2 to L3, then L4 |
| 6 | Characterise the optical link. BER against range and ambient light, link budget, then implement the Hamming (7,4) FEC already on the roadmap | RF L2 to L3 |
| 7 | Complete one fusion path in Radar-Fusion-Research. Shared grid, phase alignment, fused estimator, verified against c/2B | Radar L2 to L3 |

### Twelve to eighteen months

| # | Milestone | Moves |
|---|---|---|
| 8 | Publish one electrical study. Single-line diagram, fault level calculation, coordination curves, standards and assumptions stated | Electrical L0 to L2 |
| 9 | Quantify the vision system from the existing W09 to W13 logs. Precision, recall, FAR/FRR, latency | AI & CV L3 to L4 |
| 10 | Fix the documentation debt in §12, starting with Embedded-Drivers | Credibility across all domains |

**Not a priority:** starting projects in new domains. There are already 41 repositories. Breadth is not the constraint, measured evidence in the core discipline is.

---

## 14. Keeping this current

Reviewed every six months: June 2027, December 2027, and on.

**Procedure**
1. Re-audit every public repository: tree, commits, docs, tests, published results.
2. For each domain, ask what artifact appeared since the last review and whether it satisfies the advancement criterion written above. If not, the level does not move.
3. A level can go down if a repo is archived, deleted, or found to overstate its contents.
4. Edit `scripts/build_capability_map.py` and run `python scripts/build_capability_map.py`.
5. Update this file and add a row to the history below.
6. Update the priorities in the profile README.

**Rules that do not get relaxed**
- A new interest is not a new level.
- Code volume is not a level.
- Simulation does not become hardware validation by being thorough.
- A certification does not move a level. It is training.
- Professional experience with no public artifact stays at L0 here and lives on the CV instead.
- If a domain stalls for two cycles, say so rather than restating the level.

### History

| Date | Change |
|---|---|
| 1 Dec 2026 | Initial assessment. 41 repos audited, 5 forks excluded. L3 x4, L2 x5, L0 x1 |
