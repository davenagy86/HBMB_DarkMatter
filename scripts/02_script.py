
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(parents=True, exist_ok=True)

R0 = 1.0
Sigma0 = 1.0
Sigma_crit = 5.0

R = np.linspace(0.05, 8, 1000)
Sigma = Sigma0 / (R**2 + R0**2)
Sigma_bar = Sigma0 * np.log(1 + R**2 / R0**2) / (R**2)
DeltaSigma = Sigma_bar - Sigma
kappa = Sigma / Sigma_crit
gamma_t = DeltaSigma / Sigma_crit

plt.figure(figsize=(7.2, 4.6))
plt.plot(R, Sigma / Sigma.max(), label=r"$\Sigma(R)$")
plt.plot(R, DeltaSigma / DeltaSigma.max(), label=r"$\Delta\Sigma(R)$")
plt.plot(R, kappa / kappa.max(), label=r"$\kappa(R)$")
plt.plot(R, gamma_t / gamma_t.max(), label=r"$\gamma_t(R)$")
plt.xlabel(r"Projected radius $R/R_0$")
plt.ylabel("Normalized observable")
plt.title("HBMB filament observables for the Lorentzian profile")
plt.legend(frameon=False)
plt.tight_layout()
plt.savefig(out / "lensing_observables.png", dpi=220)
plt.savefig(out / "lensing_observables.pdf")
