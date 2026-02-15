#!/usr/bin/env python3
"""
Delta vs ES Price for a Put at Multiple Expirations
Shows the S-curve shape and how it steepens near expiration.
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

EXPIRATIONS = {
    '1 DTE':  1 / 252,
    '5 DTE':  5 / 252,
    '21 DTE': 21 / 252,
}
COLORS_EXP = {
    '1 DTE':  '#DC2626',   # Red
    '5 DTE':  '#2563EB',   # Blue
    '21 DTE': '#059669',   # Green
}

# ── Pricing Functions ───────────────────────────────────
def bs_delta_put(S, K, T, r, sigma):
    if T <= 1e-10:
        return -1.0 if S < K else 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.cdf(d1) - 1

def bs_delta_put_vec(S_arr, K, T, r, sigma):
    return np.array([bs_delta_put(s, K, T, r, sigma) for s in S_arr])

# ── Color Palette ───────────────────────────────────────
C_GRAY = '#6B7280'
C_AMBER = '#D97706'

# ── Chart Style ─────────────────────────────────────────
plt.rcParams.update({
    'figure.figsize': (10, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5800, 6400, 500)

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

for label, T in EXPIRATIONS.items():
    deltas = bs_delta_put_vec(es_range, STRIKE, T, RISK_FREE, BASE_IV)
    ax.plot(es_range, deltas, color=COLORS_EXP[label], linewidth=2.5, label=label)

# Strike line
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axhline(y=-0.50, color=C_GRAY, linewidth=0.8, linestyle=':')

# Mark -0.50 delta at strike
ax.plot(STRIKE, -0.50, 'o', color=C_AMBER, markersize=8, zorder=5)
ax.annotate('All expirations ≈ −0.50\nat the strike',
            xy=(STRIKE, -0.50), fontsize=9, color=C_AMBER,
            xytext=(STRIKE + 80, -0.40),
            arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1.2))

# Annotate the steep 1DTE curve
ax.annotate('1 DTE: sharp transition\n(high gamma)',
            xy=(6060, bs_delta_put(6060, STRIKE, 1/252, RISK_FREE, BASE_IV)),
            fontsize=9, color='#DC2626',
            xytext=(5850, -0.20),
            arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))

# Annotate the gentle 21DTE curve
ax.annotate('21 DTE: gradual transition\n(low gamma)',
            xy=(6200, bs_delta_put(6200, STRIKE, 21/252, RISK_FREE, BASE_IV)),
            fontsize=9, color='#059669',
            xytext=(6220, -0.55),
            arrowprops=dict(arrowstyle='->', color='#059669', lw=1.2))

# Reference lines for delta extremes
ax.axhline(y=0, color='black', linewidth=0.5)
ax.axhline(y=-1.0, color='black', linewidth=0.5)

ax.set_xlabel('ES Price')
ax.set_ylabel('Delta (Δ)')
ax.set_title(f'Put Delta vs ES Price ({STRIKE} Strike, IV={BASE_IV*100:.0f}%)')
ax.legend(loc='lower left')
ax.set_ylim(-1.1, 0.15)

plt.tight_layout()
plt.savefig('outputs/charts/delta_vs_es_price_put.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/delta_vs_es_price_put.png")
