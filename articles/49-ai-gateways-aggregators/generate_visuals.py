"""Generate branded visuals for Article 49 -- One Gateway, Many AI Models.
But Why?

Run from anywhere:
    python generate_visuals.py

Produces, in ./visuals/:
  - six article visuals (49_hero, 49_staffing_models, 49_data_flow,
    49_cost_per_task, 49_silent_fallback, 49_ai_marketplace)
  - three social cards (49_social_square, 49_vendor_questions_social_1,
    49_vendor_questions_social_2), the last two a two-part carousel
and, in ./visuals/slides/, a header-less slide version of the marketplace
infographic, which is meant to be reused in decks and later articles.

SIZE RULE (see .claude/skills/pythonmuse-slide-visuals/SKILL.md): article
visuals are built at true slide size, 13.333 x 7.5 in (16:9), so the point
sizes below are the point sizes seen when the PNG is dropped onto a PowerPoint
slide. Body text is 24pt, nothing is under 22pt, and scripts/slide_kit.py
refuses to save an image that breaks that.

REUSE: draw_marketplace(ax, top, bottom, highlight=...) is the reusable
"Evolving AI Marketplace" infographic. Pass a different card key (for example
highlight="local") to spotlight another part of the ecosystem in a later
article. Keys are listed in MARKETPLACE below.
"""

import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from slide_kit import (  # noqa: E402
    FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP, SLIDE_H_IN, SLIDE_TARGET_PT,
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

LIGHT_TEAL       = "#EDF5F5"   # row backgrounds, panels
LIGHT_TEAL_SOLID = "#A8E0DD"   # palette "Light Teal"

plt.rcParams["font.family"] = "sans-serif"

FOOTER = "PythonMuse LLC  |  www.pythonmuse.com"
BODY = SLIDE_TARGET_PT          # 24pt
SMALL = 22                      # hard floor, used sparingly

# FancyBboxPatch inflates each box by `pad` on every side. Keep it small so the
# computed gaps survive and connector arrows stay visible.
BOX_PAD = 0.004


def out(*parts):
    return os.path.join(HERE, "visuals", *parts)


def inch(v):
    """Inches of slide height -> fraction of figure height."""
    return v / SLIDE_H_IN


def box(ax, xy, w, h, fill, zorder=2, rounding=0.012):
    ax.add_patch(FancyBboxPatch(
        xy, w, h, boxstyle=f"round,pad={BOX_PAD},rounding_size={rounding}",
        facecolor=fill, edgecolor="none", linewidth=0, zorder=zorder))


def arrow(ax, start, end, color=OCEAN_TEAL, width=4.5, scale=30, zorder=5):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=width,
                                mutation_scale=scale, shrinkA=0, shrinkB=0),
                zorder=zorder)


def label(ax, x, y, text, size=BODY, color=DEEP_NAVY, weight="bold",
          ha="center", style="normal"):
    ax.text(x, y, text, fontsize=size, fontweight=weight, color=color,
            ha=ha, va="center", linespacing=1.15, style=style, zorder=6)


def takeaway_bar(ax, text, y, h, size=28, fill=GOLDEN_YELLOW):
    """Golden Yellow bar by default; Deep Navy with Warm Glow text when the
    visual already has its one yellow focal point elsewhere."""
    box(ax, (0.04, y), 0.92, h, fill)
    color = DEEP_NAVY if fill == GOLDEN_YELLOW else WARM_GLOW
    label(ax, 0.5, y + h / 2, text, size=size, color=color)


# ===========================================================================
# 1. Hero -- one gateway, many models, but why?
# ===========================================================================
HERO_MODELS = ["Fast, low-cost model", "Reasoning model", "Coding model",
               "Private or local model"]


def make_hero():
    fig, ax = framed_slide("One Gateway, Many AI Models",
                           "Before the discount, ask the first question.",
                           FOOTER)
    bottom, top = FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP
    bar_h = 0.12
    takeaway_bar(ax, "But why? Start with the business need.",
                 bottom + 0.01, bar_h, size=30, fill=DEEP_NAVY)

    zone_bot, zone_top = bottom + bar_h + 0.06, top - 0.02
    mid = (zone_bot + zone_top) / 2

    # Your team -> gateway
    box(ax, (0.04, mid - 0.11), 0.19, 0.22, MIDNIGHT_TEAL)
    label(ax, 0.135, mid, "Your\nteam", size=30, color=WHITE)
    box(ax, (0.30, mid - 0.15), 0.22, 0.30, GOLDEN_YELLOW)
    label(ax, 0.41, mid, "One\ngateway", size=32, color=DEEP_NAVY)
    arrow(ax, (0.238, mid), (0.292, mid), color=SEA_GREEN)

    # Gateway fans out to many models
    n, gap = len(HERO_MODELS), 0.03
    h = ((zone_top - zone_bot) - gap * (n - 1)) / n
    for i, name in enumerate(HERO_MODELS):
        y = zone_top - (i + 1) * h - i * gap
        box(ax, (0.63, y), 0.33, h, LIGHT_TEAL)
        label(ax, 0.795, y + h / 2, name, weight="normal")
        arrow(ax, (0.528, mid), (0.622, y + h / 2), color=OCEAN_TEAL,
              width=3.5, scale=24)
    save_slide(fig, out("49_hero.png"))


# ===========================================================================
# 2. Staffing -- match the task to the model
# ===========================================================================
STAFFING = [
    ("Extract invoice fields", "Smaller, faster model"),
    ("Draft routine emails", "General-purpose model"),
    ("Complex revenue contract", "Reasoning model + review"),
    ("Confidential payroll data", "Approved private model"),
]


def make_staffing():
    fig, ax = framed_slide("Match the Task to the Model",
                           "The same way we staff an accounting department.",
                           FOOTER)
    bottom, top = FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP
    bar_h = 0.11
    takeaway_bar(ax, "If one approved model does the job, stop there.",
                 bottom + 0.01, bar_h)
    rows_bot, rows_top = bottom + bar_h + 0.05, top - 0.01
    n, gap = len(STAFFING), 0.022
    h = ((rows_top - rows_bot) - gap * (n - 1)) / n
    for i, (task, model) in enumerate(STAFFING):
        y = rows_top - (i + 1) * h - i * gap
        box(ax, (0.04, y), 0.42, h, OCEAN_TEAL)
        label(ax, 0.06, y + h / 2, task, color=WHITE, ha="left")
        arrow(ax, (0.468, y + h / 2), (0.522, y + h / 2), color=SEA_GREEN,
              width=4, scale=26)
        box(ax, (0.53, y), 0.43, h, LIGHT_TEAL)
        label(ax, 0.55, y + h / 2, model, weight="normal", ha="left")
    save_slide(fig, out("49_staffing_models.png"))


# ===========================================================================
# 3. Data flow -- direct vs. through an intermediary
# ===========================================================================
def make_data_flow():
    fig, ax = framed_slide("Where Does Your Data Actually Go?",
                           "Picking a model is not picking who processes it.",
                           FOOTER)
    bottom, top = FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP
    bar_h = 0.12
    takeaway_bar(ax, "Ask who processes each request, and where.",
                 bottom + 0.01, bar_h, fill=DEEP_NAVY)

    rows_bot, rows_top = bottom + bar_h + 0.06, top - 0.01
    row_gap = 0.07
    rh = ((rows_top - rows_bot) - row_gap) / 2
    chip_x, chip_w = 0.04, 0.15
    cx, gx, px = 0.225, 0.48, 0.735
    bw = 0.215
    pw = 0.96 - px

    # Row 1: direct
    y1 = rows_top - rh
    box(ax, (chip_x, y1), chip_w, rh, BRIGHT_TEAL)
    label(ax, chip_x + chip_w / 2, y1 + rh / 2, "Direct", color=DEEP_NAVY)
    box(ax, (cx, y1), bw, rh, MIDNIGHT_TEAL)
    label(ax, cx + bw / 2, y1 + rh / 2, "Your\ncompany", color=WHITE)
    box(ax, (px, y1), pw, rh, OCEAN_TEAL)
    label(ax, px + pw / 2, y1 + rh / 2, "Model\nprovider", color=WHITE)
    arrow(ax, (cx + bw + 0.008, y1 + rh / 2), (px - 0.008, y1 + rh / 2),
          color=SEA_GREEN)

    # Row 2: through a gateway or aggregator
    y2 = rows_bot
    box(ax, (chip_x, y2), chip_w, rh, BRIGHT_TEAL)
    label(ax, chip_x + chip_w / 2, y2 + rh / 2, "Via\ngateway",
          color=DEEP_NAVY)
    box(ax, (cx, y2), bw, rh, MIDNIGHT_TEAL)
    label(ax, cx + bw / 2, y2 + rh / 2, "Your\ncompany", color=WHITE)
    box(ax, (gx, y2), bw, rh, GOLDEN_YELLOW)
    label(ax, gx + bw / 2, y2 + rh / 2, "Gateway or\naggregator",
          color=DEEP_NAVY)
    box(ax, (px, y2), pw, rh, OCEAN_TEAL)
    label(ax, px + pw / 2, y2 + rh / 2, "Provider A,\nB, or C?", color=WHITE)
    arrow(ax, (cx + bw + 0.008, y2 + rh / 2), (gx - 0.008, y2 + rh / 2),
          color=SEA_GREEN)
    arrow(ax, (gx + bw + 0.008, y2 + rh / 2), (px - 0.008, y2 + rh / 2),
          color=SEA_GREEN)
    save_slide(fig, out("49_data_flow.png"))


# ===========================================================================
# 4. Cost per validated task
# ===========================================================================
COST_CARDS = [
    ("Cheaper per token", MIDNIGHT_TEAL,
     [("Token price", "Low"), ("Retries", "Frequent"),
      ("Corrections", "Many"), ("Review time", "Long")]),
    ("More capable model", OCEAN_TEAL,
     [("Token price", "Higher"), ("Retries", "Rare"),
      ("Corrections", "Few"), ("Review time", "Short")]),
]


def make_cost_per_task():
    fig, ax = framed_slide("Price per Token Is Not the Whole Bill",
                           "Compare the cost per validated task instead.",
                           FOOTER)
    bottom, top = FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP
    bar_h = 0.11
    takeaway_bar(ax, "Divide the all-in cost by tasks that pass review.",
                 bottom + 0.01, bar_h, size=26)
    card_bot, card_top = bottom + bar_h + 0.05, top - 0.01
    w, gap = 0.445, 0.03
    for c, (head, fill, rows) in enumerate(COST_CARDS):
        x = 0.04 + c * (w + gap)
        head_h = 0.10
        box(ax, (x, card_top - head_h), w, head_h, fill)
        label(ax, x + w / 2, card_top - head_h / 2, head, size=26,
              color=WHITE)
        n, rgap = len(rows), 0.014
        area_top = card_top - head_h - 0.016
        rh = ((area_top - card_bot) - rgap * (n - 1)) / n
        for i, (k, v) in enumerate(rows):
            y = area_top - (i + 1) * rh - i * rgap
            box(ax, (x, y), w, rh, LIGHT_TEAL)
            label(ax, x + 0.02, y + rh / 2, k, weight="normal", ha="left")
            label(ax, x + w - 0.02, y + rh / 2, v, color=OCEAN_TEAL,
                  ha="right")
    save_slide(fig, out("49_cost_per_task.png"))


# ===========================================================================
# 5. Silent fallback
# ===========================================================================
FALLBACK_STEPS = [
    ("Tested and\napproved\nmodel", SOFT_SAGE, DEEP_NAVY),
    ("Model\nunavailable\nat month-end", ALERT_RED, WHITE),
    ("Gateway\nswaps in\nanother", MIDNIGHT_TEAL, WHITE),
    ("Output\ndelivered,\nno error", LIGHT_TEAL_SOLID, DEEP_NAVY),
]


def make_silent_fallback():
    fig, ax = framed_slide("The Silent Fallback",
                           "The process finished. Was it the approved process?",
                           FOOTER)
    bottom, top = FRAME_CONTENT_BOTTOM, FRAME_CONTENT_TOP
    bar_h = 0.14
    takeaway_bar(ax, "Is this still the process we tested and approved?",
                 bottom + 0.01, bar_h, size=28)
    yb, yt = bottom + bar_h + 0.06, top - 0.01
    h = yt - yb
    n, gap = len(FALLBACK_STEPS), 0.034
    w = (0.92 - gap * (n - 1)) / n
    for i, (text, fill, col) in enumerate(FALLBACK_STEPS):
        x = 0.04 + i * (w + gap)
        box(ax, (x, yb), w, h, fill, rounding=0.015)
        label(ax, x + w / 2, yb + h / 2, text, size=BODY, color=col)
        if i < n - 1:
            arrow(ax, (x + w + 0.005, yb + h / 2),
                  (x + w + gap - 0.005, yb + h / 2), color=OCEAN_TEAL,
                  width=4, scale=24)
    save_slide(fig, out("49_silent_fallback.png"))


# ===========================================================================
# 6. The Evolving AI Marketplace -- REUSABLE infographic
# ===========================================================================
# Three layers, top to bottom. Each card: (key, title, descriptor).
# Conceptual PythonMuse framework, not an industry classification;
# categories overlap. The article says so in text beneath the image.
MARKETPLACE = [
    ("Application & orchestration", OCEAN_TEAL, WHITE, [
        ("ai_os", "AI operating\nsystems", "Coordinate agents"),
        ("ai_erp", "AI-native ERP", "Run business processes"),
        ("decision", "Decision\nintelligence", "Support decisions"),
    ]),
    ("Access & deployment", BRIGHT_TEAL, DEEP_NAVY, [
        ("enterprise", "Enterprise AI", "Managed access"),
        ("gateways", "Aggregators &\ngateways", "Multi-model access"),
        ("local", "Local & private\nhosting", "Hosting you control"),
    ]),
    ("Intelligence", MIDNIGHT_TEAL, WHITE, [
        ("frontier", "Frontier models", "Leading-edge capability"),
        ("general", "General-purpose\nmodels", "Broad everyday tasks"),
        ("specialized", "Specialized\nmodels", "Domain or task-specific"),
    ]),
]

GOVERNANCE_ITEMS = ("Privacy · Security · Controls · "
                    "Auditability · Cost · Oversight")


def draw_marketplace(ax, top, bottom, highlight="gateways",
                     tag="Explored in this article", show_desc=False):
    """Draw the three-layer marketplace between `bottom` and `top`.

    highlight: card key to spotlight in Golden Yellow (or None).
    show_desc: draw the one-line descriptor under each title. Off by default;
    titles alone read more calmly, and the article text carries descriptors.
    tag: short note drawn in the layer strip above the highlighted card.
    Governance is a light panel behind every layer plus a Deep Navy band
    along the bottom, so it reads as applying across the whole ecosystem.
    """
    left, right = 0.035, 0.965
    gov_h = 0.065
    # Governance panel behind everything, with its band along the bottom.
    box(ax, (left - 0.012, bottom), (right - left) + 0.024, top - bottom,
        LIGHT_TEAL, zorder=1, rounding=0.015)
    box(ax, (left - 0.012, bottom), (right - left) + 0.024, gov_h, DEEP_NAVY,
        zorder=2, rounding=0.015)
    ax.text(left + 0.008, bottom + gov_h / 2, "GOVERNANCE", fontsize=SMALL,
            fontweight="bold", color=GOLDEN_YELLOW if highlight is None
            else WARM_GLOW, ha="left", va="center", zorder=6)
    ax.text(right - 0.008, bottom + gov_h / 2, GOVERNANCE_ITEMS,
            fontsize=SMALL, color=WHITE, ha="right", va="center", zorder=6)

    layers_bot = bottom + gov_h + 0.012
    strip_h, lgap = 0.045, 0.03
    n_layers = len(MARKETPLACE)
    card_h = ((top - 0.008 - layers_bot) - n_layers * strip_h
              - (n_layers - 1) * lgap) / n_layers
    cgap = 0.035
    card_w = ((right - left) - 2 * cgap) / 3

    y = top - 0.008
    for name, fill, txt, cards in MARKETPLACE:
        strip_y = y - strip_h
        ax.text(left, strip_y + strip_h * 0.6, name, fontsize=SMALL,
                fontweight="bold", color=OCEAN_TEAL, ha="left", va="center",
                zorder=6)
        card_y = strip_y - card_h
        for c, (key, title, desc) in enumerate(cards):
            x = left + c * (card_w + cgap)
            hot = key == highlight
            box(ax, (x, card_y), card_w, card_h,
                GOLDEN_YELLOW if hot else fill, zorder=3)
            col = DEEP_NAVY if hot else txt
            desc_y = card_y + inch(0.25)
            title_y = ((card_y + card_h + desc_y + inch(0.17)) / 2
                       if show_desc else card_y + card_h / 2)
            ax.text(x + card_w / 2, title_y, title, fontsize=BODY,
                    fontweight="bold", color=col, ha="center", va="center",
                    linespacing=1.05, zorder=6)
            if show_desc:
                ax.text(x + card_w / 2, desc_y, desc,
                        fontsize=SMALL, color=col, ha="center", va="center",
                        zorder=6)
            if hot and tag:
                ax.text(x + card_w / 2, strip_y + strip_h * 0.6,
                        tag + "  ▼", fontsize=SMALL, fontweight="bold",
                        style="italic", color=OCEAN_TEAL, ha="center",
                        va="center", zorder=6)
        y = card_y - lgap


def make_marketplace():
    # Slightly shorter header (still 34pt / 24pt) to give nine cards room.
    header_h = 0.15
    fig, ax = framed_slide("The Evolving AI Marketplace",
                           "What are we actually buying?", FOOTER,
                           header_h=header_h)
    draw_marketplace(ax, 1 - header_h - 0.015, FRAME_CONTENT_BOTTOM + 0.005)
    save_slide(fig, out("49_ai_marketplace.png"))


def make_marketplace_slide():
    fig, ax = blank_slide()
    draw_marketplace(ax, 0.96, 0.04)
    save_slide(fig, out("slides", "49_ai_marketplace_slide.png"))


# ===========================================================================
# Social cards (not slides; separate square format)
# ===========================================================================
def blank_axes(figsize):
    fig, ax = plt.subplots(figsize=figsize, facecolor=WHITE)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.set_position([0, 0, 1, 1])
    return fig, ax


def social_header(fig, title, subtitle, header_h=0.235):
    fig.patches.append(FancyBboxPatch(
        (0, 1 - header_h), 1, header_h, boxstyle="square,pad=0",
        transform=fig.transFigure, facecolor=DEEP_NAVY, edgecolor="none",
        zorder=0))
    fig.text(0.05, 1 - 0.045, title, fontsize=50, fontweight="bold",
             color=WHITE, va="top", ha="left", linespacing=1.1)
    fig.text(0.05, 1 - header_h + 0.035, subtitle, fontsize=26,
             color=WARM_GLOW, va="center", ha="left")


def social_footer(fig, y=0.030, size=20):
    fig.text(0.5, y, FOOTER, fontsize=size, color=OCEAN_TEAL,
             ha="center", va="center", alpha=0.80)


def social_save(fig, name):
    os.makedirs(out(), exist_ok=True)
    fig.savefig(out(name), dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)


def make_social_square():
    fig, ax = blank_axes((13, 13))
    social_header(fig, "Cheaper Tokens?\nAsk Three Things.",
                  "In this order. The wallet comes out last.")
    steps = [("1", "Start with why.", MIDNIGHT_TEAL),
             ("2", "Ask where your data goes.", OCEAN_TEAL),
             ("3", "Then reach for your wallet.", SEA_GREEN)]
    top, h, gap = 0.725, 0.150, 0.028
    for i, (num, text, fill) in enumerate(steps):
        y = top - (i + 1) * h - i * gap
        box(ax, (0.06, y), 0.88, h, fill, rounding=0.02)
        ax.text(0.125, y + h / 2, num, fontsize=60, fontweight="bold",
                color=GOLDEN_YELLOW, ha="center", va="center", zorder=6)
        ax.text(0.20, y + h / 2, text, fontsize=38, fontweight="bold",
                color=WHITE, ha="left", va="center", zorder=6)
    box(ax, (0.06, 0.075), 0.88, 0.105, GOLDEN_YELLOW, rounding=0.02)
    ax.text(0.5, 0.1275, "One Gateway, Many AI Models. But Why?",
            fontsize=32, fontweight="bold", color=DEEP_NAVY, ha="center",
            va="center", zorder=6)
    social_footer(fig)
    social_save(fig, "49_social_square.png")


VENDOR_QUESTIONS = [
    ("Business purpose", "Why do we need multiple models?"),
    ("Pricing", "How is the price achieved? Extra fees?"),
    ("Authenticity", "Is it the advertised model, legitimately?"),
    ("Data flow", "Who receives our prompts and files?"),
    ("Confidentiality", "Retention, training, access, residency?"),
    ("Routing", "Can we restrict models and providers?"),
    ("Model terms", "Do some models carry different terms?"),
    ("Change control", "Can models be swapped automatically?"),
    ("Security", "What independent assurance covers it?"),
    ("Auditability", "Can we see which model answered?"),
    ("Contracts", "Does it fit our customer obligations?"),
    ("Continuity", "Can we operate if it goes down?"),
    ("Total cost", "What does a validated task cost?"),
]


def make_vendor_questions(part):
    fig, ax = blank_axes((13, 13))
    social_header(fig, "13 Questions for Any\nAI Gateway Vendor",
                  f"Part {part} of 2: ask before you buy.")
    # 13 questions: 7 on the first card, 6 on the second.
    start, stop = (0, 7) if part == 1 else (7, len(VENDOR_QUESTIONS))
    items = VENDOR_QUESTIONS[start:stop]
    top, gap = 0.735, 0.011
    h = (0.735 - 0.150 - 6 * gap) / 7      # same row height on both cards
    for i, (area, q) in enumerate(items):
        y = top - (i + 1) * h - i * gap
        fill = LIGHT_TEAL
        box(ax, (0.05, y), 0.90, h, fill, rounding=0.015)
        box(ax, (0.05, y), 0.085, h, [OCEAN_TEAL, SEA_GREEN][i % 2],
            zorder=3, rounding=0.015)
        ax.text(0.0925, y + h / 2, str(start + i + 1), fontsize=34,
                fontweight="bold", color=WHITE, ha="center", va="center",
                zorder=6)
        ax.text(0.16, y + h * 0.70, area, fontsize=26, fontweight="bold",
                color=OCEAN_TEAL, ha="left", va="center", zorder=6)
        ax.text(0.16, y + h * 0.30, q, fontsize=28, color=DEEP_NAVY,
                ha="left", va="center", zorder=6)
    note = ("Swipe for questions 8 to 13." if part == 1
            else "A good vendor answers all thirteen.")
    box(ax, (0.05, 0.060), 0.90, 0.075, GOLDEN_YELLOW, rounding=0.015)
    ax.text(0.5, 0.0975, note, fontsize=30, fontweight="bold",
            color=DEEP_NAVY, ha="center", va="center", zorder=6)
    social_footer(fig)
    social_save(fig, f"49_vendor_questions_social_{part}.png")


if __name__ == "__main__":
    make_hero()
    make_staffing()
    make_data_flow()
    make_cost_per_task()
    make_silent_fallback()
    make_marketplace()
    print("Generated 6 slide-scale article visuals for Article 49.")
    make_marketplace_slide()
    print("Generated 1 header-less slide visual in visuals/slides/.")
    make_social_square()
    make_vendor_questions(1)
    make_vendor_questions(2)
    print("Generated 3 social cards.")
