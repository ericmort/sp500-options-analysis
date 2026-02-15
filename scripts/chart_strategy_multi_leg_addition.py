#!/usr/bin/env python3
"""
Multi-Leg Greek Addition: Educational chart showing how individual option
deltas combine into a straddle delta. The key insight that unlocks all
strategy analysis — Greeks are additive.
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
T = 21 / 252

# ── Greeks ──────────────────────────────────────────────
def bs_delta(S, K, T, r, sigma, option_type='call'):
    if T <= 1e-10:
        if option_type == 'call':
            return 1.0 if S > K else 0.0
        else:
            return -1.0 if S < K else 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    if option_type == 'call':
        return norm.cdf(d1)
    return norm.cdf(d1) - 1

# ── Color Palette ───────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

# ── Chart Style ─────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 13, 'axes.titleweight': 'bold',
    'axes.labelsize': 11, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5800, 6400, 300)

call_deltas = np.array([bs_delta(s, STRIKE, T, RISK_FREE, BASE_IV, 'call') for s in es_range])
put_deltas = np.array([bs_delta(s, STRIKE, T, RISK_FREE, BASE_IV, 'put') for s in es_range])
straddle_deltas = call_deltas + put_deltas

# ── Plot: 3 panels stacked ─────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
fig.suptitle('Greek Addition: Call Delta + Put Delta = Straddle Delta',
             fontsize=16, fontweight='bold', y=1.02)

# Panel 1: Call Delta
ax = axes[0]
ax.plot(es_range, call_deltas, color=C_GREEN, linewidth=2.5)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Long Call Delta', fontsize=13)
ax.set_xlabel('ES Price')
ax.set_ylabel('Delta')
ax.set_ylim(-1.1, 1.1)
# ATM annotation
mid_idx = len(es_range) // 2
ax.annotate(f'ATM: +{call_deltas[mid_idx]:.2f}',
            xy=(STRIKE, call_deltas[mid_idx]),
            xytext=(STRIKE + 60, call_deltas[mid_idx] + 0.25),
            fontsize=9, color=C_GREEN, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1))
# Shade the S-curve
ax.fill_between(es_range, call_deltas, 0, alpha=0.08, color=C_GREEN)
ax.text(0.5, 0.05, '0 to +1.00', transform=ax.transAxes, fontsize=12,
        ha='center', color=C_GREEN, fontweight='bold', alpha=0.5)

# Panel 2: Put Delta
ax = axes[1]
ax.plot(es_range, put_deltas, color=C_RED, linewidth=2.5)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Long Put Delta', fontsize=13)
ax.set_xlabel('ES Price')
ax.set_ylim(-1.1, 1.1)
ax.annotate(f'ATM: {put_deltas[mid_idx]:.2f}',
            xy=(STRIKE, put_deltas[mid_idx]),
            xytext=(STRIKE + 60, put_deltas[mid_idx] - 0.25),
            fontsize=9, color=C_RED, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))
ax.fill_between(es_range, put_deltas, 0, alpha=0.08, color=C_RED)
ax.text(0.5, 0.92, '−1.00 to 0', transform=ax.transAxes, fontsize=12,
        ha='center', color=C_RED, fontweight='bold', alpha=0.5)

# Big "+" between panels 1 and 2
fig.text(0.355, 0.5, '+', fontsize=36, fontweight='bold', color=C_GRAY,
         ha='center', va='center')

# Big "=" between panels 2 and 3
fig.text(0.66, 0.5, '=', fontsize=36, fontweight='bold', color=C_GRAY,
         ha='center', va='center')

# Panel 3: Straddle Delta
ax = axes[2]
ax.plot(es_range, straddle_deltas, color=C_BLUE, linewidth=3.0)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Straddle Delta (Sum)', fontsize=13)
ax.set_xlabel('ES Price')
ax.set_ylim(-1.1, 1.1)
ax.annotate(f'ATM: ≈{straddle_deltas[mid_idx]:.2f}\n(delta-neutral!)',
            xy=(STRIKE, straddle_deltas[mid_idx]),
            xytext=(STRIKE + 60, 0.35),
            fontsize=9, color=C_BLUE, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1))

# Shade positive/negative halves
ax.fill_between(es_range, straddle_deltas, 0,
                where=straddle_deltas >= 0, alpha=0.1, color=C_GREEN)
ax.fill_between(es_range, straddle_deltas, 0,
                where=straddle_deltas < 0, alpha=0.1, color=C_RED)

# Direction labels
ax.text(5850, -0.8, 'Bearish\nexposure', fontsize=9, color=C_RED,
        ha='center', fontweight='bold', alpha=0.7)
ax.text(6350, 0.8, 'Bullish\nexposure', fontsize=9, color=C_GREEN,
        ha='center', fontweight='bold', alpha=0.7)

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig('outputs/charts/strategies/multi_leg_greek_addition.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/multi_leg_greek_addition.png")
