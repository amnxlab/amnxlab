#!/usr/bin/env python3
"""
build_capability_map.py
=======================

Renders the Engineering Capability Map overview diagram from the data below.

    python scripts/build_capability_map.py

Output:
    assets/capability/capability-overview.svg

Per-domain levels, evidence and limitations live in docs/capability-evidence.md,
which is the source of truth for this diagram.

The map is reassessed every six months. Edit the data, re-run, then update
docs/capability-evidence.md to match.

Rules for editing:
    1. A level moves when a published artifact moves it, not a course,
       a job title, or an interest.
    2. Code volume is not a level. L4 needs measurement against a stated
       requirement. L5 needs that repeated across substantial projects.
    3. Simulation is not hardware validation.
    4. A planned architecture is not an implemented system.
    5. Forks with no commits by this account are not evidence.
    6. Professional experience that produced no public artifact is marked
       L0 (not assessed), not a low level. Power systems work belongs on the
       CV, not on this map.
"""

from __future__ import annotations

import html
import math
from pathlib import Path

# --------------------------------------------------------------------------
# Overview diagram: (label lines, level), clockwise from the top.
#
# The level is drawn as that many filled dots out of five:
#   L0 not assessed          L3 works inside a system
#   L1 fundamentals          L4 measured and verified
#   L2 built and working     L5 repeated validated depth
#
# Levels are set in docs/capability-evidence.md. Change them there first,
# then mirror the number here.
# --------------------------------------------------------------------------

HUB_LINES = ["ELECTRONICS", "& HARDWARE"]
HUB_SUB = "ENGINEERING"

OVERVIEW = [
    (["Embedded", "Systems"], 3),
    (["Test &", "Validation"], 2),
    (["Systems", "Integration"], 3),
    (["AI &", "Intelligent", "Sensing"], 3),
    (["DSP & Signal", "Processing"], 2),
    (["RF &", "Communications"], 2),
]

# --------------------------------------------------------------------------
# Style: one accent, neutrals, light and dark
# --------------------------------------------------------------------------

STYLE = """
  .bg      { fill: #ffffff; }
  .link    { stroke: #c9d1d9; stroke-width: 1.5; }
  .orbit   { fill: none; stroke: #eef1f4; stroke-width: 1; }
  .halo    { fill: none; stroke: #dbe6f7; stroke-width: 1.5; }
  .node    { fill: #ffffff; stroke: #cfd7df; stroke-width: 1.5; }
  .dom     { fill: #10151b; font-weight: 600; }
  .foot    { fill: #7a848f; }
  .dot-on  { fill: #1f5fbf; }
  .dot-off { fill: #dde3e9; }
  .hubtext { fill: #ffffff; font-weight: 700; }
  .hubsub  { fill: #cfe0fa; letter-spacing: 1.6px; }
  .hub     { fill: #1f5fbf; }

  @media (prefers-color-scheme: dark) {
    .bg      { fill: #0d1117; }
    .link    { stroke: #39424e; }
    .orbit   { stroke: #1b222b; }
    .halo    { stroke: #23364f; }
    .node    { fill: #11171f; stroke: #313b47; }
    .dom     { fill: #e8edf3; }
    .foot    { fill: #7d8894; }
    .dot-on  { fill: #3b82f6; }
    .dot-off { fill: #262f3a; }
    .hub     { fill: #1b4fa8; }
    .hubsub  { fill: #bcd4f7; }
  }
"""

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "capability"


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def text(x, y, body, cls, size, *, anchor="start", family=SANS):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-family="{family}" '
            f'font-size="{size}" text-anchor="{anchor}">{esc(body)}</text>')


# --------------------------------------------------------------------------
# Overview diagram
# --------------------------------------------------------------------------

def build_overview() -> str:
    W, H = 880, 492
    cx, cy = 440, 224
    rx, ry = 330, 162
    hub_r, node_r = 88, 56
    dot_r, dot_gap = 3.4, 11

    p: list[str] = []
    p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="orbit"/>')

    nodes = []
    for i, (lines, level) in enumerate(OVERVIEW):
        a = math.radians(-90 + 60 * i)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        nodes.append((x, y, lines, level))
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" class="link"/>')

    p.append(f'<circle cx="{cx}" cy="{cy}" r="{hub_r + 9}" class="halo"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{hub_r}" class="hub"/>')
    for j, line in enumerate(HUB_LINES):
        p.append(text(cx, cy - 10 + j * 22, line, "hubtext", 18, anchor="middle"))
    p.append(text(cx, cy + 34, HUB_SUB, "hubsub", 10.5, anchor="middle"))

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

    ky, kx = H - 26, cx - 92
    for k in range(5):
        p.append(f'<circle cx="{kx + k * dot_gap}" cy="{ky - 4}" r="{dot_r}" '
                 f'class="{"dot-on" if k < 3 else "dot-off"}"/>')
    p.append(text(kx + 4 * dot_gap + 14, ky, "evidence level L0 to L5", "foot", 11.5))

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="Electronics and hardware engineering at the centre, connected to '
            f'embedded systems, test and validation, systems integration, AI and intelligent sensing, '
            f'DSP and signal processing, and RF and communications">'
            f"<style>{STYLE}</style>"
            f'<rect width="{W}" height="{H}" class="bg"/>' + "".join(p) + "</svg>")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    name, svg = "capability-overview.svg", build_overview()
    (OUT_DIR / name).write_text(svg, encoding="utf-8")
    print(f"wrote assets/capability/{name}  ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
