#!/usr/bin/env python3
"""
Gamma Evolution Over Time
Shows how ATM gamma increases as expiration approaches (the gamma explosion).
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import norm

# ── Parameters ──────────────────────────────────────────
STRIKE = 6100
BASE_IV = 0.15
RISK_FREE = 0.045

# ── Pricing Functions ───────────────────────────────────
def bs_gamma(S, K, T, r, sigma):
    if T <= 1e-10:
        return 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.pdf(d1) / (S * sigma * np.sqrt(T))

# ── Chart Style ─────────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.figsize': (10, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
# DTE from 30 down to 0.1 (last few hours)
dte_values = np.linspace(30, 0.1, 300)
T_values = dte_values / 252

# ATM gamma at each DTE
atm_gammas = [bs_gamma(STRIKE, STRIKE, T, RISK_FREE, BASE_IV) for T in T_values]

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.plot(dte_values, atm_gammas, color=C_BLUE, linewidth=2.5)

# Shade the danger zone (last 5 DTE)
ax.axvspan(0, 5, alpha=0.08, color=C_RED)
ax.text(2.5, max(atm_gammas) * 0.5, '0DTE\nzone', fontsize=10, color=C_RED,
        ha='center', fontweight='bold')

# Mark specific points
key_points = {21: '21 DTE', 5: '5 DTE', 1: '1 DTE'}
for dte, label in key_points.items():
    T = dte / 252
    g = bs_gamma(STRIKE, STRIKE, T, RISK_FREE, BASE_IV)
    ax.plot(dte, g, 'o', color=C_RED, markersize=7, zorder=5)
    offset_y = g * 0.15 if dte > 2 else g * (-0.15)
    ax.annotate(f'{label}\nγ = {g:.4f}', xy=(dte, g), fontsize=9, color=C_RED,
                xytext=(dte + 3, g + max(atm_gammas) * 0.08),
                arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

# Ratio annotation
g_21 = bs_gamma(STRIKE, STRIKE, 21/252, RISK_FREE, BASE_IV)
g_1 = bs_gamma(STRIKE, STRIKE, 1/252, RISK_FREE, BASE_IV)
ax.annotate(f'1 DTE gamma is {g_1/g_21:.0f}× the 21 DTE gamma',
            xy=(10, max(atm_gammas) * 0.75), fontsize=10, color=C_GRAY,
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#F3F4F6', edgecolor=C_GRAY))

ax.set_xlabel('Days to Expiration')
ax.set_ylabel('ATM Gamma (Γ per point)')
ax.set_title(f'ATM Gamma Explodes Near Expiration ({STRIKE} Put, IV={BASE_IV*100:.0f}%)')
ax.invert_xaxis()  # DTE decreases left to right (time passing)

plt.tight_layout()
plt.savefig('outputs/charts/gamma_evolution_over_time.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/gamma_evolution_over_time.png")
