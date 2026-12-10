"""Generate branded visuals for Article 48 -- A Year of AI in Accounting:
What We Learned, What We Unlearned, and What Comes Next (2026 in review).

Run from anywhere:
    python generate_visuals.py

Article visuals (./visuals/) are built at true slide size (13.333 x 7.5 in)
with scripts/slide_kit.py, so the point size set here is the point size when
the image is dropped on a PowerPoint slide: 24pt body, 26pt+ headings, nothing
under 22pt. Each drawing function is written once and used twice: framed
(header bar + footer) for the article, and header-less (./visuals/slides/) as
an optional slide variant. Two square social cards are exported at exactly
1080 x 1080 px; they are a separate format and not size-checked.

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
    FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP, SLIDE_TARGET_PT,
    blank_slide, framed_slide, save_slide)

DEEP_NAVY     = "#002639"
MIDNIGHT_TEAL = "#003144"
BRIGHT_TEAL   = "#3ABFB9"
GOLDEN_YELLOW = "#FFD75E"
WARM_GLOW     = "#F5D384"
OCEAN_TEAL    = "#005F6F"
SOFT_SAGE     = "#91BE8E"
SEA_GREEN     = "#2BA19A"
WHITE         = "#FFFFFF"
ALERT_RED     = "#E05252"
ALERT_ORANGE  = "#E07D3B"

LIGHT_GRAY = "#F5F5F5"
TEAL_TINT = "#EDF5F5"

plt.rcParams["font.family"] = "sans-serif"

FOOTER = "PythonMuse LLC  |  www.pythonmuse.com"
OUT = Path(__file__).parent / "visuals"
SLIDES_OUT = OUT / "slides"

HEAD_PT = 28      # card headings and focal words
BODY_PT = SLIDE_TARGET_PT
BOX_PAD = 0.002
NL = "\n"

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
    save_slide(fig, str(path))


# ---------------------------------------------------------------------------
# Shared drawing helpers (all coordinates are 0-1 figure fractions)
# ---------------------------------------------------------------------------
def box(ax, x, y, w, h, fill, zorder=2, rounding=0.02):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad={BOX_PAD},rounding_size={rounding}",
        facecolor=fill, edgecolor="none", zorder=zorder))


def arrow(ax, start, end, color=SEA_GREEN):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=6,
                                mutation_scale=40, shrinkA=0, shrinkB=0),
                zorder=5)


def label(ax, x, y, s, bounds, size=BODY_PT, color=DEEP_NAVY, weight="normal",
          ha="center", va="center", **kw):
    t = ax.text(x, y, s, fontsize=size, color=color, fontweight=weight,
                ha=ha, va=va, zorder=4, **kw)
    return fit(t, *bounds)


def band(ax, text, y, h, fill=DEEP_NAVY, color=WARM_GLOW, size=HEAD_PT):
    box(ax, 0.03, y, 0.94, h, fill)
    label(ax, 0.5, y + h / 2, text, (0.03, 0.97, y, y + h), size=size,
          color=color, weight="bold")


def split_area(top, bottom, band_frac=0.16, gap=0.03):
    """(band_y, band_h, content_y, content_h) with a takeaway band at the
    bottom of the content area."""
    band_h = (top - bottom) * band_frac
    cy = bottom + band_h + gap
    return bottom, band_h, cy, top - cy


def make_pair(draw, name, title, subtitle):
    """Article version (framed) and slide version (header-less)."""
    fig, ax = framed_slide(title, subtitle, FOOTER)
    draw(ax, FRAME_CONTENT_TOP, FRAME_CONTENT_BOTTOM)
    save(fig, OUT / f"48_{name}.png")
    fig, ax = blank_slide()
    draw(ax, SLIDE_TOP, SLIDE_BOTTOM)
    save(fig, SLIDES_OUT / f"48_{name}_slide.png")


# ---------------------------------------------------------------------------
# 1. Hero: from answering to doing
# ---------------------------------------------------------------------------
STAGES = [
    ("Chat", "Answers" + NL + "questions", TEAL_TINT, OCEAN_TEAL, DEEP_NAVY),
    ("Agents", "Use tools," + NL + "take steps", BRIGHT_TEAL, DEEP_NAVY,
     DEEP_NAVY),
    ("Governed" + NL + "workflows", "Tested, reviewed," + NL + "owned",
     GOLDEN_YELLOW, DEEP_NAVY, DEEP_NAVY),
]


def draw_hero(ax, top, bottom):
    by, bh, cy, ch = split_area(top, bottom)
    agap = 0.07
    w = (0.94 - 2 * agap) / 3
    for i, (name, body, fill, head_col, body_col) in enumerate(STAGES):
        x = 0.03 + i * (w + agap)
        box(ax, x, cy, w, ch, fill)
        bounds = (x, x + w, cy, cy + ch)
        label(ax, x + w / 2, cy + ch * 0.70, name, bounds, size=32,
              color=head_col, weight="bold", linespacing=1.05)
        label(ax, x + w / 2, cy + ch * 0.28, body, bounds, color=body_col,
              linespacing=1.2)
        if i < 2:
            arrow(ax, (x + w + 0.012, cy + ch / 2),
                  (x + w + agap - 0.012, cy + ch / 2))
    band(ax, "The model got smarter. The environment got us there.", by, bh,
         size=26)


# ---------------------------------------------------------------------------
# 2. The year map: six building blocks, each with a one-line takeaway
#    (no article numbers -- articles are referenced by title only)
# ---------------------------------------------------------------------------
THEMES = [
    ("Skills and agents", "AI beyond the" + NL + "chat window"),
    ("Reproducibility", "AI builds it." + NL + "Scripts run it."),
    ("Governance", "Controls and" + NL + "human review"),
    ("Models and MCP", "Right model," + NL + "right access"),
    ("Data security", "Guard the inputs," + NL + "trace the data"),
    ("Team-ready", "From my tool" + NL + "to our process"),
]


def draw_year_map(ax, top, bottom):
    by, bh, cy, ch = split_area(top, bottom)
    gx, gy = 0.02, 0.03
    w = (0.94 - 2 * gx) / 3
    h = (ch - gy) / 2
    for k, (name, takeaway) in enumerate(THEMES):
        row, col = divmod(k, 3)
        x = 0.03 + col * (w + gx)
        y = cy + ch - (row + 1) * h - row * gy
        fill = DEEP_NAVY if (row + col) % 2 == 0 else TEAL_TINT
        head = WHITE if fill == DEEP_NAVY else DEEP_NAVY
        sub = WARM_GLOW if fill == DEEP_NAVY else OCEAN_TEAL
        box(ax, x, y, w, h, fill)
        bounds = (x, x + w, y, y + h)
        label(ax, x + w / 2, y + h * 0.64, name, bounds, size=HEAD_PT,
              color=head, weight="bold")
        label(ax, x + w / 2, y + h * 0.30, takeaway, bounds, color=sub)
    band(ax, "One foundation. Six building blocks.", by, bh,
         fill=GOLDEN_YELLOW, color=DEEP_NAVY)


# ---------------------------------------------------------------------------
# 3. What we unlearned: four myths, four lessons
# ---------------------------------------------------------------------------
MYTHS = [
    ("A bigger model fixes it", "Consequence sets the controls"),
    ("The prompt is the control", "The design enforces the rules"),
    ("It works for me", "The team needs a front door"),
    ("AI built it, so AI runs it", "AI builds. Tested scripts run."),
]


def draw_unlearned(ax, top, bottom):
    head_h = 0.075
    label(ax, 0.045, top - head_h / 2, "WE USED TO THINK",
          (0.0, 0.44, top - head_h, top), size=26, color=OCEAN_TEAL,
          weight="bold", ha="left")
    label(ax, 0.485, top - head_h / 2, "WE LEARNED",
          (0.44, 1.0, top - head_h, top), size=26, color=OCEAN_TEAL,
          weight="bold", ha="left")
    gap = 0.018
    rows_top = top - head_h - 0.01
    h = (rows_top - bottom - 3 * gap) / 4
    for k, (myth, lesson) in enumerate(MYTHS):
        y = rows_top - (k + 1) * h - k * gap
        box(ax, 0.03, y, 0.38, h, LIGHT_GRAY)
        label(ax, 0.045, y + h / 2, myth, (0.03, 0.41, y, y + h),
              color=DEEP_NAVY, style="italic", ha="left")
        arrow(ax, (0.418, y + h / 2), (0.462, y + h / 2))
        biggest = k == len(MYTHS) - 1
        box(ax, 0.47, y, 0.50, h, GOLDEN_YELLOW if biggest else DEEP_NAVY)
        label(ax, 0.485, y + h / 2, lesson, (0.47, 0.97, y, y + h),
              color=DEEP_NAVY if biggest else WHITE, weight="bold", ha="left")


# ---------------------------------------------------------------------------
# 4. The productivity dividend: you decide the split
# ---------------------------------------------------------------------------
def draw_productivity_dividend(ax, top, bottom):
    by, bh, cy, ch = split_area(top, bottom)
    src_h = ch * 0.26
    src_y = cy + ch - src_h
    box(ax, 0.25, src_y, 0.50, src_h, MIDNIGHT_TEAL)
    label(ax, 0.5, src_y + src_h / 2, "The time AI gives back",
          (0.25, 0.75, src_y, src_y + src_h), size=HEAD_PT, color=WHITE,
          weight="bold")
    card_h = ch * 0.52
    cards = [
        (0.03, TEAL_TINT, OCEAN_TEAL, "Reinvest in the work",
         "Analysis, judgment," + NL + "advice"),
        (0.52, BRIGHT_TEAL, DEEP_NAVY, "Reinvest in people",
         "Family, community," + NL + "connection"),
    ]
    w = 0.45
    for x, fill, head_col, head, body in cards:
        box(ax, x, cy, w, card_h, fill)
        bounds = (x, x + w, cy, cy + card_h)
        label(ax, x + w / 2, cy + card_h * 0.72, head, bounds, size=HEAD_PT,
              color=head_col, weight="bold")
        label(ax, x + w / 2, cy + card_h * 0.32, body, bounds,
              color=DEEP_NAVY, linespacing=1.2)
        arrow(ax, (0.5 + (x + w / 2 - 0.5) * 0.35, src_y - 0.01),
              (x + w / 2, cy + card_h + 0.012))
    band(ax, "You decide the split.", by, bh, fill=GOLDEN_YELLOW,
         color=DEEP_NAVY)


# ---------------------------------------------------------------------------
# 5. 2027 outlook: three developments, one governance question each
# ---------------------------------------------------------------------------
OUTLOOK = [
    ("Agentic" + NL + "workforce", "Who onboards and" + NL + "supervises the"
     + NL + "digital workers?"),
    ("Physical AI", "How do we value," + NL + "measure, and" + NL
     + "control it?"),
    ("Orchestration", "Who sets the" + NL + "permissions and" + NL
     + "watches activity?"),
]


def draw_2027_outlook(ax, top, bottom):
    by, bh, cy, ch = split_area(top, bottom)
    gap = 0.02
    w = (0.94 - 2 * gap) / 3
    head_h = ch * 0.34
    for i, (name, q) in enumerate(OUTLOOK):
        x = 0.03 + i * (w + gap)
        box(ax, x, cy, w, ch, TEAL_TINT)
        box(ax, x, cy + ch - head_h, w, head_h, DEEP_NAVY, zorder=3)
        label(ax, x + w / 2, cy + ch - head_h / 2, name,
              (x, x + w, cy + ch - head_h, cy + ch), size=HEAD_PT,
              color=WHITE, weight="bold", linespacing=1.05)
        label(ax, x + w / 2, cy + (ch - head_h) / 2, q,
              (x, x + w, cy, cy + ch - head_h), color=DEEP_NAVY,
              linespacing=1.2)
    band(ax, "New tools. Familiar governance questions.", by, bh,
         fill=GOLDEN_YELLOW, color=DEEP_NAVY)


# ---------------------------------------------------------------------------
# Social cards (1080 x 1080): a separate format, not size-checked
# ---------------------------------------------------------------------------
def social_footer(fig, y, size=20):
    fig.text(0.5, y, FOOTER, fontsize=size, color=OCEAN_TEAL, ha="center",
             va="center", alpha=0.80)


def blank_axes(figsize):
    fig, ax = plt.subplots(figsize=figsize, facecolor=WHITE)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.set_position([0, 0, 1, 1])
    return fig, ax


def save_square(fig, name, inches=13):
    """Exact 1080 x 1080 px, so no tight bbox (it would trim)."""
    check_fits(fig)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, dpi=1080 / inches, facecolor=fig.get_facecolor())
    plt.close(fig)


def quote_card(name, lines, sub, quote_pt=60):
    fig, ax = blank_axes((13, 13))
    box(ax, 0.05, 0.110, 0.90, 0.840, DEEP_NAVY, rounding=0.03)
    ax.text(0.130, 0.835, "“", fontsize=170, color=GOLDEN_YELLOW,
            ha="center", va="center", fontweight="bold", zorder=4)
    label(ax, 0.5, 0.560, lines, (0.05, 0.95, 0.30, 0.80), size=quote_pt,
          color=WHITE, weight="bold", linespacing=1.2)
    label(ax, 0.5, 0.215, sub, (0.05, 0.95, 0.12, 0.31), size=30,
          color=WARM_GLOW, style="italic", linespacing=1.3)
    social_footer(fig, y=0.060)
    save_square(fig, name)


def make_social_square():
    quote_card("48_social_square.png",
               "AI gives us a" + NL + "productivity dividend." + NL
               + "We get to decide" + NL + "whether we spend" + NL
               + "all of it on more" + NL + "productivity.",
               "A Year of AI in Accounting" + NL + "2026 in review",
               quote_pt=54)


def make_social_stay_curious():
    quote_card("48_social_stay_curious.png",
               "Stay curious." + NL + "Keep experimenting." + NL
               + "Enjoy the time" + NL + "you get back.",
               "See you in 2027.", quote_pt=62)


if __name__ == "__main__":
    make_pair(draw_hero, "hero", "When AI Went From Answering to Doing",
              "2026: from the chat window to governed workflows")
    make_pair(draw_year_map, "year_map", "2026 at a Glance",
              "Six themes that shaped the year")
    make_pair(draw_unlearned, "unlearned", "What We Unlearned",
              "Four comfortable beliefs we let go of, and the biggest one last")
    make_pair(draw_productivity_dividend, "productivity_dividend",
              "The Productivity Dividend",
              "Not all of it has to go back into more work")
    make_pair(draw_2027_outlook, "2027_outlook", "Looking Ahead: 2027",
              "Three developments, one governance question each")
    make_social_square()
    make_social_stay_curious()
    print("Generated 5 article visuals, 5 slide variants, and 2 social cards "
          "for Article 48.")
