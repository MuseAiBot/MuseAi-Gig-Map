#!/usr/bin/env python3
"""Diagram for MuseAiBot/MuseAi-Gig-Map. Labels verified from README.md's
ranked-zones table (Thu Dec 3, 2026, after 11pm EST). Heat 1-5 is a proxy
from verified ticketed events, set times, flight banks and closing times —
there is no live surge feed."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.expanduser("~/workspace/repo-diagrams/work/clone/MuseAi-Gig-Map/images")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1117"; PANEL = "#161b22"; TEXT = "#e6edf3"; MUTED = "#8b949e"
RED = "#f85149"; AMBER = "#d29922"; GREEN = "#3fb950"; BLUE = "#58a6ff"
VIOLET = "#7c5cfc"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG,
    "text.color": TEXT, "axes.edgecolor": MUTED,
    "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": TEXT,
    "font.family": "DejaVu Sans",
})

# (rank, short label, heat, peak, long trip $20+)
zones = [
    (1, "Downtown Miami 11th St — Club Space + E11EVEN", 5, "2-5 AM", True),
    (2, "Hard Rock Stadium — Usher + Chris Brown, 65,000", 5, "11 PM-midnight", True),
    (3, "LIV Nightclub, Fontainebleau — Prospa, $90", 5, "1-4 AM", True),
    (4, "Factory Town, Miami — Diplo b2b BLOND:ISH, $70", 4, "10 PM-6 AM", True),
    (5, "Wynwood, Miami — Sable WhoMadeWho, $83", 3, "11 PM-2 AM", False),
    (6, "South Beach — Queen Volkoder, $30", 3, "11:30 PM-3 AM", False),
    (7, "MIA Airport — 21 arrivals 11 PM-3 AM", 3, "11:15 PM-1 AM", True),
    (8, "FLL Airport — 14 arrivals, dead after 1 AM", 3, "11-11:58 PM", True),
    (9, "Clematis St, West Palm Beach — bar spillover", 2, "11 PM-1 AM", False),
    (10, "ZeyZey / Little River — Rochelle Jordan, $41", 2, "11 PM-1 AM", False),
    (11, "Las Olas Blvd, Fort Lauderdale — DJ to 2 AM", 2, "10 PM-midnight", False),
    (12, "Hialeah Park — III Points Latin Mafia", 2, "11-11:30 PM", False),
]

def heat_color(h):
    return {5: RED, 4: "#ff7b72", 3: AMBER, 2: "#e3b341", 1: GREEN}[h]

fig, ax = plt.subplots(figsize=(11, 6.8))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
labels = [f"#{r}  {name}" for r, name, _, _, _ in zones]
heats = [h for _, _, h, _, _ in zones]
y = list(range(len(zones)))[::-1]
bars = ax.barh(y, heats, color=[heat_color(h) for h in heats], height=0.62,
               edgecolor="none")
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=10.5, color=TEXT)
ax.set_xlim(0, 5.6)
ax.set_xticks([1, 2, 3, 4, 5])
ax.set_xticklabels(["1", "2", "3", "4", "5  hottest"], fontsize=10)
ax.set_xlabel("Heat 1-5", fontsize=11, color=MUTED)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(length=0)
ax.grid(axis="x", color="#30363d", linewidth=0.7)
ax.set_axisbelow(True)
for yi, (_, _, h, peak, lt) in zip(y, zones):
    tag = f"peak {peak}" + ("  •  long trip $20+" if lt else "")
    ax.text(h + 0.12, yi, tag, fontsize=9.5, color=MUTED, va="center")
ax.set_title("Tonight's ranked zones — Thu Dec 3, 2026, after 11pm EST",
             fontsize=15, fontweight="bold", color=TEXT, loc="left", pad=14)
fig.text(0.01, 0.01,
         "Heat is a proxy from verified ticketed events, set times, flight banks and closing times.\n"
         "There is no live Lyft/Uber surge feed. Long trips $20+ only. Home base: Boynton Beach, FL.",
         fontsize=9.5, color=MUTED)
fig.tight_layout(rect=[0, 0.06, 1, 1])
fig.savefig(f"{OUT}/ranked-zones-heat.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("wrote:", sorted(os.listdir(OUT)))
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
