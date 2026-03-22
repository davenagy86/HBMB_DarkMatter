import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)

G = 6.67430e-11
c = 299792458.0
M_sun = 1.98847e30
pc = 3.085677581491367e16
kpc = 1e3 * pc
Mpc = 1e6 * pc


def g_point_mass(M_msun, r_kpc):
    M = M_msun * M_sun
    r = r_kpc * kpc
    return G * M / r**2


def grad_g_point_mass(M_msun, r_kpc):
    M = M_msun * M_sun
    r = r_kpc * kpc
    return 2.0 * G * M / r**3


def rho_msunpc3_to_si(rho_msun_pc3):
    return rho_msun_pc3 * M_sun / pc**3


def Rstar_tidal(grad_g):
    return c / math.sqrt(grad_g)


def Rstar_density(rho_msun_pc3):
    rho = rho_msunpc3_to_si(rho_msun_pc3)
    return c / math.sqrt(4.0 * math.pi * G * rho)


def a_star(Rstar, Nc):
    return c**2 / (math.sqrt(Nc) * Rstar)


def gC1(gbar, astar):
    return astar


def gC2(gbar, astar):
    return np.sqrt(gbar * astar)


def gC3(gbar, astar, xi=1.0):
    return xi * astar**2 / gbar

# Slope check on a point-mass toy galaxy
M = 1e11
rs = np.logspace(0, 1.7, 300)
gvals = np.array([g_point_mass(M, r) for r in rs])
astar = np.array([a_star(Rstar_tidal(grad_g_point_mass(M, r)), 1e7) for r in rs])

closures = {
    'C1': gC1(gvals, astar),
    'C2': gC2(gvals, astar),
    'C3': gC3(gvals, astar),
}

fig, ax = plt.subplots(figsize=(6.8, 4.8))
for name, arr in closures.items():
    slope = np.polyfit(np.log10(gvals[(gvals < 2e-10) & (gvals > 1e-12)]), np.log10(arr[(gvals < 2e-10) & (gvals > 1e-12)]), 1)[0]
    ax.loglog(gvals, arr, label=f'{name} (slope~{slope:.3f})', linewidth=2.0)
ax.set_xlabel(r'Baryonic acceleration $g_{\rm bar}$ [m/s$^2$]')
ax.set_ylabel(r'Effective HBMB extra acceleration $g_{\rm HBMB}$ [arb. units]')
ax.set_title('Toy local-screen closures and low-acceleration slopes')
ax.grid(True, which='both', alpha=0.25)
ax.legend(frameon=False, fontsize=8.8)
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(out / f'local_screen_route.{ext}', dpi=220, bbox_inches='tight')
