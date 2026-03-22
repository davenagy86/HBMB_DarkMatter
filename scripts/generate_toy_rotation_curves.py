import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)

G = 1.0
r0 = 1.0
rho0 = 0.10
r = np.linspace(0.04, 15.0, 1200)

# Spherical HBMB core density rho = rho0 / (r^2 + r0^2)
M_hbmb = 4.0 * np.pi * rho0 * (r - r0 * np.arctan(r / r0))
v_hbmb = np.sqrt(G * M_hbmb / r)

# Simple baryonic toy component
v_bar = np.sqrt(1.8 * (1.0 - np.exp(-r / 2.0)) / np.sqrt(r + 0.15))

# Quadrature total, purely illustrative
v_tot = np.sqrt(v_bar**2 + v_hbmb**2)

fig, ax = plt.subplots(figsize=(7.0, 4.8))
ax.plot(r, v_bar, label='Baryonic toy component', linewidth=2.0)
ax.plot(r, v_hbmb, label='HBMB spherical core analogue', linewidth=2.0)
ax.plot(r, v_tot, label='Illustrative total', linewidth=2.4)
ax.set_xlabel(r'Radius $r/r_0$')
ax.set_ylabel('Circular velocity (arb. units)')
ax.set_title('Spherical analogue of the revised HBMB core profile')
ax.grid(True, alpha=0.3)
ax.legend(frameon=False)
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(out / f'toy_rotation_curves.{ext}', dpi=220, bbox_inches='tight')
