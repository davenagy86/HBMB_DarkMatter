
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 2.8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 2)
ax.axis("off")

boxes = [
    (0.3, 0.55, 1.8, 0.8, "Local screen /\nhorizon capacity"),
    (2.5, 0.55, 1.8, 0.8, "Accessible mode\nbudget"),
    (4.7, 0.55, 1.8, 0.8, "Accessibility-weighted\nsoft tail"),
    (6.9, 0.55, 1.8, 0.8, "Projected profile\n$\\Sigma(R)$"),
    (9.1, 0.55, 0.6, 0.8, "Lensing"),
]
for x, y, w, h, txt in boxes:
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                         linewidth=1.2, edgecolor="black", facecolor="#f7f7f7")
    ax.add_patch(box)
    ax.text(x+w/2, y+h/2, txt, ha='center', va='center', fontsize=10)

for (x1, y1, w1, h1, _), (x2, y2, w2, h2, _) in zip(boxes[:-1], boxes[1:]):
    arr = FancyArrowPatch((x1+w1, 0.95), (x2, 0.95), arrowstyle='->',
                          mutation_scale=14, linewidth=1.2)
    ax.add_patch(arr)

ax.text(5, 1.75, "HBMB dark-matter mechanism: capacity → cutoff → accessible tail → observables",
        ha='center', va='center', fontsize=12)
fig.tight_layout()
for ext in ["pdf", "png"]:
    fig.savefig(out / f"hbmb_pipeline.{ext}", dpi=200, bbox_inches='tight')
