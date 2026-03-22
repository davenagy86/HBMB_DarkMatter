
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)

ell = np.arange(2, 300, dtype=float)
raw = ell**(-1)
eff = ell**(-3)
rep = (2*ell + 1)/(ell**2 * (ell+1)**2)

fig, ax = plt.subplots(figsize=(7.2, 4.8))
ax.loglog(ell, raw/raw[0], label=r"Raw strip overlap: $|V_{\rm raw}|^2 \sim \ell^{-1}$")
ax.loglog(ell, eff/eff[0], label=r"Rank-one accessible kernel: $K_\ell \sim \ell^{-3}$")
ax.loglog(ell, rep/rep[0], '--', label=r"Representative kernel $(2\ell+1)/[\ell^2(\ell+1)^2]$")
ax.set_xlabel(r"Angular multipole $\ell$")
ax.set_ylabel("Normalized weight")
ax.set_title("WDW-inspired HBMB tail classes and representative kernel")
ax.grid(True, which="both", alpha=0.3)
ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
for ext in ["pdf", "png"]:
    fig.savefig(out / f"representative_kernel_scaling.{ext}", dpi=200)
