import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)

R = np.logspace(-2, 1.2, 500)
r0 = 0.3

# Revised HBMB observable from 3D rho ~ 1/(r^2+r0^2) projected along the line of sight
Sigma_hbmb = 1.0 / np.sqrt(R**2 + r0**2)
Sigma_hbmb /= Sigma_hbmb[0]

# Cylindrical beta=2/3 benchmark: same projected shape class
Sigma_beta = 1.0 / np.sqrt(R**2 + r0**2)
Sigma_beta /= Sigma_beta[0]

# Older direct-Lorentzian projection (kept only as a contrast class)
Sigma_old = 1.0 / (R**2 + r0**2)
Sigma_old /= Sigma_old[0]

# 2D Gaussian comparison class
Sigma_gauss = np.exp(-(R/(1.15*r0))**2)
Sigma_gauss /= Sigma_gauss[0]

fig, ax = plt.subplots(figsize=(7.0, 4.8))
ax.loglog(R, Sigma_hbmb, label=r'Revised HBMB projection $\propto (R^2+r_0^2)^{-1/2}$', linewidth=2.4)
ax.loglog(R, Sigma_beta, '--', label=r'Cylindrical $\beta=2/3$ benchmark', linewidth=1.8)
ax.loglog(R, Sigma_old, ':', label=r'Older direct-Lorentzian $\propto (R^2+r_0^2)^{-1}$', linewidth=2.0)
ax.loglog(R, Sigma_gauss, '-.', label='Gaussian comparison class', linewidth=1.8)
ax.set_xlabel(r'Projected filament radius $R/r_0$')
ax.set_ylabel('Normalized projected profile')
ax.set_title('Revised HBMB filament profile and comparison classes')
ax.grid(True, which='both', alpha=0.25)
ax.legend(frameon=False, fontsize=8.7)
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(out / f'profile_comparison.{ext}', dpi=220, bbox_inches='tight')
