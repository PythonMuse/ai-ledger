"""Generate branded visuals for AI Governance for Controllers.

Run from anywhere:
    python generate_visuals.py

Article visuals (./visuals/) are built at true slide size (13.333 x 7.5 in)
with scripts/slide_kit.py, so the point size set here is the point size when
the image is dropped on a PowerPoint slide: 24pt body, 28pt+ headings, nothing
under 22pt. Each drawing function is written once and used twice: framed
(header bar + footer) for the article, and header-less (./visuals/slides/) as
an optional slide variant.

Visuals:
  07_visual_front.png              Hero: policy in a binder vs. controls in the workspace
  07_governance_flow.png           Policy -> register -> assessment -> controls -> evidence
  07_repo_architecture.png         The repository grouped as Policy / Operate / Prove
  07_instructed_vs_enforced.png    Rules files instruct; permission settings enforce

Rules: .claude/skills/pythonmuse-slide-visuals/SKILL.md. save_slide() raises
if any text is under 22pt or runs off the edge. On top of that, every label
placed inside a box is registered with fit() and checked against that box
before saving, because save_slide() cannot see text spilling out of a card.
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from slide_kit import (  # noqa: E402
    FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP, SLIDE_TARGET_PT, blank_slide,
    framed_slide, save_slide)

DEEP_NAVY     = "#002639"
BRIGHT_TEAL   = "#3ABFB9"
GOLDEN_YELLOW = "#FFD75E"
WARM_GLOW     = "#F5D384"
OCEAN_TEAL    = "#005F6F"
SEA_GREEN     = "#2BA19A"
WHITE         = "#FFFFFF"
LIGHT_GRAY    = "#F5F5F5"

plt.rcParams["font.family"] = "sans-serif"

FOOTER = "PythonMuse LLC  |  www.pythonmuse.com"
OUT = Path(__file__).parent / "visuals"
SLIDES_OUT = OUT / "slides"

HEAD_PT = 28      # card headings and focal words
BODY_PT = SLIDE_TARGET_PT
BOX_PAD = 0.002

# Slide variants use (almost) the whole canvas.
SLIDE_TOP, SLIDE_BOTTOM = 0.94, 0.06


# ---------------------------------------------------------------------------
# Containment check: text registered with fit() must stay inside its box.
# ---------------------------------------------------------------------------
_FITS = []


def fit(t, x0, x1, y0, y1):
    """Register text object t as belonging inside the box (figure fractions)."""
    _FITS.append((t, x0, x1, y0, y1))
    return t


def check_fits(fig):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    problems = []
    for t, x0, x1, y0, y1 in _FITS:
        if t.figure is not fig:
            continue
        bb = inv.transform_bbox(t.get_window_extent(r))
        if (bb.x0 < x0 + 0.008 or bb.x1 > x1 - 0.008
                or bb.y0 < y0 + 0.004 or bb.y1 > y1 - 0.004):
            problems.append(f"spills out of its box: '{t.get_text()[:40]}'")
    _FITS.clear()
    if problems:
        plt.close(fig)
        raise ValueError("Layout check failed:\n  - " + "\n  - ".join(problems))


def save(fig, path):
    check_fits(fig)
    path.parent.mkdir(parents=True, exist_ok=True)
    save_slide(fig, str(path))


# ---------------------------------------------------------------------------
# Shared drawing helpers (all coordinates are 0-1 figure fractions)
# ---------------------------------------------------------------------------
def box(ax, x, y, w, h, fill, zorder=2, rounding=0.02):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad={BOX_PAD},rounding_size={rounding}",
        facecolor=fill, edgecolor="none", zorder=zorder))


def arrow(ax, start, end, color=SEA_GREEN, lw=6, head=40):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                mutation_scale=head, shrinkA=0, shrinkB=0),
                zorder=5)


def label(ax, x, y, s, bounds, size=BODY_PT, color=DEEP_NAVY, weight="normal",
          ha="center", va="center", **kw):
    t = ax.text(x, y, s, fontsize=size, color=color, fontweight=weight,
                ha=ha, va=va, zorder=6, **kw)
    return fit(t, *bounds)


def band(ax, text, y, h, fill=GOLDEN_YELLOW, color=DEEP_NAVY, size=HEAD_PT):
    box(ax, 0.03, y, 0.94, h, fill)
    label(ax, 0.5, y + h / 2, text, (0.03, 0.97, y, y + h), size=size,
          color=color, weight="bold")


def split_area(top, bottom, band_frac=0.17, gap=0.03):
    """(band_y, band_h, content_y, content_h) with a takeaway band at the
    bottom of the content area."""
    band_h = (top - bottom) * band_frac
    cy = bottom + band_h + gap
    return bottom, band_h, cy, top - cy


def make_pair(draw, name, title, subtitle):
    """Article version (framed) and slide version (header-less)."""
    fig, ax = framed_slide(title, subtitle, FOOTER)
    draw(ax, FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM)
    save(fig, OUT / f"07_{name}.png")
    fig, ax = blank_slide()
    draw(ax, SLIDE_TOP, SLIDE_BOTTOM)
    save(fig, SLIDES_OUT / f"07_{name}_slide.png")


def card_list(ax, x, y, w, h, fill, head, head_col, items, body_col,
              head_size=HEAD_PT, bullet="•  "):
    """A card with a heading and a short list, evenly spaced."""
    box(ax, x, y, w, h, fill)
    bounds = (x, x + w, y, y + h)
    label(ax, x + 0.025, y + h - 0.075, head, bounds, size=head_size,
          color=head_col, weight="bold", ha="left")
    area_top, area_bottom = y + h - 0.15, y + 0.03
    n = len(items)
    step = min((area_top - area_bottom - 0.06) / max(n - 1, 1), 0.12)
    mid = (area_top + area_bottom) / 2
    first = mid + step * (n - 1) / 2
    for k, item in enumerate(items):
        label(ax, x + 0.03, first - k * step, bullet + item, bounds,
              color=body_col, ha="left")


def two_cards(ax, top, bottom, left, right, takeaway, band_fill=GOLDEN_YELLOW,
              band_color=DEEP_NAVY, versus=False):
    """Left card -> arrow (or "vs.") -> right card, with a takeaway band
    underneath. left/right: (fill, heading, heading colour, items, body colour).
    Use versus=True when the two sides are alternatives, not a progression."""
    by, bh, cy, ch = split_area(top, bottom, band_frac=0.17)
    w = 0.40
    left_x, right_x = 0.03, 0.97 - w
    card_list(ax, left_x, cy, w, ch, *left)
    card_list(ax, right_x, cy, w, ch, *right)
    mid_y = cy + ch / 2
    if versus:
        ax.text(0.5, mid_y, "vs.", fontsize=36, fontweight="bold",
                color=OCEAN_TEAL, ha="center", va="center", zorder=6)
    else:
        arrow(ax, (left_x + w + 0.02, mid_y), (right_x - 0.02, mid_y))
    band(ax, takeaway, by, bh, fill=band_fill, color=band_color)


# ---------------------------------------------------------------------------
# 1. Hero: policy in a binder -> controls in the workspace
# ---------------------------------------------------------------------------
def draw_hero(ax, top, bottom):
    two_cards(
        ax, top, bottom,
        (LIGHT_GRAY, "Policy in a binder", OCEAN_TEAL,
         ["Written once", "Read rarely", "Hard to prove"], DEEP_NAVY),
        (OCEAN_TEAL, "Controls in use", WARM_GLOW,
         ["Register, assessments", "Enforced settings",
          "Evidence every run"], WHITE),
        "Governance lives where the work happens.")


# ---------------------------------------------------------------------------
# 2. Governance flow: five steps, left to right
# ---------------------------------------------------------------------------
FLOW = [
    ("1", "Policy",               DEEP_NAVY,     WHITE),
    ("2", "Use case\nregister",   OCEAN_TEAL,    WHITE),
    ("3", "Assess\nrisk",         SEA_GREEN,     WHITE),
    ("4", "Controls\nand skills", BRIGHT_TEAL,   DEEP_NAVY),
    ("5", "Evidence\nreviewed",   GOLDEN_YELLOW, DEEP_NAVY),
]


def draw_governance_flow(ax, top, bottom):
    by, bh, cy, ch = split_area(top, bottom, band_frac=0.17)
    n, gap = len(FLOW), 0.03
    w = (0.94 - gap * (n - 1)) / n
    h = min(ch * 0.80, 0.42)
    y = cy + (ch - h) / 2
    for i, (num, text, fill, fg) in enumerate(FLOW):
        x = 0.03 + i * (w + gap)
        box(ax, x, y, w, h, fill)
        bounds = (x, x + w, y, y + h)
        label(ax, x + w / 2, y + h - 0.08, num, bounds, size=32,
              color=fg, weight="bold")
        label(ax, x + w / 2, y + h * 0.38, text, bounds, color=fg,
              weight="bold", linespacing=1.2)
        if i < n - 1:
            arrow(ax, (x + w + 0.004, y + h / 2),
                  (x + w + gap - 0.004, y + h / 2), color=DEEP_NAVY, lw=4, head=22)
    band(ax, "Policy becomes operational. Controls become provable.",
         by, bh, fill=DEEP_NAVY, color=WARM_GLOW)


# ---------------------------------------------------------------------------
# 3. Repository grouped as Policy / Operate / Prove
# ---------------------------------------------------------------------------
def draw_repo_architecture(ax, top, bottom):
    by, bh, cy, ch = split_area(top, bottom, band_frac=0.17)
    n, gap = 3, 0.03
    w = (0.94 - gap * (n - 1)) / n
    groups = [
        (LIGHT_GRAY, "Policy", OCEAN_TEAL,
         ["docs/", "inventory/", "assessments/"], DEEP_NAVY),
        (OCEAN_TEAL, "Operate", WARM_GLOW,
         ["skills/", "agents/", "rules files", "enforced settings"], WHITE),
        (LIGHT_GRAY, "Prove", OCEAN_TEAL,
         ["evidence/", "run logs", "reviewer sign-off"], DEEP_NAVY),
    ]
    for i, group in enumerate(groups):
        card_list(ax, 0.03 + i * (w + gap), cy, w, ch, *group)
    band(ax, "The repository is the control system.", by, bh)


# ---------------------------------------------------------------------------
# 4. Instructed vs. enforced
# ---------------------------------------------------------------------------
def draw_instructed_vs_enforced(ax, top, bottom):
    two_cards(
        ax, top, bottom,
        (LIGHT_GRAY, "Instructed", OCEAN_TEAL,
         ["Rules files", "Tells the co-pilot", "Like a written policy"],
         DEEP_NAVY),
        (OCEAN_TEAL, "Enforced", WARM_GLOW,
         ["Permission settings", "Blocks the action",
          "Like a system lock"], WHITE),
        "Know which of your AI controls are which.", versus=True)


if __name__ == "__main__":
    make_pair(draw_hero, "visual_front", "AI Governance for Controllers",
              "Turning AI policy into real controls")
    make_pair(draw_governance_flow, "governance_flow",
              "From AI Policy to Operational Controls",
              "The controller's governance flow")
    make_pair(draw_repo_architecture, "repo_architecture",
              "Controller Governance Repository",
              "Each folder serves a governance purpose")
    make_pair(draw_instructed_vs_enforced, "instructed_vs_enforced",
              "Instruction vs. Enforcement",
              "Rules files guide the co-pilot. Settings stop it.")
    print(f"[OK] visuals written to {OUT}")
