#!/usr/bin/env python3
"""
Theta vs Strike (standalone chart referenced in document)
Maps to chart_theta_decay.py Panel 2, but as standalone for document reference.
Uses the same output from the combined chart.
"""
# This chart is produced as Panel 2 of chart_theta_decay.py
# Document references outputs/charts/theta_vs_strike.png
# We produce it here as a standalone for the document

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
MULTIPLIER = 50

def bs_theta_put(S, K, T, r, sigma):
    if T <= 1e-10:
        return 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    theta = (-(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))
             + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365
    return theta

# ── Chart Style ─────────────────────────────────────────
C_BLUE = '#2563EB'
C_GREEN = '#059669'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.figsize': (10, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

es_range = np.linspace(5800, 6400, 300)

# 5 DTE
T_5d = 5 / 252
thetas_5d = [bs_theta_put(s, STRIKE, T_5d, RISK_FREE, BASE_IV) for s in es_range]

# 21 DTE
T_21d = 21 / 252
thetas_21d = [bs_theta_put(s, STRIKE, T_21d, RISK_FREE, BASE_IV) for s in es_range]

fig, ax = plt.subplots()

ax.plot(es_range, thetas_5d, color=C_BLUE, linewidth=2.5, label='5 DTE')
ax.plot(es_range, thetas_21d, color=C_GREEN, linewidth=2.5, label='21 DTE')

ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axhline(y=0, color='black', linewidth=0.5)

# Annotate peak
peak_5d = bs_theta_put(STRIKE, STRIKE, T_5d, RISK_FREE, BASE_IV)
ax.annotate(f'ATM peak: {peak_5d:.1f} pts/day (${peak_5d*MULTIPLIER:.0f}/day)',
            xy=(STRIKE, peak_5d), fontsize=9, color=C_BLUE,
            xytext=(STRIKE + 80, peak_5d * 0.5),
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1.2))

# OTM annotation
theta_300otm = bs_theta_put(6400, STRIKE, T_5d, RISK_FREE, BASE_IV)
ax.annotate(f'300 pts OTM: {theta_300otm:.3f} pts/day\n(disaster put zone — low cost)',
            xy=(6400, theta_300otm), fontsize=9, color=C_GRAY,
            xytext=(6220, peak_5d * 0.55),
            arrowprops=dict(arrowstyle='->', color=C_GRAY, lw=1))

ax.set_xlabel('ES Price')
ax.set_ylabel('Theta (points/day)')
ax.set_title(f'Theta Across Strikes: ATM = Expensive, OTM = Cheap ({STRIKE} Put)')
ax.legend(loc='lower left')

plt.tight_layout()
plt.savefig('outputs/charts/theta_vs_strike.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/theta_vs_strike.png")
