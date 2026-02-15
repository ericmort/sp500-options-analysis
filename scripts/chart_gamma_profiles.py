#!/usr/bin/env python3
"""
Gamma vs ES Price for a Put at Multiple Expirations
Shows the bell-curve shape peaking at the strike and sharpening near expiration.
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
    '1 DTE':  '#DC2626',
    '5 DTE':  '#2563EB',
    '21 DTE': '#059669',
}

# ── Pricing Functions ───────────────────────────────────
def bs_gamma(S, K, T, r, sigma):
    if T <= 1e-10:
        return 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.pdf(d1) / (S * sigma * np.sqrt(T))

def bs_gamma_vec(S_arr, K, T, r, sigma):
    return np.array([bs_gamma(s, K, T, r, sigma) for s in S_arr])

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

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5800, 6400, 500)

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

peak_gammas = {}
for label, T in EXPIRATIONS.items():
    gammas = bs_gamma_vec(es_range, STRIKE, T, RISK_FREE, BASE_IV)
    ax.plot(es_range, gammas, color=COLORS_EXP[label], linewidth=2.5, label=label)
    peak_gammas[label] = max(gammas)

# Strike line
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Annotate the 1DTE peak
peak_1dte = peak_gammas['1 DTE']
ax.annotate(f'1 DTE peak: {peak_1dte:.4f}\n(~{peak_1dte/peak_gammas["21 DTE"]:.0f}× the 21 DTE peak)',
            xy=(STRIKE, peak_1dte), fontsize=9, color='#DC2626',
            xytext=(STRIKE + 100, peak_1dte * 0.85),
            arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))

# Annotate the flat wings
ax.annotate('Deep OTM: gamma ≈ 0\n(delta barely changes)',
            xy=(6300, 0.0001), fontsize=9, color=C_GRAY,
            xytext=(6250, peak_1dte * 0.3),
            arrowprops=dict(arrowstyle='->', color=C_GRAY, lw=1))

ax.annotate('Deep ITM: gamma ≈ 0\n(delta already near −1)',
            xy=(5850, 0.0001), fontsize=9, color=C_GRAY,
            xytext=(5820, peak_1dte * 0.3),
            arrowprops=dict(arrowstyle='->', color=C_GRAY, lw=1))

ax.set_xlabel('ES Price')
ax.set_ylabel('Gamma (Γ per point)')
ax.set_title(f'Gamma vs ES Price ({STRIKE} Put, IV={BASE_IV*100:.0f}%)')
ax.legend(loc='upper right')

plt.tight_layout()
plt.savefig('outputs/charts/gamma_vs_es_price.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/gamma_vs_es_price.png")
