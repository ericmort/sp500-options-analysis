#!/usr/bin/env python3
"""
Calendar Spread P&L: Buy 42 DTE put, sell 21 DTE put at same strike.
Shows the curved P&L at front-month expiration (not hockey stick).
Lighter treatment strategy — one clean chart.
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

T_SHORT = 21 / 252   # Front month (selling)
T_LONG = 42 / 252    # Back month (buying)

# ── Pricing ─────────────────────────────────────────────
def bs_put(S, K, T, r, sigma):
    if T <= 1e-10: return max(K - S, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

# ── Colors ──────────────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.figsize': (10, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
# Entry cost: pay for back month, receive for front month
long_put_cost = bs_put(ES_PRICE, STRIKE, T_LONG, RISK_FREE, BASE_IV)
short_put_credit = bs_put(ES_PRICE, STRIKE, T_SHORT, RISK_FREE, BASE_IV)
net_debit = long_put_cost - short_put_credit

es_range = np.linspace(5800, 6400, 500)

# At front-month expiration (21 DTE later):
# - Short put expires (intrinsic value only)
# - Long put still has 21 DTE remaining
T_remaining = (T_LONG - T_SHORT)  # = 21/252

pnl_at_front_exp = np.array([
    # Long put value (still has time) - short put intrinsic - net debit paid
    bs_put(s, STRIKE, T_remaining, RISK_FREE, BASE_IV)
    - max(STRIKE - s, 0)
    - net_debit
    for s in es_range
])

# Also show P&L at 10 DTE (11 days into the trade)
T_short_remaining = 10 / 252  # short put has 10 DTE left
T_long_remaining = 31 / 252   # long put has 31 DTE left

pnl_at_10d = np.array([
    bs_put(s, STRIKE, T_long_remaining, RISK_FREE, BASE_IV)
    - bs_put(s, STRIKE, T_short_remaining, RISK_FREE, BASE_IV)
    - net_debit
    for s in es_range
])

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.axhline(y=0, color=C_GRAY, linewidth=0.8, linestyle='-')

ax.plot(es_range, pnl_at_front_exp, color=C_BLUE, linewidth=2.5,
        label='At front-month expiry (21d)')
ax.plot(es_range, pnl_at_10d, color=C_AMBER, linewidth=2.0, linestyle='--',
        label='At 10 DTE (11d into trade)')

# Shade profit/loss
ax.fill_between(es_range, pnl_at_front_exp, 0,
                where=pnl_at_front_exp > 0, alpha=0.1, color=C_GREEN)
ax.fill_between(es_range, pnl_at_front_exp, 0,
                where=pnl_at_front_exp < 0, alpha=0.08, color=C_RED)

# Strike line
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')

# Max profit annotation (at the strike)
max_profit_idx = np.argmax(pnl_at_front_exp)
max_profit = pnl_at_front_exp[max_profit_idx]
ax.annotate(f'Max profit: {max_profit:.1f} pts\nat strike ({STRIKE})',
            xy=(es_range[max_profit_idx], max_profit),
            xytext=(es_range[max_profit_idx] + 80, max_profit + 3),
            fontsize=9, color=C_GREEN, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1.2))

# Max loss annotation
ax.annotate(f'Max loss: {net_debit:.1f} pts\n(net debit paid)',
            xy=(5830, -net_debit),
            xytext=(5830, -net_debit - 5),
            fontsize=9, color=C_RED, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

# Key insight annotation
ax.text(0.98, 0.05,
        'Calendar profits from\ndifferential time decay:\nfront month decays faster\nthan back month',
        transform=ax.transAxes, fontsize=9, color=C_GRAY,
        ha='right', va='bottom', style='italic',
        bbox=dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8))

# Labels
ax.set_xlabel('ES Price at Front-Month Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Calendar Put Spread: Sell {STRIKE} Put (21 DTE) + Buy {STRIKE} Put (42 DTE)')
ax.legend(loc='upper right')

# Stats box
textstr = (f'Net debit: {net_debit:.1f} pts (${net_debit * MULTIPLIER:,.0f})\n'
           f'Max profit: {max_profit:.1f} pts at strike\n'
           f'Best case: ES stays at {STRIKE}')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.98, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/calendar_spread_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/calendar_spread_pnl.png")
