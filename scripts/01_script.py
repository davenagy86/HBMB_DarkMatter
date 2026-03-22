
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(parents=True, exist_ok=True)

R = np.linspace(0, 8, 800)
R0 = 1.0

lorentz = 1.0 / (R**2 + R0**2)
gauss = np.exp(-(R/(np.sqrt(2)*R0))**2)
power = 1.0 / (1.0 + (R/R0)**3)

lorentz /= lorentz.max()
gauss /= gauss.max()
power /= power.max()

plt.figure(figsize=(7.2, 4.6))
plt.plot(R, lorentz, label=r"HBMB Lorentzian: $1/(R^2+R_0^2)$")
plt.plot(R, gauss, label="Gaussian tail image")
plt.plot(R, power, label="Power-law tail image")
plt.xlabel(r"Transverse distance $R/R_0$")
plt.ylabel("Normalized projected profile")
plt.title("Projected profile classes from different spectral tails")
plt.legend(frameon=False)
plt.tight_layout()
plt.savefig(out / "profile_classes.png", dpi=220)
plt.savefig(out / "profile_classes.pdf")
