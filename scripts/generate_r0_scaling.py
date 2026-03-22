import numpy as np
import matplotlib.pyplot as plt

# HBMB filament core-scale estimates used in the v1.3 draft.
# We compare:
#   (1) the bare compactness estimate
#         R0_bare ~ (2 G lambda / c^2) R_H
#   (2) the stronger mode-threshold estimate
#         R0 ~ R_H * sqrt(2 G lambda / (kappa_t c^2))
#
# where
#   lambda   : filament line-mass density [kg/m]
#   R_H      : effective local screen scale [m]
#   kappa_t  : O(1) tangential geometry factor
#   R0       : Lorentzian filament core scale [m]

G = 6.67430e-11
c = 299792458.0
M_sun = 1.98847e30
Mpc = 3.085677581491367e22

line_masses = np.logspace(13, 15.3, 250)  # Msun / Mpc
RH_values_mpc = [10, 30, 100]
kappa_t = 1.0

fig, ax = plt.subplots(figsize=(6.8, 4.8))
lam_si = line_masses * M_sun / Mpc
chi = 2.0 * G * lam_si / c**2

for RH_mpc in RH_values_mpc:
    RH = RH_mpc * Mpc
    r0_bare = chi * RH / Mpc
    r0_threshold = RH * np.sqrt(chi / kappa_t) / Mpc
    ax.loglog(line_masses, r0_bare, '--', lw=1.6, label=fr'Bare: $R_H={RH_mpc}\,{{\rm Mpc}}$')
    ax.loglog(line_masses, r0_threshold, '-', lw=2.0, label=fr'Threshold: $R_H={RH_mpc}\,{{\rm Mpc}}$')

ax.set_xlabel(r'Filament line-mass density $\lambda$ [$M_\odot/{\rm Mpc}$]')
ax.set_ylabel(r'Core scale $R_0$ [Mpc]')
ax.set_title(r'HBMB filament core-scale estimates')
ax.legend(frameon=False, fontsize=8, ncol=2)
ax.grid(True, which='both', alpha=0.25)
fig.tight_layout()
fig.savefig('/mnt/data/hbmb_dm_draft_v1_3_en/figures/r0_scaling.pdf', bbox_inches='tight')
fig.savefig('/mnt/data/hbmb_dm_draft_v1_3_en/figures/r0_scaling.png', dpi=200, bbox_inches='tight')
