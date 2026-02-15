#!/usr/bin/env python3
"""
Put Value Before vs At Expiration
Shows how the smooth option value curve converges to the hockey stick payoff.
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
ES_PRICE = 6100
BASE_IV = 0.15
RISK_FREE = 0.045
MULTIPLIER = 50

# ── Pricing Functions ───────────────────────────────────
def bs_put(S, K, T, r, sigma):
    if T <= 1e-10:
        return max(K - S, 0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

def bs_put_vec(S_arr, K, T, r, sigma):
    return np.array([bs_put(s, K, T, r, sigma) for s in S_arr])

# ── Color Palette ───────────────────────────────────────
C_BLUE = '#2563EB'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_RED = '#DC2626'
C_GRAY = '#6B7280'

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
es_range = np.linspace(5700, 6500, 500)

# At expiration (hockey stick)
payoff_at_exp = np.maximum(STRIKE - es_range, 0)

# At 5 DTE
T_5d = 5 / 252
value_5dte = bs_put_vec(es_range, STRIKE, T_5d, RISK_FREE, BASE_IV)

# At 21 DTE
T_21d = 21 / 252
value_21dte = bs_put_vec(es_range, STRIKE, T_21d, RISK_FREE, BASE_IV)

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.plot(es_range, payoff_at_exp, color=C_RED, linewidth=2, linestyle='--', label='At expiration (payoff)')
ax.plot(es_range, value_5dte, color=C_BLUE, linewidth=2.5, label='5 DTE')
ax.plot(es_range, value_21dte, color=C_GREEN, linewidth=2.5, label='21 DTE')

ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.text(STRIKE + 10, max(value_21dte) * 0.85, f'Strike: {STRIKE}', fontsize=9, color=C_GRAY)

# Annotations
# Extrinsic value arrow for 21 DTE at the strike
val_21_at_strike = bs_put(STRIKE, STRIKE, T_21d, RISK_FREE, BASE_IV)
ax.annotate(f'Extrinsic value\nat strike: {val_21_at_strike:.0f} pts',
            xy=(STRIKE, val_21_at_strike), fontsize=9, color=C_GREEN,
            xytext=(STRIKE + 120, val_21_at_strike + 30),
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1.2))

# Show convergence
ax.annotate('Curves converge\nto hockey stick\nas time passes',
            xy=(5900, bs_put(5900, STRIKE, T_5d, RISK_FREE, BASE_IV)),
            fontsize=9, color=C_BLUE,
            xytext=(5750, 50),
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1.2))

# Mark the curvature zone
ax.axvspan(STRIKE - 100, STRIKE + 100, alpha=0.04, color=C_AMBER)
ax.text(STRIKE, -12, '← Maximum curvature zone →', fontsize=8, color=C_AMBER, ha='center')

ax.set_xlabel('ES Price')
ax.set_ylabel('Option Value (points)')
ax.set_title(f'Put Value Before vs At Expiration ({STRIKE} Strike, IV={BASE_IV*100:.0f}%)')
ax.legend(loc='upper right')
ax.set_ylim(-15, max(value_21dte) * 1.15)

plt.tight_layout()
plt.savefig('outputs/charts/put_value_before_vs_at_expiration.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/put_value_before_vs_at_expiration.png")
