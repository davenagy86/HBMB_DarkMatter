import numpy as np
import matplotlib.pyplot as plt

# This script contrasts two different ingredients used in the HBMB DM draft.
# 1) WDW-inspired residual running in the accessible cutoff L.
# 2) Semigroup-inspired exponential accessibility tail in transverse momentum k.
# The point is pedagogical: the logarithmic WDW running does NOT directly imply
# an exponential momentum-space tail. The two structures play different roles.

# ---- WDW-inspired residual running ----
b = 2.0 / 3.0
c2 = 31.0 / 360.0
c_chi = 1.0
L0 = 1.0

L = np.logspace(0, 4, 600)
g_eff_inv = b * np.log(L / L0) + c2 / (L**2)
rho = np.exp(-c_chi * g_eff_inv)
# asymptotic guide rho ~ L^{-2/3}
guide = L ** (-c_chi * b)
# normalize guide for visual comparison near large L
scale = rho[-1] / guide[-1]
guide *= scale

# ---- Semigroup accessibility tail ----
k = np.linspace(0.0, 8.0, 600)
R0 = 1.0
W_exp = np.exp(-R0 * k)
W_power = (1.0 + k) ** (-2.0/3.0)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))

ax = axes[0]
ax.loglog(L, rho, label=r'$\rho_{\rm HBMB}(L)=\exp[-(\frac{2}{3}\ln L + \frac{31}{360}L^{-2})]$')
ax.loglog(L, guide, '--', label=r'aszimptotika $\propto L^{-2/3}$')
ax.set_xlabel(r'Hozz\'af\'erhet\H{o} cutoff $L$')
ax.set_ylabel(r'Renormaliz\'alt marad\'ek fut\'as')
ax.set_title('WDW-ihletett residual running')
ax.legend(frameon=False, fontsize=9)

ax = axes[1]
ax.plot(k, W_exp, label=r'exponenci\'alis tail $e^{-R_0 k}$')
ax.plot(k, W_power, '--', label=r'algebrai minta $(1+k)^{-2/3}$')
ax.set_xlabel(r'Transzverz\'alis hull\'amsz\'am $k$')
ax.set_ylabel(r'Effekt\'iv hozz\'af\'erhet\H{o}s\'egi s\'uly')
ax.set_title('A semigroup-tail alakja k-t\'erben')
ax.legend(frameon=False, fontsize=9)

fig.suptitle('A WDW logaritmikus fut\'asa \`es a semigroup-alak\'u tail k\"ul\"on szerepe', y=1.02)
fig.tight_layout()
fig.savefig('/mnt/data/hbmb_dm_draft_v1_2/figures/tail_semigroup_and_wdw.pdf', bbox_inches='tight')
fig.savefig('/mnt/data/hbmb_dm_draft_v1_2/figures/tail_semigroup_and_wdw.png', dpi=200, bbox_inches='tight')
