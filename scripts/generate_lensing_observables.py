import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)

R = np.linspace(0.02, 8.0, 1200)
r0 = 1.0
rho0 = 1.0
Sigma_crit = 5.0
Rref = 2.0

Sigma = np.pi * rho0 / np.sqrt(R**2 + r0**2)
kappa = Sigma / Sigma_crit
Rratio = np.sqrt((Rref**2 + r0**2) / (R**2 + r0**2))

fig, axes = plt.subplots(1, 2, figsize=(9.0, 4.2))
axes[0].plot(R, Sigma / Sigma[0], label=r'$\Sigma_{\rm fil}(R)$', linewidth=2.2)
axes[0].plot(R, kappa / kappa[0], '--', label=r'$\kappa(R)$', linewidth=2.0)
axes[0].set_xlabel(r'Projected radius $R/r_0$')
axes[0].set_ylabel('Normalized amplitude')
axes[0].set_yscale('log')
axes[0].grid(True, alpha=0.3)
axes[0].legend(frameon=False)
axes[0].set_title('Projected density and convergence')

axes[1].plot(R, Rratio, color='black', linewidth=2.2)
axes[1].set_xlabel(r'Projected radius $R/r_0$')
axes[1].set_ylabel(r'$\mathcal{R}(R;R_{\rm ref})$')
axes[1].grid(True, alpha=0.3)
axes[1].set_title('Shape-only profile ratio')

fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(out / f'lensing_observables.{ext}', dpi=220, bbox_inches='tight')
