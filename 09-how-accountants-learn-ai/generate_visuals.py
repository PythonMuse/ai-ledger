"""
Generate visuals for "How Accountants Learn AI".

All visuals are built at true 16:9 slide size with scripts/slide_kit.py, so the
point size in the code is the point size on a projected slide (24pt body text,
never below 22pt). save_slide() refuses to write a visual that breaks that rule.

Visual 01: Hero -- learn AI the way we learned Excel (four habits).
Visual 02: The AI Training Gap -- course estimates from research at original
           publication (March 2026). Point-in-time figures; not updated.
Visual 03: Excel Had a Ladder. AI Training Has Topics.

Run from anywhere:  python generate_visuals.py
Saved to articles/09-how-accountants-learn-ai/visuals/
"""

import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "scripts"))
from slide_kit import (  # noqa: E402
    FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP, SLIDE_H_IN, SLIDE_TARGET_PT,
    framed_slide, save_slide)

# -- PythonMuse brand colors (root SKILL.md) ---------------------------------
DEEP_NAVY     = "#002639"
BRIGHT_TEAL   = "#3ABFB9"
GOLDEN_YELLOW = "#FFD75E"
WARM_GLOW     = "#F5D384"
OCEAN_TEAL    = "#005F6F"
SOFT_SAGE     = "#91BE8E"
SEA_GREEN     = "#2BA19A"
WHITE         = "#FFFFFF"
LIGHT_TEAL    = "#EDF5F5"   # light card bodies

plt.rcParams["font.family"] = "sans-serif"

FOOTER = "PythonMuse LLC  |  www.pythonmuse.com"
BODY = SLIDE_TARGET_PT          # 24pt
BOX_PAD = 0.004

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "visuals")


def out(name):
    return os.path.join(OUT_DIR, name)


def inch(v):
    """Inches of slide height -> fraction of figure height."""
    return v / SLIDE_H_IN


def box(ax, xy, w, h, fill, zorder=2, rounding=0.012):
    ax.add_patch(FancyBboxPatch(
        xy, w, h, boxstyle=f"round,pad={BOX_PAD},rounding_size={rounding}",
        facecolor=fill, edgecolor="none", linewidth=0, zorder=zorder))


def arrow(ax, start, end, color=DEEP_NAVY, width=4.5, scale=30, zorder=5):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=width,
                                mutation_scale=scale, shrinkA=0, shrinkB=0),
                zorder=zorder)


# ===========================================================================
# 1. Hero -- four habits, left to right
# ===========================================================================
def make_hero():
    fig, ax = framed_slide("How Accountants Learn AI",
                           "The same way we learned Excel.", FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM

    steps = [
        ("Experiment", OCEAN_TEAL, WHITE),
        ("Observe", SEA_GREEN, WHITE),
        ("Build small\nworkflows", BRIGHT_TEAL, DEEP_NAVY),
        ("Learn from\neach other", GOLDEN_YELLOW, DEEP_NAVY),   # focal point
    ]
    left, right = 0.04, 0.96
    gap = 0.045
    w = (right - left - gap * (len(steps) - 1)) / len(steps)
    h = inch(1.9)
    y = bottom + (top - bottom - h) / 2 + inch(0.35)
    x = left
    for i, (label, fill, txt) in enumerate(steps):
        box(ax, (x, y), w, h, fill)
        ax.text(x + w / 2, y + h / 2, label, fontsize=28, fontweight="bold",
                color=txt, ha="center", va="center", linespacing=1.2,
                zorder=4)
        if i < len(steps) - 1:
            arrow(ax, (x + w + 0.006, y + h / 2),
                  (x + w + gap - 0.006, y + h / 2))
        x += w + gap

    ax.text(0.5, y - inch(0.75),
            "Not by waiting for the perfect course.",
            fontsize=BODY, fontstyle="italic", color=OCEAN_TEAL,
            ha="center", va="center")
    save_slide(fig, out("09_visual_front.png"))


# ===========================================================================
# 2. The AI Training Gap -- original March 2026 research, unchanged
# ===========================================================================
GAP_ROWS = [
    # label, bar height (range midpoint), label on bar, fill, text color
    ("Excel courses", 4250, "~3,500 to 5,000", OCEAN_TEAL, WHITE),
    ("AI courses (general)", 2750, "~2,000 to 3,500", SEA_GREEN, WHITE),
    ("AI for accounting", 150, "Less than 150", GOLDEN_YELLOW, DEEP_NAVY),
]


def make_training_gap():
    fig, ax = framed_slide("The AI Training Gap for Accountants",
                           "Estimated U.S. courses, from research in March 2026",
                           FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM

    label_x = 0.04
    bar_x0 = 0.37
    bar_max_w = 0.59
    vmax = 5000
    row_h = inch(0.95)
    gap = inch(0.35)
    y = top - inch(0.45) - row_h

    for label, value, value_text, fill, txt in GAP_ROWS:
        ax.text(label_x, y + row_h / 2, label, fontsize=BODY,
                fontweight="bold", color=DEEP_NAVY, ha="left", va="center")
        w = bar_max_w * value / vmax
        box(ax, (bar_x0, y), w, row_h, fill, rounding=0.006)
        if w > 0.25:
            ax.text(bar_x0 + w - 0.015, y + row_h / 2, value_text,
                    fontsize=BODY, fontweight="bold", color=txt,
                    ha="right", va="center", zorder=4)
        else:   # bar too short to hold its label: put it beside the bar
            ax.text(bar_x0 + w + 0.015, y + row_h / 2, value_text,
                    fontsize=BODY, fontweight="bold", color=DEEP_NAVY,
                    ha="left", va="center", zorder=4)
        y -= row_h + gap

    ax.text(0.5, bottom + inch(0.3),
            "A snapshot at original publication, not a current count.",
            fontsize=22, fontstyle="italic", color=OCEAN_TEAL,
            ha="center", va="center")
    save_slide(fig, out("09_training_gap.png"))


# ===========================================================================
# 3. Excel Had a Ladder. AI Training Has Topics.
# ===========================================================================
def make_learning_path():
    fig, ax = framed_slide("Excel Had a Ladder. AI Training Has Topics.",
                           "Clear progression vs. disconnected content",
                           FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM

    # Left: Excel as a staircase, equal steps rising left to right.
    ax.text(0.25, top - inch(0.3), "Excel", fontsize=28, fontweight="bold",
            color=DEEP_NAVY, ha="center", va="center")
    steps = [
        ("Beginner", SOFT_SAGE, DEEP_NAVY),
        ("Intermediate", SEA_GREEN, WHITE),
        ("Advanced", OCEAN_TEAL, WHITE),
        ("Expert", DEEP_NAVY, WHITE),
    ]
    s_left, s_w, s_shift = 0.03, 0.26, 0.06
    step_h = inch(0.72)
    base = bottom + inch(0.25)
    for i, (label, fill, txt) in enumerate(steps):
        x = s_left + i * s_shift
        y = base + i * (step_h + inch(0.12))
        box(ax, (x, y), s_w, step_h, fill)
        ax.text(x + s_w / 2, y + step_h / 2, label,
                fontsize=BODY, fontweight="bold", color=txt,
                ha="center", va="center", zorder=4)

    # Right: AI training as one box of loose, unconnected topics.
    ax.text(0.75, top - inch(0.3), "AI training today", fontsize=28,
            fontweight="bold", color=DEEP_NAVY, ha="center", va="center")
    r_x, r_w = 0.53, 0.44
    r_top = top - inch(0.75)
    r_h = r_top - base
    box(ax, (r_x, base), r_w, r_h, LIGHT_TEAL)
    topics = ['"What is ChatGPT?"', '"Write better prompts"',
              '"Build an app"']
    for i, t in enumerate(topics):
        ty = base + r_h * (0.78 - i * 0.28)
        tx = r_x + r_w * (0.38 + 0.12 * (i % 2))
        ax.text(tx, ty, t, fontsize=BODY, fontstyle="italic",
                color=DEEP_NAVY, ha="center", va="center", zorder=4)

    save_slide(fig, out("09_learning_path.png"))


if __name__ == "__main__":
    make_hero()
    make_training_gap()
    make_learning_path()
    print("Article 09 visuals generated.")
