#!/usr/bin/env python3
"""
Expiration Transformation: How a Put's Value Curve Sharpens Into a Step Function

Shows the same 6100 put at 21 DTE, 5 DTE, 1 DTE, and 0.25 DTE (last 2 hours),
illustrating how the smooth curve becomes the hockey stick payoff as expiration
approaches. This is the visual foundation for understanding 0DTE dynamics.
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
def bs_put(S, K, T, r, sigma):
    if T <= 1e-10:
        return max(K - S, 0.0)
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
C_PURPLE = '#7C3AED'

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
es_range = np.linspace(5800, 6400, 600)

# Four time slices
T_21d = 21 / 252
T_5d = 5 / 252
T_1d = 1 / 252
T_quarter = 0.25 / 252  # Last ~2 hours of trading

value_21dte = bs_put_vec(es_range, STRIKE, T_21d, RISK_FREE, BASE_IV)
value_5dte = bs_put_vec(es_range, STRIKE, T_5d, RISK_FREE, BASE_IV)
value_1dte = bs_put_vec(es_range, STRIKE, T_1d, RISK_FREE, BASE_IV)
value_quarter = bs_put_vec(es_range, STRIKE, T_quarter, RISK_FREE, BASE_IV)

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

# Plot from most time to least — so the sharpest curve is on top
ax.plot(es_range, value_21dte, color=C_GREEN, linewidth=2.0, alpha=0.7,
        label='21 DTE — gentle curve')
ax.plot(es_range, value_5dte, color=C_BLUE, linewidth=2.0, alpha=0.8,
        label='5 DTE — steeper')
ax.plot(es_range, value_1dte, color=C_AMBER, linewidth=2.5, alpha=0.9,
        label='1 DTE — steep')
ax.plot(es_range, value_quarter, color=C_RED, linewidth=2.5,
        label='0.25 DTE (last 2 hrs) — near-vertical')

# Strike reference line
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.text(STRIKE + 8, max(value_21dte) * 0.92, f'Strike: {STRIKE}',
        fontsize=9, color=C_GRAY)

# Annotate the "transition zone" narrowing
# 21 DTE transition zone: roughly ±150 pts from strike
ax.annotate('', xy=(STRIKE - 150, -8), xytext=(STRIKE + 150, -8),
            arrowprops=dict(arrowstyle='<->', color=C_GREEN, lw=1.5))
ax.text(STRIKE, -11, '~300 pt transition (21 DTE)', fontsize=8,
        color=C_GREEN, ha='center')

# 0.25 DTE transition zone: roughly ±15 pts from strike
ax.annotate('', xy=(STRIKE - 15, -18), xytext=(STRIKE + 15, -18),
            arrowprops=dict(arrowstyle='<->', color=C_RED, lw=1.5))
ax.text(STRIKE, -21, '~30 pt transition\n(0.25 DTE)', fontsize=8,
        color=C_RED, ha='center')

# Annotate the extrinsic value at the strike for 21 DTE
val_atm_21 = bs_put(STRIKE, STRIKE, T_21d, RISK_FREE, BASE_IV)
val_atm_quarter = bs_put(STRIKE, STRIKE, T_quarter, RISK_FREE, BASE_IV)
ax.annotate(f'21 DTE extrinsic: {val_atm_21:.0f} pts',
            xy=(STRIKE, val_atm_21), fontsize=9, color=C_GREEN,
            xytext=(STRIKE + 80, val_atm_21 + 30),
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1.2))

ax.annotate(f'0.25 DTE: only {val_atm_quarter:.0f} pts',
            xy=(STRIKE, val_atm_quarter), fontsize=9, color=C_RED,
            xytext=(STRIKE + 80, val_atm_quarter + 15),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

# Highlight: the curve IS the hockey stick at 0 DTE
ax.annotate('Curve converges\nto hockey stick\n→ binary behavior',
            xy=(6060, bs_put(6060, STRIKE, T_quarter, RISK_FREE, BASE_IV)),
            fontsize=9, color=C_RED, fontweight='bold',
            xytext=(6150, 80),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

ax.set_xlabel('ES Price')
ax.set_ylabel('Option Value (points)')
ax.set_title(f'Expiration Transformation: {STRIKE} Put Across Time')
ax.legend(loc='upper right')
ax.set_ylim(-25, max(value_21dte) * 1.1)

plt.tight_layout()
plt.savefig('outputs/charts/expiration_transformation.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/expiration_transformation.png")
