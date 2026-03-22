
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(parents=True, exist_ok=True)

fig, ax = plt.subplots(figsize=(10.2, 3.2))
ax.set_xlim(0, 10)
ax.set_ylim(0, 3)
ax.axis("off")

boxes = [
    (0.4, 1.05, 1.6, 0.9, "Screen / horizon\nbit capacity"),
    (2.45, 1.05, 1.7, 0.9, "Mode budget\nand cutoff"),
    (4.65, 1.05, 1.9, 0.9, "Accessibility-weighted\nhigh-$\\ell$ tail"),
    (7.15, 1.05, 2.0, 0.9, "Projected observables\n$\\Sigma,\\kappa,\\gamma_t$")
]
for x, y, w, h, txt in boxes:
    patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03,rounding_size=0.08", linewidth=1.4, facecolor="white")
    ax.add_patch(patch)
    ax.text(x + w/2, y + h/2, txt, ha="center", va="center", fontsize=11)

for b1, b2 in zip(boxes[:-1], boxes[1:]):
    x1, y1, w1, h1, _ = b1
    x2, y2, w2, h2, _ = b2
    arr = FancyArrowPatch((x1+w1, y1+h1/2), (x2, y2+h2/2), arrowstyle="->", mutation_scale=15, linewidth=1.4)
    ax.add_patch(arr)

ax.text(5.0, 2.55, "HBMB dark matter mechanism (conceptual flow)", ha="center", va="center", fontsize=13)
plt.tight_layout()
plt.savefig(out / "hbmb_pipeline.png", dpi=220)
plt.savefig(out / "hbmb_pipeline.pdf")
