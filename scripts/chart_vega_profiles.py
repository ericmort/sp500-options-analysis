#!/usr/bin/env python3
"""
Vega vs ES Price at multiple expirations.
Shows vega peaking ATM and being much larger for longer-dated options.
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
MULTIPLIER = 50

EXPIRATIONS = {
    '1 DTE':  1 / 252,
    '5 DTE':  5 / 252,
    '21 DTE': 21 / 252,
}
COLORS_EXP = {
    '1 DTE':  '#DC2626',
    '5 DTE':  '#2563EB',
    '21 DTE': '#059669',
}

# ── Pricing Functions ───────────────────────────────────
def bs_vega(S, K, T, r, sigma):
    """Vega: change in option value per 1% (0.01) change in IV."""
    if T <= 1e-10:
        return 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return S * norm.pdf(d1) * np.sqrt(T) / 100  # per 1 percentage point

def bs_vega_vec(S_arr, K, T, r, sigma):
    return np.array([bs_vega(s, K, T, r, sigma) for s in S_arr])

# ── Chart Style ─────────────────────────────────────────
C_GRAY = '#6B7280'
C_AMBER = '#D97706'

plt.rcParams.update({
    'figure.figsize': (10, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations & Plot ────────────────────────────────
es_range = np.linspace(5800, 6400, 300)

fig, ax = plt.subplots()

for label, T in EXPIRATIONS.items():
    vegas = bs_vega_vec(es_range, STRIKE, T, RISK_FREE, BASE_IV)
    ax.plot(es_range, vegas, color=COLORS_EXP[label], linewidth=2.5, label=label)

ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Annotate the 21DTE peak
peak_vega_21 = bs_vega(STRIKE, STRIKE, 21/252, RISK_FREE, BASE_IV)
peak_vega_1 = bs_vega(STRIKE, STRIKE, 1/252, RISK_FREE, BASE_IV)
ax.annotate(f'21 DTE peak: {peak_vega_21:.1f} pts per 1% IV\n(${peak_vega_21*MULTIPLIER:.0f} per contract)',
            xy=(STRIKE, peak_vega_21), fontsize=9, color='#059669',
            xytext=(STRIKE + 80, peak_vega_21 * 0.80),
            arrowprops=dict(arrowstyle='->', color='#059669', lw=1.2))

# Annotate 1DTE — low vega
ax.annotate(f'1 DTE: {peak_vega_1:.2f} pts per 1% IV\n(IV changes barely matter)',
            xy=(STRIKE, peak_vega_1), fontsize=9, color='#DC2626',
            xytext=(STRIKE - 200, peak_vega_21 * 0.55),
            arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))

# Ratio
ax.annotate(f'21 DTE has {peak_vega_21/peak_vega_1:.0f}× the vega of 1 DTE',
            xy=(5850, peak_vega_21 * 0.9), fontsize=10, color=C_GRAY,
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#F3F4F6', edgecolor=C_GRAY))

ax.set_xlabel('ES Price')
ax.set_ylabel('Vega (points per 1% IV change)')
ax.set_title(f'Vega vs ES Price ({STRIKE} Put, IV={BASE_IV*100:.0f}%)')
ax.legend(loc='upper right')

plt.tight_layout()
plt.savefig('outputs/charts/vega_vs_es_price.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/vega_vs_es_price.png")
