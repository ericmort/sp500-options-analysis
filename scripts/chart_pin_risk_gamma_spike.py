#!/usr/bin/env python3
"""
Pin Risk: Gamma Spike at a High-OI Strike as Expiration Approaches

Shows gamma at a single strike (6100) across ES prices at 21 DTE, 5 DTE,
1 DTE, and 0.25 DTE. Demonstrates how gamma becomes enormous near the strike
as expiration approaches — the mechanism behind OPEX pinning.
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

# ── Greek Functions ─────────────────────────────────────
def bs_gamma(S, K, T, r, sigma):
    """Gamma for a European option (same for puts and calls)."""
    if T <= 1e-10:
        return 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.pdf(d1) / (S * sigma * np.sqrt(T))

def bs_gamma_vec(S_arr, K, T, r, sigma):
    return np.array([bs_gamma(s, K, T, r, sigma) for s in S_arr])

# ── Color Palette ───────────────────────────────────────
C_BLUE = '#2563EB'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_RED = '#DC2626'
C_GRAY = '#6B7280'

# ── Chart Style ─────────────────────────────────────────
plt.rcParams.update({
    'figure.figsize': (10, 7), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5900, 6300, 500)

# Four time slices
T_21d = 21 / 252
T_5d = 5 / 252
T_1d = 1 / 252
T_quarter = 0.25 / 252  # Last ~2 hours

gamma_21dte = bs_gamma_vec(es_range, STRIKE, T_21d, RISK_FREE, BASE_IV)
gamma_5dte = bs_gamma_vec(es_range, STRIKE, T_5d, RISK_FREE, BASE_IV)
gamma_1dte = bs_gamma_vec(es_range, STRIKE, T_1d, RISK_FREE, BASE_IV)
gamma_quarter = bs_gamma_vec(es_range, STRIKE, T_quarter, RISK_FREE, BASE_IV)

# Peak gamma values at the strike for annotation
peak_21 = bs_gamma(STRIKE, STRIKE, T_21d, RISK_FREE, BASE_IV)
peak_5 = bs_gamma(STRIKE, STRIKE, T_5d, RISK_FREE, BASE_IV)
peak_1 = bs_gamma(STRIKE, STRIKE, T_1d, RISK_FREE, BASE_IV)
peak_quarter = bs_gamma(STRIKE, STRIKE, T_quarter, RISK_FREE, BASE_IV)

# ── Plot: Two panels ───────────────────────────────────
fig, (ax1, ax2) = plt.subplots(2, 1, height_ratios=[3, 1.2], figsize=(10, 8))
fig.subplots_adjust(hspace=0.35)

# --- Top panel: Gamma vs ES price at all 4 time slices ---
ax1.plot(es_range, gamma_21dte, color=C_GREEN, linewidth=2.0, alpha=0.7,
         label=f'21 DTE (peak: {peak_21:.6f})')
ax1.plot(es_range, gamma_5dte, color=C_BLUE, linewidth=2.0, alpha=0.8,
         label=f'5 DTE (peak: {peak_5:.5f})')
ax1.plot(es_range, gamma_1dte, color=C_AMBER, linewidth=2.5, alpha=0.9,
         label=f'1 DTE (peak: {peak_1:.5f})')
ax1.plot(es_range, gamma_quarter, color=C_RED, linewidth=2.5,
         label=f'0.25 DTE (peak: {peak_quarter:.4f})')

ax1.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax1.text(STRIKE + 5, max(gamma_quarter) * 0.93, f'Strike: {STRIKE}',
         fontsize=9, color=C_GRAY)

# Annotate the spike
ax1.annotate(f'Gamma explodes:\n{peak_quarter/peak_21:.0f}x the 21 DTE peak',
             xy=(STRIKE, peak_quarter), fontsize=10, color=C_RED,
             fontweight='bold',
             xytext=(STRIKE + 70, peak_quarter * 0.85),
             arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.5))

# Shade the "pin zone" — ±15 points from strike at 0.25 DTE
ax1.axvspan(STRIKE - 15, STRIKE + 15, alpha=0.08, color=C_RED)
ax1.text(STRIKE, max(gamma_quarter) * 0.15,
         '← Pin zone: ±15 pts →', fontsize=8, color=C_RED,
         ha='center', fontstyle='italic')

ax1.set_xlabel('ES Price')
ax1.set_ylabel('Gamma (Δ change per 1-pt ES move)')
ax1.set_title(f'Pin Risk: Gamma Spike at {STRIKE} Strike as Expiration Approaches')
ax1.legend(loc='upper right')

# --- Bottom panel: Peak gamma vs DTE (bar chart style) ---
dte_labels = ['21 DTE', '5 DTE', '1 DTE', '0.25 DTE']
peak_values = [peak_21, peak_5, peak_1, peak_quarter]
bar_colors = [C_GREEN, C_BLUE, C_AMBER, C_RED]

bars = ax2.bar(dte_labels, peak_values, color=bar_colors, width=0.6, alpha=0.85)

# Add multiplier labels on top of bars
for i, (bar, val) in enumerate(zip(bars, peak_values)):
    multiplier = val / peak_21
    label = f'{multiplier:.0f}x' if multiplier >= 1.5 else '1x'
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() * 1.02,
             label, ha='center', va='bottom', fontsize=11, fontweight='bold',
             color=bar_colors[i])

ax2.set_ylabel('Peak Gamma')
ax2.set_title('Peak ATM Gamma by Time to Expiration', fontsize=12)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Add the ES trader context
fig.text(0.5, -0.02,
         'When ES sits near a high-OI strike in the last hours before OPEX, '
         'this gamma spike drives pinning behavior.\n'
         'Dealer hedging intensifies: every small ES move triggers aggressive '
         'counter-hedging that pulls price back to the strike.',
         ha='center', fontsize=9, color=C_GRAY, fontstyle='italic',
         wrap=True)

plt.tight_layout()
plt.savefig('outputs/charts/pin_risk_gamma_spike.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/pin_risk_gamma_spike.png")
