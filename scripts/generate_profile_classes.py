
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)

R = np.linspace(0, 8, 800)
R0 = 1.0

lor = 1.0 / (R**2 + R0**2)
gau = np.exp(-(R**2)/(4*R0**2))
powt = 1.0 / (1 + (R/R0)**2)**1.5

fig, ax = plt.subplots(figsize=(7.2, 4.8))
ax.plot(R, lor/lor[0], label="Exponential tail → Lorentzian profile")
ax.plot(R, gau/gau[0], label="Gaussian tail → Gaussian profile")
ax.plot(R, powt/powt[0], label="Power-law tail → non-Lorentzian profile")
ax.set_xlabel(r"Transverse distance $R/R_0$")
ax.set_ylabel("Normalized profile")
ax.set_title("Projected profile classes from different spectral tails")
ax.set_yscale("log")
ax.set_ylim(1e-4, 1.2)
ax.grid(True, alpha=0.3)
ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
for ext in ["pdf", "png"]:
    fig.savefig(out / f"profile_classes.{ext}", dpi=200)
