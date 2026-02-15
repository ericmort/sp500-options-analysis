#!/usr/bin/env python3
"""
Bull Call Spread P&L: At expiration + before expiration (10 DTE).
Mirror image of the put spread — defined risk bullish trade.
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import norm

# ── Parameters ──────────────────────────────────────────
ES_PRICE = 6100
LONG_CALL_STRIKE = 6100
SHORT_CALL_STRIKE = 6200
BASE_IV = 0.15
RISK_FREE = 0.045
MULTIPLIER = 50

def bs_call(S, K, T, r, sigma):
    if T <= 1e-10: return max(S - K, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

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
T_entry = 21 / 252
long_call_cost = bs_call(ES_PRICE, LONG_CALL_STRIKE, T_entry, RISK_FREE, BASE_IV)
short_call_credit = bs_call(ES_PRICE, SHORT_CALL_STRIKE, T_entry, RISK_FREE, BASE_IV)
net_debit = long_call_cost - short_call_credit

spread_width = SHORT_CALL_STRIKE - LONG_CALL_STRIKE
max_profit = spread_width - net_debit
max_loss = net_debit
breakeven = LONG_CALL_STRIKE + net_debit

es_range = np.linspace(5800, 6400, 600)

# At expiration
long_payoff = np.maximum(es_range - LONG_CALL_STRIKE, 0)
short_payoff = np.maximum(es_range - SHORT_CALL_STRIKE, 0)
pnl_expiration = (long_payoff - short_payoff) - net_debit

# At 10 DTE
T_10d = 10 / 252
pnl_10dte = np.array([
    bs_call(s, LONG_CALL_STRIKE, T_10d, RISK_FREE, BASE_IV) -
    bs_call(s, SHORT_CALL_STRIKE, T_10d, RISK_FREE, BASE_IV) - net_debit
    for s in es_range
])

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.axhline(y=0, color=C_GRAY, linewidth=0.8, linestyle='-')

ax.plot(es_range, pnl_expiration, color=C_RED, linewidth=2.0, label='At expiration')
ax.plot(es_range, pnl_10dte, color=C_BLUE, linewidth=2.5, label='At 10 DTE')

ax.fill_between(es_range, pnl_expiration, 0,
                where=pnl_expiration > 0, alpha=0.1, color=C_GREEN)
ax.fill_between(es_range, pnl_expiration, 0,
                where=pnl_expiration < 0, alpha=0.1, color=C_RED)

# Strike lines
ax.axvline(x=LONG_CALL_STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axvline(x=SHORT_CALL_STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Max profit / max loss lines
ax.axhline(y=max_profit, color=C_GREEN, linewidth=1.0, linestyle='--', alpha=0.5)
ax.axhline(y=-max_loss, color=C_RED, linewidth=1.0, linestyle='--', alpha=0.5)

ax.text(6210, max_profit + 2, f'Max profit: {max_profit:.0f} pts (${max_profit * MULTIPLIER:,.0f})',
        fontsize=9, color=C_GREEN, fontweight='bold')
ax.text(6210, -max_loss - 5, f'Max loss: {max_loss:.0f} pts (${max_loss * MULTIPLIER:,.0f})',
        fontsize=9, color=C_RED, fontweight='bold')

# Breakeven
ax.axvline(x=breakeven, color=C_AMBER, linewidth=1.0, linestyle='--', alpha=0.6)
ax.text(breakeven + 5, max_profit * 0.5, f'BE: {breakeven:.0f}', fontsize=9, color=C_AMBER)

# Strike labels
ax.text(LONG_CALL_STRIKE - 80, max_profit * 0.3,
        f'Long {LONG_CALL_STRIKE}C', fontsize=9, color=C_GRAY)
ax.text(SHORT_CALL_STRIKE + 5, max_profit * 0.3,
        f'Short {SHORT_CALL_STRIKE}C', fontsize=9, color=C_GRAY)

ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Bull Call Spread: Buy {LONG_CALL_STRIKE}C / Sell {SHORT_CALL_STRIKE}C (21 DTE)')
ax.legend(loc='upper left')

textstr = (f'Net debit: {net_debit:.0f} pts (${net_debit * MULTIPLIER:,.0f})\n'
           f'Spread width: {spread_width} pts\n'
           f'Risk/Reward: 1:{max_profit/max_loss:.1f}')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.60, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/call_spread_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/call_spread_pnl.png")
