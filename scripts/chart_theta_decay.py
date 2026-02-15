#!/usr/bin/env python3
"""
Theta Decay Curve - option value from 30 DTE to expiration
Shows the accelerating non-linear decay (square root of time).
Also shows theta across strikes (ATM vs OTM vs ITM).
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

def bs_theta_put(S, K, T, r, sigma):
    """Theta per calendar day (negative for long put)."""
    if T <= 1e-10:
        return 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    theta = (-(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))
             + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365
    return theta

# ── Chart Style ─────────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.figsize': (14, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Panel 1: Time decay curve ──────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

dte_values = np.linspace(30, 0.2, 300)
T_values = dte_values / 365  # calendar days for theta

# ATM put value over time (ES stays at 6100)
put_values = [bs_put(ES_PRICE, STRIKE, d/252, RISK_FREE, BASE_IV) for d in dte_values]

ax1.plot(dte_values, put_values, color=C_BLUE, linewidth=2.5)

# Mark key points
for dte in [30, 21, 10, 5, 1]:
    val = bs_put(ES_PRICE, STRIKE, dte/252, RISK_FREE, BASE_IV)
    ax1.plot(dte, val, 'o', color=C_RED, markersize=6, zorder=5)
    ax1.text(dte + 0.5, val + 1.5, f'{dte}d: {val:.0f}pts', fontsize=8, color=C_RED)

# Show the 1/3 - 2/3 rule
val_30 = bs_put(ES_PRICE, STRIKE, 30/252, RISK_FREE, BASE_IV)
val_15 = bs_put(ES_PRICE, STRIKE, 15/252, RISK_FREE, BASE_IV)
lost_first_half = val_30 - val_15
lost_total = val_30

ax1.annotate(f'First 15 days: lose ~{lost_first_half:.0f} pts ({lost_first_half/lost_total*100:.0f}%)',
             xy=(22, (val_30 + val_15) / 2), fontsize=9, color=C_GRAY,
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#F3F4F6', edgecolor=C_GRAY))

ax1.annotate(f'Last 15 days: lose ~{val_15:.0f} pts ({val_15/lost_total*100:.0f}%)',
             xy=(7, val_15 / 2), fontsize=9, color=C_RED,
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#FEF2F2', edgecolor=C_RED))

# Shade acceleration zone
ax1.axvspan(0, 5, alpha=0.06, color=C_RED)

ax1.set_xlabel('Days to Expiration')
ax1.set_ylabel('ATM Put Value (points)')
ax1.set_title(f'Theta Decay: ATM Put ({STRIKE} Strike)')
ax1.invert_xaxis()

# ── Panel 2: Theta across strikes ──────────────────────
es_range = np.linspace(5800, 6400, 300)
T_5d = 5 / 252

thetas = [bs_theta_put(s, STRIKE, T_5d, RISK_FREE, BASE_IV) for s in es_range]

ax2.plot(es_range, thetas, color=C_BLUE, linewidth=2.5, label='5 DTE')

# Also show 21 DTE for comparison
T_21d = 21 / 252
thetas_21 = [bs_theta_put(s, STRIKE, T_21d, RISK_FREE, BASE_IV) for s in es_range]
ax2.plot(es_range, thetas_21, color=C_GREEN, linewidth=2.5, label='21 DTE')

ax2.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax2.axhline(y=0, color='black', linewidth=0.5)

# Annotate peak theta at strike
peak_theta_5d = bs_theta_put(STRIKE, STRIKE, T_5d, RISK_FREE, BASE_IV)
ax2.annotate(f'Peak: {peak_theta_5d:.1f} pts/day\n(${peak_theta_5d * MULTIPLIER:.0f}/day)',
             xy=(STRIKE, peak_theta_5d), fontsize=9, color=C_BLUE,
             xytext=(STRIKE + 80, peak_theta_5d * 0.5),
             arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1.2))

# Annotate low theta OTM
theta_otm = bs_theta_put(6300, STRIKE, T_5d, RISK_FREE, BASE_IV)
ax2.annotate(f'Deep OTM: {theta_otm:.2f} pts/day\n(low cost to hold)',
             xy=(6300, theta_otm), fontsize=9, color=C_GRAY,
             xytext=(6200, peak_theta_5d * 0.6),
             arrowprops=dict(arrowstyle='->', color=C_GRAY, lw=1))

ax2.set_xlabel('ES Price')
ax2.set_ylabel('Theta (points/day)')
ax2.set_title(f'Theta Across Strikes ({STRIKE} Put)')
ax2.legend(loc='lower left')

fig.suptitle('Theta: The Daily Cost of Option Ownership', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('outputs/charts/theta_decay_curve.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/theta_decay_curve.png")
