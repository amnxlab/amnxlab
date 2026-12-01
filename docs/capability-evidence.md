# Engineering Capability Evidence

**Assessed:** 1 December 2026 | **Next review:** June 2027
**Scope:** 41 public repositories under [github.com/amnxlab](https://github.com/amnxlab)

---

## How this works

A domain sits at the highest level whose milestone is met, and every milestone below it.
The level is not a judgement. It is whatever is ticked.

| Level | Stage | Milestone reached |
|---|---|---|
| 0 | Not assessed | No public artifact |
| 1 | Foundation | Fundamentals worked through and published |
| 2 | Designer | A complete, reviewable design exists |
| 3 | Builder | A working implementation exists |
| 4 | Integrator | It runs inside a complete system |
| 5 | Validator | Measured and verified against stated requirements |
| 6 | Practitioner | That full cycle repeated across 3+ projects and maintained |
| 7 | Specialist | Depth beyond own work: adopted, published, or taught |

**Rules**

1. A milestone is ticked by an artifact anyone can open and check, not by a course, a job title, or an interest.
2. Levels do not skip. A later milestone does not count while an earlier one is open.
3. Simulation does not tick a hardware milestone.
4. A level can go down if a repository is archived or found to overstate itself.

**Levels 5 to 7 are empty everywhere.** Nothing has been measured against a requirement yet, so nothing passes the Validator gate. That is the real state of the profile and the reason the milestones below are ordered the way they are.

---

## Summary

| Domain | Stage | Level | Next milestone |
|---|---|---|---|
| Embedded Systems & Firmware | Integrator | **4/7** | Measure timing, current and memory against requirements |
| Systems Integration & HW/SW | Integrator | **4/7** | Measure the interface and exercise failure modes |
| AI & Computer Vision | Integrator | **4/7** | Report precision, recall, FAR/FRR and latency |
| Engineering Software & Automation | Integrator | **4/7** | Define acceptance criteria and verify against them |
| Electronics Test & Validation | Builder | **3/7** | Run a test procedure and record the results |
| Analog & Digital Electronics | Builder | **3/7** | Put a designed analog block into a working product |
| Radar & Signal Processing | Builder | **3/7** | Run the chain on captured data |
| RF Engineering & Communications | Builder | **3/7** | Design an antenna, or make the link carry real traffic |
| Electronics & PCB Design | Designer | **2/7** | Fabricate, assemble and power up a board |
| Electrical Systems & Protection | Not assessed | **0/7** | Publish one engineering study |

---

## 1. Embedded Systems & Firmware (Integrator, 4/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Register-level MCU programming, not library calls | 15 bare-metal STM32F4 drivers written from the reference manual (`Embedded-Drivers`). ARMv7-M assembly course with keypad, 7-segment and water-sensor projects (`ArmAssemblyBasics`) |
| ✅ | **2 Designer.** Firmware architecture documented before implementation | MCAL layering (`interface` / `config` / `private` / `program`) across every driver. `RFID-ShiftMate-2` architecture, feasibility and project-plan docs |
| ✅ | **3 Builder.** Firmware running on real hardware and doing its job | `RFID-ShiftMate` v1 on ESP32-WROOM-32. 4-bit DAC driver on NUCLEO-F411RE |
| ✅ | **4 Integrator.** Running as a complete product: peripherals, storage, UI, network, with concurrency and power-loss handling | SPI RFID, I2C OLED, DS3231 RTC, LittleFS with atomic temp-promote-rename writes, async web server beside the main loop, FreeRTOS mutex and critical sections on shared state, custom 4 MB partition table |
| ⬜ | **5 Validator.** Timing, current and memory measured against stated requirements | **Next.** Scan-to-feedback latency, web response under load, power-cut cycling against the atomic-write claim, current per mode, worst-case stack |
| ⬜ | **6 Practitioner.** 3+ firmware projects validated and maintained with releases | `RFID-ShiftMate-2` has never run on hardware. `Embedded-Drivers` does not build as published (§12) |
| ⬜ | **7 Specialist.** Firmware adopted by others, published, or taught | |

---

## 2. Systems Integration & HW/SW Co-Design (Integrator, 4/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Interface and protocol concepts applied | Documented pin maps, bus assignments and concurrency contracts across both ShiftMate repos |
| ✅ | **2 Designer.** An interface contract written before either side is built | `api-specification.md` v2.0. Terminal deliberately stateless, portal authoritative, a tap never shown as recorded until the portal commits. Feasibility assessment, network and DNS design |
| ✅ | **3 Builder.** Both sides implemented | `RFID-ShiftMate-2` firmware and `AI-Portal` web application, built and released separately |
| ✅ | **4 Integrator.** An integrated system running end to end | `RFID-ShiftMate` v1: firmware, self-hosted browser admin app, REST API, local storage and RTC working together. `Atlas-Drone`: thrust stand and bifilar pendulum measurements to a Simulink parameter set |
| ⬜ | **5 Validator.** Interface timing measured, failure modes exercised | **Next.** Tap to portal round trip, deliberate network and portal failure against specified behaviour. `tests/integration/` is currently empty |
| ⬜ | **6 Practitioner.** 3+ integrated systems in service | |
| ⬜ | **7 Specialist.** Architecture adopted or published | |

---

## 3. AI & Computer Vision (Integrator, 4/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Detection, tracking and embedding concepts applied correctly | YOLOv8 detection, ByteTrack tracking, face embedding registration |
| ✅ | **2 Designer.** Pipeline architecture and data flow documented | `docs/v0.1`: architecture, data flow, module reference, configuration, known issues |
| ✅ | **3 Builder.** Pipeline running on live video | Both `Employee-Monitoring-System` and `OBSBOT-Tiny2-Monitor` run against real cameras |
| ✅ | **4 Integrator.** Running inside a complete system over sustained operation | 22.5 KB global ID binder reconciling track IDs with identities across re-entries, attendance state machine with grace periods, PTZ control, shift schedule reader, Discord reporting, watchdog. About 150 KB of operating logs across 6 IDs, ISO weeks W09 to W13 of 2026 |
| ⬜ | **5 Validator.** Precision, recall, FAR/FRR and latency measured | **Next.** The ground truth already exists in those logs. Label a held-out slice and report |
| ⬜ | **6 Practitioner.** 3+ systems in service, models tuned on own data | Stock weights only, no training or fine-tuning |
| ⬜ | **7 Specialist.** Model, dataset or method published | |

---

## 4. Engineering Software & Automation (Integrator, 4/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Sound engineering use of the language and libraries | SQLite FTS5, RapidFuzz, PyQt, C++ simulation models, MATLAB App Designer |
| ✅ | **2 Designer.** Method documented before implementation | PDR calculation methodology. Forwarding threshold formula stated for each of 11 protocols |
| ✅ | **3 Builder.** Tools working | `Block-Search`: DWG/DXF indexing with ODA converter integration, preview rendering, packaged build. 11 routing protocols implemented or extended in AquaSim-NG |
| ✅ | **4 Integrator.** Producing results in a real workflow | Automated parameter sweeping, results dashboard, comparative CSVs against AODV/DSDV/DSR baselines, 8 validation scripts, energy-model investigation, TX-power verification |
| ⬜ | **5 Validator.** Verified against stated acceptance criteria, reproducible | **Next.** Verification is currently against baselines, not against a stated criterion. No seed control, no confidence intervals, no CI |
| ⬜ | **6 Practitioner.** 3+ tools maintained with tagged releases and packaging | |
| ⬜ | **7 Specialist.** Adopted outside own projects | `aminx-vldr` is MIT licensed but small, with no external users |

---

## 5. Electronics Test & Validation (Builder, 3/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Measurement and instrument fundamentals documented | Oscilloscope verification method prescribed for the DAC output. Symptom, cause, action troubleshooting guides |
| ✅ | **2 Designer.** A written test procedure with defined steps | `RFID-ShiftMate` bench validation sequence before deployment: wiring, decoupling, bench flash, AP broadcast, scan test, RTC sync. Pre-fabrication checklist covering DRC/ERC, Gerber, drill and assembly outputs |
| ✅ | **3 Builder.** Test tooling built and working | RFID diagnostic endpoint and scanner test mode shipped inside the firmware and exposed in the admin UI. `Atlas-Drone` ingests real thrust-stand data, fits T=bω² and Q=dω², reports R² and warns below 0.95, plus a bifilar pendulum inertia routine and 9 unit tests |
| ⬜ | **4 Integrator.** Procedure run as part of a project with results recorded | **Next.** The procedure exists. No executed run with recorded results is published |
| ⬜ | **5 Validator.** Instrument captures against stated pass/fail limits | No scope, logic analyser, power analyser, VNA or thermal data in any of the 41 repositories |
| ⬜ | **6 Practitioner.** An acceptance test every build must pass, across 3+ projects | `RFID-ShiftMate-2` test directories contain only `.gitkeep` |
| ⬜ | **7 Specialist.** Test method reused by others | |

---

## 6. Analog & Digital Electronics (Builder, 3/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Number systems, logic, bus and circuit fundamentals | `ArmAssemblyBasics` modules 1 to 8: ALU and data path, number systems, bus systems, bitwise logic, memory and addressing |
| ✅ | **2 Designer.** Analog and power blocks designed with justified values | Dual-source power MUX with auto switchover, TVS for over-voltage, SMD fuse for over-current, H-bridge with flyback diodes, three rails with diagnostic indicators. 220 µF and 100 nF decoupling sized from observed brownout behaviour rather than copied |
| ✅ | **3 Builder.** A circuit built and operating | 4-bit R-2R ladder DAC on PB12 to PB15 with configurable VREF and step clamping, running on NUCLEO-F411RE. 7-segment multiplexing, matrix keypad scanning and a water-sensor alarm with piezo, all at register level |
| ⬜ | **4 Integrator.** An analog or digital block operating inside a larger product | **Next.** The DAC is standalone. The SmartBot analog front end has never been built |
| ⬜ | **5 Validator.** Transfer curve, INL/DNL, settling, ripple and thermal measured against spec | No SPICE or mixed-signal simulation published either, despite the Altium mixed-signal accreditation |
| ⬜ | **6 Practitioner.** 3+ analog designs through build and measurement | No amplifier, filter, reference or sensor front end designed from requirements |
| ⬜ | **7 Specialist.** Circuit design reused or published | |

---

## 7. Radar & Signal Processing (Builder, 3/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Radar equation, FFT, sampling and resolution relationships | `FMCW_Params.m` centralises parameters and derives chirp slope and expected beat frequency, so the set is physically self-consistent |
| ✅ | **2 Designer.** Signal chain designed and documented | 7 modular stages with the role of each stated. Explicit scoping note that the work is simulation-driven and holds no proprietary data |
| ✅ | **3 Builder.** Chain implemented and producing correct results | Chirp train generation, free-space two-way propagation with RCS and AWGN, dechirp mixing with up-chirps identified by instantaneous phase slope, Hann-windowed range FFT with peak pick, 2D FFT range-Doppler map. Estimated range printed against true range |
| ⬜ | **4 Integrator.** Chain running on captured data or inside a larger system | **Next.** All simulation. `Radar-Fusion-Research` is Phase 0 of 6: the fusion, calibration and evaluation directories are README stubs |
| ⬜ | **5 Validator.** Range resolution verified against c/2B, Pd/Pfa over Monte Carlo runs | No CFAR implementation, no ROC curves |
| ⬜ | **6 Practitioner.** 3+ validated DSP projects | |
| ⬜ | **7 Specialist.** Method published | Two real modelling corrections exist already: a redundant Jacobsen interpolator removed, and AWGN moved ahead of the LNA gain so thermal noise amplifies correctly |

---

## 8. RF Engineering & Communications (Builder, 3/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Modulation, line coding, framing, S-parameters and VSWR | `TECHNICAL_REFERENCE.md` covers OOK against Manchester with the self-clocking and DC-balance reasoning. `Antenna-Plotting-Toolkit` parses CST far-field, S-parameter and VSWR exports |
| ✅ | **2 Designer.** A link designed and documented | Framing (0xAA / 0x55), CRC-8 with the polynomial stated, adaptive thresholding that samples the noise floor at init, timing specification |
| ✅ | **3 Builder.** Link working on hardware | Two-node optical link with both OOK and Manchester coding, separate bring-up sketch for the lasers, troubleshooting that reasons correctly about receiver saturation, clock drift and photodiode rise time |
| ⬜ | **4 Integrator.** Link carrying data for a system that uses it, or an antenna of your own designed and simulated | **Next.** The toolkit contains no antenna. It post-processes simulation output, it does not produce it |
| ⬜ | **5 Validator.** BER against range and ambient light, VNA S11 against simulated | Default bit duration is 250 ms. FEC and full duplex are unticked on the roadmap |
| ⬜ | **6 Practitioner.** 3+ measured RF or link projects | GNU Radio, HFSS, ADS and Antenna Magus appear on the profile but in no repository |
| ⬜ | **7 Specialist.** Design or method published | |

**Split worth noting.** The communications half is at Builder: line coding, framing, error detection and adaptive receive all work on hardware. The RF-specific half (antennas, propagation, matching) is only at Designer, because no antenna of your own exists. The domain level follows the stronger half, and this note keeps that honest.

---

## 9. Electronics & PCB Design (Designer, 2/7)

| | Milestone | Evidence |
|---|---|---|
| ✅ | **1 Foundation.** Schematic capture, component selection, footprints, libraries | Two complete boards drawn. Altium Education and OrCAD accreditations as training, not as evidence |
| ✅ | **2 Designer.** A complete multilayer design with a full fabrication package | `Void-SmartBot`: 130 x 133 mm **4-layer** board in KiCad. Schematic 326 KB, layout 4.1 MB, 8 Gerber layers including both inner coppers, 6 drill files covering through and layer-pair spans, job file, CSV BOM. Internal ground and power planes, stitching vias called out for EMI, Arduino Mega compatible footprint |
| ⬜ | **3 Builder.** Board fabricated, assembled and powered up | **Next.** No board has been built. Every image in both repos is a CAD render, not a photograph |
| ⬜ | **4 Integrator.** Board running inside the system it was designed for | |
| ⬜ | **5 Validator.** Rails and ripple under load, current, fuse and TVS behaviour, thermal rise measured against requirements | No DRC report, stack-up or impedance definition, thermal analysis or design review record published |
| ⬜ | **6 Practitioner.** 3+ boards through fabricate, bring-up and measure, with revisions documented | `RFID-ShiftMate` publishes board images only: no schematic source, layout source, Gerbers or BOM |
| ⬜ | **7 Specialist.** Design reused by others or published as a reference | |

---

## 10. Electrical Systems & Protection Engineering (Not assessed, 0/7)

| | Milestone | Evidence |
|---|---|---|
| ⬜ | **1 Foundation.** A published artifact showing fundamentals | **Next.** Nothing in the repositories qualifies |
| ⬜ | **2 Designer.** A single-line diagram with fault level calculation and coordination curves, standards and assumptions stated | |
| ⬜ | 3 to 7 | |

**Why 0 and not 1.** Professional work in power systems and medium-voltage switchgear is real experience, and it belongs on a CV where it can be described properly. This map only reads repositories. Scoring that experience as "Foundation" would understate it, and scoring it higher would break rule 1. Zero keeps the two separate, which is the honest option.

**Adjacent repos, for context.** `SwitchScope` is a retrieval assistant over MV switchgear specifications, BOMs, drawings and quotes with citation verification, which shows fluent working knowledge of that documentation. `Block-Search` indexes DWG/DXF libraries for electrical drawing reuse. Both are software built for the domain, not engineering within it.

---

## 11. Repository status

### Active, pushed in the last six months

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
Zero commits from this account in each, so none tick any milestone.

### Legacy, not representative

VoidNetScan, VoidCrusader, VoidCryptoServer, VoidPortScan, VoidKeylogger (2023 to 2024),
Breadth-First-Search-Algorithm, Hospital-Database, University-Database, ClearRAM-Script-Linux (2020 to 2022).

---

## 12. Documentation to fix

| # | Repo | Problem | Fix |
|---|---|---|---|
| 1 | Embedded-Drivers | README documents an API (`yourlib_gpio_init`) and a layout (`include/yourlib/`) that do not exist. Sources include `../include/00-LIB/STD_TYPES.h` while the file is at `core_lib/STD_TYPES.h`. Will not build as published | Rewrite the README against the real API, fix include paths, add one buildable example |
| 2 | RFID-ShiftMate | PCB published as images only. Default admin and WiFi credentials printed in the README | Publish CAD source and fabrication outputs. Generate credentials on first boot |
| 3 | FMCW-Radar-MATLAB-Pipeline | README points to a `figures/` directory and a signal chain explainer that do not exist | Commit the figures and write the explainer. Strongest DSP repo, currently shows least |
| 4 | Radar-Fusion-Research | Directory READMEs describe files that do not exist. Reads as a working fusion system | Status banner at the top, mark stub directories as planned |
| 5 | Void-SmartBot | No statement that the board is unfabricated. Renders can be mistaken for photographs | One line: designed and fabrication-ready, not yet manufactured. Add the design rationale |
| 6 | Antenna-Plotting-Toolkit, Optical-Wireless | Missing licences in places, no results where results are claimed | Add licences and the data behind the claims |
| 7 | All forks | Indistinguishable from own work on the profile page | One line at the top naming the upstream author, or unpin |
| 8 | ArmAssemblyBasics | Final projects have no demo notes or output | Add wiring diagrams and photos for the three projects |

---

## 13. Milestone order

Each item below ticks a specific gate. Items 1 to 4 use hardware and code that already exist.

### Next six months

| # | Do this | Ticks |
|---|---|---|
| 1 | Fabricate, assemble and power up the SmartBot board. Publish photographs, power-on sequence, faults found, rework done | PCB Design → **Builder 3/7** |
| 2 | Run the bench acceptance test and record the results: rails and ripple under load, current draw, thermal rise, pass or fail per line, with instrument captures | Test & Validation → **Integrator 4/7**, then **Validator 5/7** |
| 3 | Measure the 4-bit DAC: transfer curve, INL/DNL, settling time against ideal | Analog & Digital → **Validator 5/7** once it is in a product |
| 4 | Instrument the ShiftMate firmware: latency, response under load, power-cut cycling, current per mode, stack headroom, each against a stated requirement | Embedded → **Validator 5/7** |

### Six to twelve months

| # | Do this | Ticks |
|---|---|---|
| 5 | Design an antenna in CST, fabricate it, measure S11 on a VNA against simulated, plot with your own toolkit | RF → **Integrator 4/7**, then **Validator 5/7** |
| 6 | Characterise the optical link: BER against range and ambient light, link budget, then the Hamming (7,4) FEC already on the roadmap | RF → **Integrator 4/7** |
| 7 | Run the FMCW chain on captured data from a low-cost radar module, or complete one fusion path | Radar → **Integrator 4/7** |
| 8 | Put the SmartBot board into the robot it was designed for | PCB Design → **Integrator 4/7** |

### Twelve to eighteen months

| # | Do this | Ticks |
|---|---|---|
| 9 | Report precision, recall, FAR/FRR and latency from the existing W09 to W13 logs | AI & CV → **Validator 5/7** |
| 10 | Publish one electrical study: single-line diagram, fault level calculation, coordination curves, standards and assumptions stated | Electrical → **Designer 2/7** |
| 11 | Define acceptance criteria for one research framework and verify against them reproducibly | Eng. Software → **Validator 5/7** |
| 12 | Fix the documentation debt in §12, starting with Embedded-Drivers | Credibility across all domains |

**Not a priority:** starting projects in new domains. There are already 41 repositories. Breadth is not the constraint.

---

## 14. Keeping this current

Reviewed every six months: June 2027, December 2027, and on.

1. Re-audit every public repository: tree, commits, docs, tests, published results.
2. For each domain, walk the milestone table top down. Tick only what an artifact proves.
3. The level is the highest ticked milestone with no gaps below it.
4. Mirror the numbers into `scripts/build_capability_map.py` and run it.
5. Add a row to the history below.

**Rules that do not get relaxed**

- A milestone needs an artifact. Not a course, not a job title, not an interest.
- Code volume ticks nothing.
- Simulation does not tick a hardware milestone.
- Levels do not skip.
- Professional experience with no public artifact stays at 0 here and lives on the CV instead.
- If a domain stalls for two cycles, say so rather than restating the level.

### History

| Date | Change |
|---|---|
| 1 Dec 2026 | First assessment on the milestone ladder. 41 repos audited, 5 forks excluded. Integrator x4, Builder x4, Designer x1, Not assessed x1. Levels 5 to 7 empty across all domains |
