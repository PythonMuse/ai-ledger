"""
Generate visuals for "Getting the Right Tools Installed".

All visuals are built at true 16:9 slide size with scripts/slide_kit.py, so the
point size in the code is the point size on a projected slide (24pt body text,
never below 22pt). save_slide() refuses to write a visual that breaks that rule.

Visual 01: A Safe Starting Architecture
  Data sources -> your computer -> outputs, inside the organization boundary.
  The one thing that leaves is a prompt to the company-approved AI plan.

Visual 02: What IT Imagines vs. What Happens
  Two-column contrast of IT fears with what finance teams actually do.

Visual 03: Who Maintains These Tools?
  Answers IT's first question with verifiable facts (no adoption percentages).

Visual 04: IT Approval Checklist
  Five things to prepare before requesting tool access.

Run from anywhere:  python generate_visuals.py
Saved to articles/03-getting-the-right-tools-installed/visuals/
"""

import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "scripts"))
from slide_kit import (  # noqa: E402
    FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP, SLIDE_H_IN, SLIDE_TARGET_PT, SLIDE_W_IN,
    framed_slide, save_slide)

# -- PythonMuse brand colors (root SKILL.md) ---------------------------------
DEEP_NAVY     = "#002639"
BRIGHT_TEAL   = "#3ABFB9"
GOLDEN_YELLOW = "#FFD75E"
WARM_GLOW     = "#F5D384"
OCEAN_TEAL    = "#005F6F"
SEA_GREEN     = "#2BA19A"
WHITE         = "#FFFFFF"
ALERT_RED     = "#E05252"
LIGHT_TEAL    = "#EDF5F5"   # card bodies and row backgrounds
GRAY_LINE     = "#9AA5AB"   # dashed boundary line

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


def card(ax, x, y, w, h, header, header_fill, header_text, body_lines,
         header_h=inch(0.62)):
    """Header band + light body with centred lines. No outlines."""
    box(ax, (x, y), w, h, LIGHT_TEAL)
    box(ax, (x, y + h - header_h), w, header_h, header_fill, zorder=3)
    ax.text(x + w / 2, y + h - header_h / 2, header, fontsize=BODY,
            fontweight="bold", color=header_text, ha="center", va="center",
            zorder=4)
    ax.text(x + w / 2, y + (h - header_h) / 2, "\n".join(body_lines),
            fontsize=BODY, color=DEEP_NAVY, ha="center", va="center",
            linespacing=1.45, zorder=4)


# ===========================================================================
# 1. A Safe Starting Architecture
# ===========================================================================
def make_safe_architecture():
    fig, ax = framed_slide("A Safe Starting Architecture",
                           "Prompts leave only for the AI plan IT approved.",
                           FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM

    # Approved AI plan: the single focal point, outside the boundary.
    plan_h = inch(0.62)
    plan_w = 0.46
    plan_y = bottom + 0.015
    box(ax, (0.5 - plan_w / 2, plan_y), plan_w, plan_h, GOLDEN_YELLOW)
    ax.text(0.5, plan_y + plan_h / 2, "Company-approved AI plan",
            fontsize=BODY, fontweight="bold", color=DEEP_NAVY,
            ha="center", va="center", zorder=4)

    # Organization boundary (dashed).
    b_left, b_right = 0.035, 0.965
    b_bottom = plan_y + plan_h + inch(0.55)
    b_top = top - 0.01
    ax.add_patch(Rectangle((b_left, b_bottom), b_right - b_left,
                           b_top - b_bottom, facecolor="none",
                           edgecolor=GRAY_LINE, linewidth=2.5,
                           linestyle="--", zorder=1))
    ax.text(b_left + 0.015, b_top - inch(0.08), "Your organization",
            fontsize=22, fontstyle="italic", color=OCEAN_TEAL,
            ha="left", va="top", zorder=4)

    # Three cards in a left-to-right flow.
    cards = [
        ("Data Sources", OCEAN_TEAL, WHITE,
         ["ERP exports", "Excel files", "Databases"]),
        ("Your Computer", SEA_GREEN, WHITE,
         ["VS Code", "Python scripts", "AI co-pilot"]),
        ("Outputs", BRIGHT_TEAL, DEEP_NAVY,
         ["Reports", "Reconciliations", "Workpapers"]),
    ]
    c_top = b_top - inch(0.55)
    c_bottom = b_bottom + inch(0.2)
    gap = 0.065
    c_w = ((b_right - b_left - 0.06) - 2 * gap) / 3
    x = b_left + 0.03
    xs = []
    for header, fill, txt, lines in cards:
        card(ax, x, c_bottom, c_w, c_top - c_bottom, header, fill, txt, lines)
        xs.append(x)
        x += c_w + gap
    mid_y = c_bottom + (c_top - c_bottom - inch(0.62)) / 2
    for i in range(2):
        arrow(ax, (xs[i] + c_w + 0.008, mid_y), (xs[i + 1] - 0.008, mid_y))

    # The only path out: AI co-pilot -> approved plan.
    arrow(ax, (0.5, c_bottom - 0.005), (0.5, plan_y + plan_h + 0.01),
          color=OCEAN_TEAL)

    save_slide(fig, out("03_safe_architecture.png"))


# ===========================================================================
# 2. What IT Imagines vs. What Happens
# ===========================================================================
def make_it_vs_reality():
    fig, ax = framed_slide("What IT Imagines vs. What Happens",
                           "The tools are practical. The work is familiar.",
                           FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM
    rows = [
        ("Hacker movie screens", "A reconciliation script"),
        ("Data flying to the cloud", "Sample data, approved plan"),
        ("AI replacing core systems", "Automating spreadsheet tasks"),
        ("An agent running wild", "It asks before it acts"),
    ]
    left_x, mid_gap, right_end = 0.04, 0.02, 0.96
    col_w = (right_end - left_x - mid_gap) / 2
    right_x = left_x + col_w + mid_gap
    hdr_h = inch(0.62)
    hdr_y = top - 0.01 - hdr_h
    box(ax, (left_x, hdr_y), col_w, hdr_h, ALERT_RED)
    box(ax, (right_x, hdr_y), col_w, hdr_h, OCEAN_TEAL)
    for x, label in ((left_x, "What IT imagines"), (right_x, "What actually happens")):
        ax.text(x + col_w / 2, hdr_y + hdr_h / 2, label, fontsize=BODY,
                fontweight="bold", color=WHITE, ha="center", va="center",
                zorder=4)

    rows_top = hdr_y - 0.025
    rows_bottom = bottom + 0.02
    gap = 0.018
    n = len(rows)
    row_h = (rows_top - rows_bottom - gap * (n - 1)) / n
    for i, (left, right) in enumerate(rows):
        y = rows_top - (i + 1) * row_h - i * gap
        box(ax, (left_x, y), col_w, row_h, LIGHT_TEAL)
        box(ax, (right_x, y), col_w, row_h, LIGHT_TEAL)
        ax.text(left_x + col_w / 2, y + row_h / 2, left, fontsize=BODY,
                color=DEEP_NAVY, ha="center", va="center", zorder=4)
        ax.text(right_x + col_w / 2, y + row_h / 2, right, fontsize=BODY,
                color=DEEP_NAVY, ha="center", va="center", zorder=4)

    save_slide(fig, out("03_it_thinks_vs_reality.png"))


# ===========================================================================
# 3. Who Maintains These Tools?
#    Verifiable facts only: who maintains each tool, and how it is obtained.
# ===========================================================================
def make_who_maintains():
    fig, ax = framed_slide("Who Maintains These Tools?",
                           "The first question IT asks, answered.",
                           FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM

    # Takeaway band: Deep Navy with Warm Glow text (the card row holds no yellow).
    bar_h = inch(0.75)
    box(ax, (0.04, bottom + 0.01), 0.92, bar_h, DEEP_NAVY)
    ax.text(0.5, bottom + 0.01 + bar_h / 2,
            "Well known does not mean pre-approved.", fontsize=28,
            fontweight="bold", color=WARM_GLOW, ha="center", va="center",
            zorder=4)

    tools = [
        ("VS Code", ["Microsoft", "Free editor"]),
        ("Python", ["Python Software", "Foundation", "Open source"]),
        ("Git", ["Open-source", "community", "Since 2005"]),
        ("AI co-pilot", ["Vendor, under", "your company's", "agreement"]),
    ]
    fills = [OCEAN_TEAL, SEA_GREEN, OCEAN_TEAL, SEA_GREEN]
    c_top = top - 0.015
    c_bottom = bottom + 0.01 + bar_h + 0.05
    gap = 0.02
    c_w = (0.92 - 3 * gap) / 4
    x = 0.04
    for (name, lines), fill in zip(tools, fills):
        card(ax, x, c_bottom, c_w, c_top - c_bottom, name, fill, WHITE, lines)
        x += c_w + gap

    save_slide(fig, out("03_who_maintains.png"))


# ===========================================================================
# 4. IT Approval Checklist
# ===========================================================================
def make_checklist():
    fig, ax = framed_slide("IT Approval Checklist",
                           "What to prepare before you request tool access.",
                           FOOTER)
    top, bottom = FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM
    items = [
        "Each tool comes from a known maintainer",
        "AI runs on a company-approved plan",
        "You know what the co-pilot can access",
        "Permission prompts stay on",
        "You start with sample data",
    ]
    rows_top = top - 0.015
    rows_bottom = bottom + 0.015
    gap = 0.014
    n = len(items)
    row_h = (rows_top - rows_bottom - gap * (n - 1)) / n
    for i, item in enumerate(items):
        y = rows_top - (i + 1) * row_h - i * gap
        box(ax, (0.04, y), 0.92, row_h, LIGHT_TEAL)
        cx, cy = 0.085, y + row_h / 2
        # Axes are 0-1 on a 16:9 canvas, so scale x to draw a true circle.
        d = row_h * 0.62
        ax.add_patch(Ellipse((cx, cy), d * SLIDE_H_IN / SLIDE_W_IN, d,
                             color=OCEAN_TEAL, zorder=4))
        ax.text(cx, cy, "✓", fontsize=BODY, fontweight="bold",
                color=WHITE, ha="center", va="center", zorder=5)
        ax.text(0.13, cy, item, fontsize=BODY, color=DEEP_NAVY,
                ha="left", va="center", zorder=4)

    save_slide(fig, out("03_it_approval_checklist.png"))


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    make_safe_architecture()
    make_it_vs_reality()
    make_who_maintains()
    make_checklist()
    print(f"[OK] 4 visuals -> {OUT_DIR}")
