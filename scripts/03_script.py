
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(parents=True, exist_ok=True)

r0 = 2.0
rho0 = 1.0
G = 1.0

r = np.linspace(0.05, 20, 1200)
M = 4*np.pi*rho0*(r - r0*np.arctan(r/r0))
v = np.sqrt(G*M/r)
v_bar = np.sqrt(1.8*r*np.exp(-r/2.8))  # simple illustrative baryonic toy curve
v_tot = np.sqrt(v_bar**2 + 0.85*v**2)

plt.figure(figsize=(7.2, 4.6))
plt.plot(r, v_bar, label="Illustrative baryonic component")
plt.plot(r, 0.85*v, label="HBMB effective component")
plt.plot(r, v_tot, label="Quadrature total")
plt.xlabel(r"Radius $r/r_0$")
plt.ylabel("Circular velocity (arb. units)")
plt.title("Illustrative galaxy-scale extension of the HBMB profile class")
plt.legend(frameon=False)
plt.tight_layout()
plt.savefig(out / "toy_rotation_curves.png", dpi=220)
plt.savefig(out / "toy_rotation_curves.pdf")
