#!/usr/bin/env python3
"""
build_capability_map.py
=======================

Renders the two Engineering Capability Map SVGs from a single data block.

    python scripts/build_capability_map.py

Outputs
-------
    assets/capability/capability-map-detailed.svg
    assets/capability/capability-overview.svg

Why this exists
---------------
The capability map is meant to be re-assessed every six months. Editing a
1000-line hand-written SVG twice a year is how living documents die. Edit the
DOMAINS / OVERVIEW / REVIEW_* data below, re-run this script, and update
docs/capability-evidence.md to match.

Rules for editing (keep the map honest)
---------------------------------------
1.  A level only moves when a *published artifact* moves it. Not a course,
    not a job title, not an interest.
2.  Simulation evidence never counts as hardware validation. A board that was
    never fabricated is a design, not a validated design.
3.  A proposed architecture is not an implemented system.
4.  If evidence is thin, mark the domain lower and write down what is missing.
    A conservative map that survives a technical interview beats an
    impressive one that does not.
"""

from __future__ import annotations

import html
from pathlib import Path

# --------------------------------------------------------------------------
# Review metadata
# --------------------------------------------------------------------------

LAST_UPDATED = "1 December 2026"
NEXT_REVIEW = "June 2027"
ASSESSMENT_BASIS = "41 public repositories reviewed · 5 forks excluded"

# --------------------------------------------------------------------------
# Maturity framework
# --------------------------------------------------------------------------

LEVELS = [
    ("L0", "Not assessed", "No evidence reviewed"),
    ("L1", "Fundamentals", "Theory and exercises"),
    ("L2", "Implementation", "Built it, it works"),
    ("L3", "Integration", "Works inside a system"),
    ("L4", "Validation", "Measured and verified"),
    ("L5", "Advanced", "Repeated validated depth"),
]

# --------------------------------------------------------------------------
# Domain assessment
#   (domain, level, one-line evidence statement, supporting repositories)
# --------------------------------------------------------------------------

GROUPS: list[tuple[str, list[tuple[str, int, str, str]]]] = [
    (
        "Core electronics & hardware",
        [
            (
                "Electronics & PCB Design",
                2,
                "4-layer board, full fabrication package — never fabricated",
                "Void-SmartBot · RFID-ShiftMate",
            ),
            (
                "Electronics Test & Validation",
                1,
                "Bench procedure + one debugged brownout — no instrument data",
                "RFID-ShiftMate · Atlas-Drone",
            ),
            (
                "Analog & Digital Electronics",
                2,
                "Power MUX, TVS/fuse, H-bridge, R-2R DAC — never measured",
                "Void-SmartBot · 4-Bit-DAC-Driver · ArmAssemblyBasics",
            ),
            (
                "Embedded Systems & Firmware",
                3,
                "ESP32 appliance + 15 bare-metal STM32 drivers — untimed",
                "RFID-ShiftMate · RFID-ShiftMate-2 · Embedded-Drivers",
            ),
        ],
    ),
    (
        "Signals, RF & communications",
        [
            (
                "RF Engineering & Communications",
                2,
                "Working optical link, CST post-processing — no VNA data",
                "Optical-Wireless-Communication-System · Antenna-Plotting-Toolkit",
            ),
            (
                "Radar & Signal Processing",
                2,
                "Full FMCW chain in simulation — fusion designed, not built",
                "FMCW-Radar-MATLAB-Pipeline · Radar-Fusion-Research",
            ),
        ],
    ),
    (
        "Systems & intelligent software",
        [
            (
                "Systems Integration & HW/SW Co-Design",
                3,
                "Firmware ↔ portal over a versioned contract — untested end to end",
                "RFID-ShiftMate · RFID-ShiftMate-2 + AI-Portal",
            ),
            (
                "AI & Computer Vision",
                3,
                "Ran for weeks on real cameras — no accuracy benchmark",
                "Employee-Monitoring-System · OBSBOT-Tiny2-Monitor",
            ),
            (
                "Engineering Software & Automation",
                4,
                "Swept, instrumented, verified against baselines",
                "NS3-Research · AODV-FreeSpace-Research · Block-Search · Atlas-Drone",
            ),
        ],
    ),
    (
        "Adjacent — limited public evidence",
        [
            (
                "Electrical Systems & Protection Engineering",
                1,
                "Tooling over switchgear documents — no studies or calcs",
                "SwitchScope · Block-Search-AutoCAD-Library",
            ),
        ],
    ),
]

# --------------------------------------------------------------------------
# Minimal overview map
# --------------------------------------------------------------------------

HUB_LINES = ["ELECTRONICS", "& HARDWARE"]
HUB_SUB = "ENGINEERING"

# Satellites, clockwise from the top. Labels are broken into short lines so the
# diagram reads as a diagram: no sentences, no repository names, no prose.
# (lines, level)
OVERVIEW = [
    (["Embedded", "Systems"], 3),
    (["Test &", "Validation"], 1),
    (["Systems", "Integration"], 3),
    (["AI &", "Intelligent", "Sensing"], 3),
    (["DSP & Signal", "Processing"], 2),
    (["RF &", "Communications"], 2),
]

# --------------------------------------------------------------------------
# Palette — restrained: one accent, neutrals, no status colours
# --------------------------------------------------------------------------

STYLE = """
  .bg     { fill: #ffffff; }
  .panel  { fill: #f6f8fa; stroke: #d8dee4; stroke-width: 1; }
  .card   { fill: #ffffff; stroke: #d8dee4; stroke-width: 1; }
  .rule   { stroke: #e4e8ec; stroke-width: 1; }
  .link   { stroke: #c4ccd4; stroke-width: 1.5; }
  .orbit  { fill: none; stroke: #eceff2; stroke-width: 1; }
  .halo   { fill: none; stroke: #dbe6f7; stroke-width: 1.5; }
  .node   { fill: #ffffff; stroke: #cfd7df; stroke-width: 1.5; }
  .dot-on  { fill: #1f5fbf; }
  .dot-off { fill: #dde3e9; }
  .title  { fill: #10151b; font-weight: 700; }
  .sub    { fill: #5b6672; }
  .dom    { fill: #10151b; font-weight: 600; }
  .ev     { fill: #4a545f; }
  .repo   { fill: #7a848f; }
  .grp    { fill: #7a848f; font-weight: 700; letter-spacing: 1.2px; }
  .lvl    { fill: #1f5fbf; font-weight: 700; }
  .seg-on  { fill: #1f5fbf; }
  .seg-off { fill: #e6eaee; }
  .hub     { fill: #1f5fbf; }
  .hubtext { fill: #ffffff; font-weight: 700; }
  .hubsub  { fill: #cfe0fa; }
  .foot   { fill: #7a848f; }

  @media (prefers-color-scheme: dark) {
    .bg     { fill: #0d1117; }
    .panel  { fill: #141b24; stroke: #2a323c; }
    .card   { fill: #11171f; stroke: #2a323c; }
    .rule   { stroke: #222a34; }
    .link   { stroke: #39424e; }
    .orbit  { stroke: #1b222b; }
    .halo   { stroke: #23364f; }
    .node   { fill: #11171f; stroke: #313b47; }
    .dot-on  { fill: #3b82f6; }
    .dot-off { fill: #262f3a; }
    .title  { fill: #e8edf3; }
    .sub    { fill: #93a0ae; }
    .dom    { fill: #e8edf3; }
    .ev     { fill: #aab5c0; }
    .repo   { fill: #7d8894; }
    .grp    { fill: #7d8894; }
    .lvl    { fill: #6ea8fe; }
    .seg-on  { fill: #3b82f6; }
    .seg-off { fill: #222a34; }
    .hub     { fill: #1b4fa8; }
    .hubtext { fill: #ffffff; }
    .hubsub  { fill: #bcd4f7; }
    .foot   { fill: #7d8894; }
  }
"""

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "capability"


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def text(x, y, content, cls, size, *, anchor="start", family=SANS):
    return (
        f'<text x="{x}" y="{y}" class="{cls}" font-family="{family}" '
        f'font-size="{size}" text-anchor="{anchor}">{esc(content)}</text>'
    )


# --------------------------------------------------------------------------
# Detailed map
# --------------------------------------------------------------------------

def build_detailed() -> str:
    W = 1120
    M = 40
    seg_w, seg_gap = 48, 10
    track_w = 6 * seg_w + 5 * seg_gap          # 338
    track_x = W - M - track_w                   # 742
    row_h = 62

    p: list[str] = []
    y = 0

    # ---- header -----------------------------------------------------------
    p.append(text(M, 56, "Engineering Capability Map", "title", 27))
    p.append(text(M, 84, "Evidence maturity across ten engineering domains, assessed from published repository artifacts.", "sub", 13))
    p.append(text(W - M, 50, f"Last updated {LAST_UPDATED}", "sub", 12, anchor="end"))
    p.append(text(W - M, 68, f"Next review {NEXT_REVIEW}", "sub", 12, anchor="end"))
    p.append(text(W - M, 86, ASSESSMENT_BASIS, "repo", 10.5, anchor="end", family=MONO))
    p.append(f'<line x1="{M}" y1="104" x2="{W - M}" y2="104" class="rule"/>')

    # ---- legend -----------------------------------------------------------
    ly = 120
    p.append(f'<rect x="{M}" y="{ly}" width="{W - 2 * M}" height="92" rx="6" class="panel"/>')
    p.append(text(M + 18, ly + 24, "EVIDENCE MATURITY SCALE", "grp", 10.5))
    col_w = (W - 2 * M - 36) / 6
    for i, (code, name, desc) in enumerate(LEVELS):
        cx = M + 18 + i * col_w
        p.append(f'<rect x="{cx}" y="{ly + 34}" width="{seg_w}" height="7" rx="3.5" class="{"seg-on" if i else "seg-off"}"/>')
        p.append(text(cx, ly + 60, f"{code} · {name}", "dom", 12))
        p.append(text(cx, ly + 77, desc, "ev", 10.5))
    p.append(text(W - M - 18, ly + 24, "Levels describe the maturity of published evidence, not certified skill", "sub", 10.5, anchor="end"))

    # ---- column header ----------------------------------------------------
    y = ly + 92 + 26
    for i, (code, _, _) in enumerate(LEVELS):
        p.append(text(track_x + i * (seg_w + seg_gap) + seg_w / 2, y, code, "repo", 10.5, anchor="middle", family=MONO))
    y += 10

    # ---- domain rows ------------------------------------------------------
    for gi, (group, rows) in enumerate(GROUPS):
        y += 26 if gi else 20
        p.append(text(M, y, group.upper(), "grp", 10.5))
        y += 10
        for domain, level, evidence, repos in rows:
            top = y
            p.append(f'<rect x="{M}" y="{top}" width="{W - 2 * M}" height="{row_h - 8}" rx="6" class="card"/>')
            p.append(text(M + 16, top + 21, domain, "dom", 14))
            p.append(text(M + 16, top + 38, evidence, "ev", 11.5))
            p.append(text(M + 16, top + 50, repos, "repo", 10.5, family=MONO))
            p.append(text(track_x - 14, top + 33, LEVELS[level][0], "lvl", 16, anchor="end"))
            for i in range(6):
                sx = track_x + i * (seg_w + seg_gap)
                cls = "seg-on" if i <= level else "seg-off"
                p.append(f'<rect x="{sx}" y="{top + 24}" width="{seg_w}" height="9" rx="4.5" class="{cls}"/>')
            y += row_h

    # ---- footer -----------------------------------------------------------
    y += 14
    p.append(f'<line x1="{M}" y1="{y}" x2="{W - M}" y2="{y}" class="rule"/>')
    y += 22
    p.append(text(M, y, "Simulation is not reported as hardware validation. A proposed architecture is not reported as an implemented system.", "foot", 11))
    y += 17
    p.append(text(M, y, "Forked repositories contribute no evidence. Professional employment is not assessed here — only what is published and inspectable.", "foot", 11))
    y += 17
    p.append(text(M, y, "Full reasoning, limitations and advancement criteria: docs/capability-evidence.md", "foot", 11, family=MONO))

    H = y + 26
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-label="Engineering capability map showing evidence maturity levels across ten domains">'
        f"<style>{STYLE}</style>"
        f'<rect width="{W}" height="{H}" class="bg"/>' + "".join(p) + "</svg>"
    )


# --------------------------------------------------------------------------
# Minimal overview map
# --------------------------------------------------------------------------

def build_overview() -> str:
    """Hub and satellites. Graphics carry the meaning; text is labels only."""
    import math

    W, H = 880, 492
    cx, cy = 440, 224          # hub centre
    rx, ry = 330, 162          # satellite orbit
    hub_r, node_r = 88, 56
    dot_r, dot_gap = 3.4, 11

    p: list[str] = []

    # --- orbit guide + connectors (drawn first, circles cover the inner ends)
    p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="orbit"/>')
    nodes = []
    for i, (lines, level) in enumerate(OVERVIEW):
        a = math.radians(-90 + 60 * i)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        nodes.append((x, y, lines, level))
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" class="link"/>')

    # --- hub
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{hub_r + 9}" class="halo"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{hub_r}" class="hub"/>')
    for j, line in enumerate(HUB_LINES):
        p.append(text(cx, cy - 10 + j * 22, line, "hubtext", 18, anchor="middle"))
    p.append(text(cx, cy + 34, HUB_SUB, "hubsub", 11, anchor="middle"))

    # --- satellites
    for x, y, lines, level in nodes:
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{node_r}" class="node"/>')
        top = y - (len(lines) - 1) * 7.5 - 6
        for j, line in enumerate(lines):
            p.append(text(x, top + j * 15, line, "dom", 12.5, anchor="middle"))
        dy = y + (18 if len(lines) == 2 else 26)
        x0 = x - (4 * dot_gap) / 2
        for k in range(5):
            cls = "dot-on" if k < level else "dot-off"
            p.append(f'<circle cx="{x0 + k * dot_gap:.1f}" cy="{dy:.1f}" r="{dot_r}" class="{cls}"/>')

    # --- one-line key
    ky = H - 26
    kx = cx - 96
    for k in range(5):
        p.append(f'<circle cx="{kx + k * dot_gap}" cy="{ky - 4}" r="{dot_r}" class="{"dot-on" if k < 3 else "dot-off"}"/>')
    p.append(text(kx + 4 * dot_gap + 14, ky, "evidence maturity L0–L5", "foot", 11.5))

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-label="Electronics and hardware engineering at the centre, connected to embedded systems, '
        f'test and validation, systems integration, AI and intelligent sensing, DSP and signal processing, '
        f'and RF and communications">'
        f"<style>{STYLE}</style>"
        f'<rect width="{W}" height="{H}" class="bg"/>' + "".join(p) + "</svg>"
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, svg in (
        ("capability-map-detailed.svg", build_detailed()),
        ("capability-overview.svg", build_overview()),
    ):
        path = OUT_DIR / name
        path.write_text(svg, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}  ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
