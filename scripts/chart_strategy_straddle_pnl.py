#!/usr/bin/env python3
"""
Long Straddle P&L: At expiration + before expiration (10 DTE).
Shows the V-shaped payoff and how the smooth curve converges to it.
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
def bs_call(S, K, T, r, sigma):
    if T <= 1e-10:
        return max(S - K, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

def bs_put(S, K, T, r, sigma):
    if T <= 1e-10:
        return max(K - S, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

# ── Color Palette ───────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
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
T_entry = 21 / 252
call_premium = bs_call(ES_PRICE, STRIKE, T_entry, RISK_FREE, BASE_IV)
put_premium = bs_put(ES_PRICE, STRIKE, T_entry, RISK_FREE, BASE_IV)
total_premium = call_premium + put_premium

es_range = np.linspace(5800, 6400, 600)

# At expiration P&L
call_payoff_exp = np.maximum(es_range - STRIKE, 0)
put_payoff_exp = np.maximum(STRIKE - es_range, 0)
pnl_expiration = (call_payoff_exp + put_payoff_exp) - total_premium

# At 10 DTE P&L
T_10d = 10 / 252
pnl_10dte = np.array([
    bs_call(s, STRIKE, T_10d, RISK_FREE, BASE_IV) +
    bs_put(s, STRIKE, T_10d, RISK_FREE, BASE_IV) - total_premium
    for s in es_range
])

# Breakeven points
be_upper = STRIKE + total_premium
be_lower = STRIKE - total_premium

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

# Zero line
ax.axhline(y=0, color=C_GRAY, linewidth=0.8, linestyle='-')

# P&L curves
ax.plot(es_range, pnl_expiration, color=C_RED, linewidth=2.0, label='At expiration')
ax.plot(es_range, pnl_10dte, color=C_BLUE, linewidth=2.5, label='At 10 DTE')

# Shade profit/loss at expiration
ax.fill_between(es_range, pnl_expiration, 0,
                where=pnl_expiration > 0, alpha=0.1, color=C_GREEN)
ax.fill_between(es_range, pnl_expiration, 0,
                where=pnl_expiration < 0, alpha=0.1, color=C_RED)

# Strike line
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Breakeven markers
ax.axvline(x=be_upper, color=C_AMBER, linewidth=1.0, linestyle='--', alpha=0.6)
ax.axvline(x=be_lower, color=C_AMBER, linewidth=1.0, linestyle='--', alpha=0.6)
ax.text(be_upper + 5, 20, f'BE: {be_upper:.0f}', fontsize=9, color=C_AMBER)
ax.text(be_lower - 75, 20, f'BE: {be_lower:.0f}', fontsize=9, color=C_AMBER)

# Max loss annotation
ax.annotate(f'Max loss: {total_premium:.0f} pts (${total_premium * MULTIPLIER:,.0f})',
            xy=(STRIKE, -total_premium), fontsize=10, color=C_RED,
            fontweight='bold',
            xytext=(STRIKE + 80, -total_premium - 20),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

# Labels
ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Long Straddle: Buy {STRIKE} Call + {STRIKE} Put (21 DTE, IV={BASE_IV*100:.0f}%)')
ax.legend(loc='upper right')

# Add text box with key stats
textstr = (f'Premium paid: {total_premium:.0f} pts (${total_premium * MULTIPLIER:,.0f})\n'
           f'Breakeven: ES < {be_lower:.0f} or ES > {be_upper:.0f}\n'
           f'Max loss at strike: {total_premium:.0f} pts')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.98, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/straddle_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/straddle_pnl.png")
