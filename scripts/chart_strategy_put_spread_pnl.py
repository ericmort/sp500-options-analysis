#!/usr/bin/env python3
"""
Bear Put Spread P&L: At expiration + before expiration (10 DTE).
Shows the defined risk/reward tilted rectangle.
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
LONG_PUT_STRIKE = 6100
SHORT_PUT_STRIKE = 6000
BASE_IV = 0.15
RISK_FREE = 0.045
MULTIPLIER = 50

def bs_put(S, K, T, r, sigma):
    if T <= 1e-10: return max(K - S, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

def skew_iv(K, S, base_iv=0.15):
    moneyness = (S - K) / S
    if moneyness > 0:
        return base_iv + 0.0002 * (S - K)
    return base_iv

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
long_iv = skew_iv(LONG_PUT_STRIKE, ES_PRICE)
short_iv = skew_iv(SHORT_PUT_STRIKE, ES_PRICE)

long_put_cost = bs_put(ES_PRICE, LONG_PUT_STRIKE, T_entry, RISK_FREE, long_iv)
short_put_credit = bs_put(ES_PRICE, SHORT_PUT_STRIKE, T_entry, RISK_FREE, short_iv)
net_debit = long_put_cost - short_put_credit

spread_width = LONG_PUT_STRIKE - SHORT_PUT_STRIKE
max_profit = spread_width - net_debit
max_loss = net_debit
breakeven = LONG_PUT_STRIKE - net_debit

es_range = np.linspace(5800, 6400, 600)

# At expiration
long_payoff = np.maximum(LONG_PUT_STRIKE - es_range, 0)
short_payoff = np.maximum(SHORT_PUT_STRIKE - es_range, 0)
pnl_expiration = (long_payoff - short_payoff) - net_debit

# At 10 DTE
T_10d = 10 / 252
pnl_10dte = np.array([
    bs_put(s, LONG_PUT_STRIKE, T_10d, RISK_FREE, long_iv) -
    bs_put(s, SHORT_PUT_STRIKE, T_10d, RISK_FREE, short_iv) - net_debit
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
ax.axvline(x=LONG_PUT_STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axvline(x=SHORT_PUT_STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Max profit / max loss lines
ax.axhline(y=max_profit, color=C_GREEN, linewidth=1.0, linestyle='--', alpha=0.5)
ax.axhline(y=-max_loss, color=C_RED, linewidth=1.0, linestyle='--', alpha=0.5)

ax.text(5810, max_profit + 2, f'Max profit: {max_profit:.0f} pts (${max_profit * MULTIPLIER:,.0f})',
        fontsize=9, color=C_GREEN, fontweight='bold')
ax.text(5810, -max_loss - 5, f'Max loss: {max_loss:.0f} pts (${max_loss * MULTIPLIER:,.0f})',
        fontsize=9, color=C_RED, fontweight='bold')

# Breakeven
ax.axvline(x=breakeven, color=C_AMBER, linewidth=1.0, linestyle='--', alpha=0.6)
ax.text(breakeven + 5, max_profit * 0.5, f'BE: {breakeven:.0f}', fontsize=9, color=C_AMBER)

# Strike labels
ax.text(LONG_PUT_STRIKE + 5, -max_loss * 0.5,
        f'Long {LONG_PUT_STRIKE}P', fontsize=9, color=C_GRAY)
ax.text(SHORT_PUT_STRIKE + 5, -max_loss * 0.5,
        f'Short {SHORT_PUT_STRIKE}P', fontsize=9, color=C_GRAY)

ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Bear Put Spread: Buy {LONG_PUT_STRIKE}P / Sell {SHORT_PUT_STRIKE}P (21 DTE)')
ax.legend(loc='upper right')

textstr = (f'Net debit: {net_debit:.0f} pts (${net_debit * MULTIPLIER:,.0f})\n'
           f'Spread width: {spread_width} pts\n'
           f'Risk/Reward: 1:{max_profit/max_loss:.1f}')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.98, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/put_spread_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/put_spread_pnl.png")
