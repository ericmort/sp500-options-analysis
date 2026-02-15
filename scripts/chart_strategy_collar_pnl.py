#!/usr/bin/env python3
"""
Collar P&L: Long ES + long OTM put + short OTM call.
Shows the capped-ramp shape with floor and ceiling.
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import norm

# ── Parameters ──────────────────────────────────────────
ES_ENTRY = 6100
PUT_STRIKE = 5800
CALL_STRIKE = 6250
BASE_IV = 0.15
RISK_FREE = 0.045
MULTIPLIER = 50

def bs_call(S, K, T, r, sigma):
    if T <= 1e-10: return max(S - K, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

def bs_put(S, K, T, r, sigma):
    if T <= 1e-10: return max(K - S, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

def skew_iv(K, S, base_iv=0.15):
    moneyness = (S - K) / S
    if moneyness > 0:
        return base_iv + 0.0002 * (S - K)
    return base_iv + 0.0002 * max(0, K - S) * 0.3

C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'
C_PURPLE = '#7C3AED'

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
put_iv = skew_iv(PUT_STRIKE, ES_ENTRY)
call_iv = skew_iv(CALL_STRIKE, ES_ENTRY)

put_cost = bs_put(ES_ENTRY, PUT_STRIKE, T_entry, RISK_FREE, put_iv)
call_credit = bs_call(ES_ENTRY, CALL_STRIKE, T_entry, RISK_FREE, call_iv)
net_credit = call_credit - put_cost  # Positive = you receive money

es_range = np.linspace(5500, 6600, 600)

# Naked ES P&L
es_pnl = es_range - ES_ENTRY

# Collar at expiration
put_payoff = np.maximum(PUT_STRIKE - es_range, 0)  # Long put payoff
call_payoff = -np.maximum(es_range - CALL_STRIKE, 0)  # Short call payoff
collar_pnl_exp = es_pnl + put_payoff + call_payoff + net_credit

# Collar at 10 DTE
T_10d = 10 / 252
collar_pnl_10dte = np.array([
    (s - ES_ENTRY) +
    bs_put(s, PUT_STRIKE, T_10d, RISK_FREE, put_iv) - put_cost +
    (call_credit - bs_call(s, CALL_STRIKE, T_10d, RISK_FREE, call_iv))
    for s in es_range
])

max_loss = ES_ENTRY - PUT_STRIKE - net_credit
max_profit = CALL_STRIKE - ES_ENTRY + net_credit

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.axhline(y=0, color=C_GRAY, linewidth=0.8, linestyle='-')

# Naked ES for reference
ax.plot(es_range, es_pnl, color=C_GRAY, linewidth=1.5, linestyle='--',
        alpha=0.5, label='Naked long ES')

# Collar
ax.plot(es_range, collar_pnl_exp, color=C_RED, linewidth=2.0, label='Collar at expiration')
ax.plot(es_range, collar_pnl_10dte, color=C_BLUE, linewidth=2.5, label='Collar at 10 DTE')

ax.fill_between(es_range, collar_pnl_exp, 0,
                where=collar_pnl_exp > 0, alpha=0.1, color=C_GREEN)
ax.fill_between(es_range, collar_pnl_exp, 0,
                where=collar_pnl_exp < 0, alpha=0.1, color=C_RED)

# Strike lines
ax.axvline(x=PUT_STRIKE, color=C_AMBER, linewidth=1.0, linestyle=':', alpha=0.7)
ax.axvline(x=CALL_STRIKE, color=C_AMBER, linewidth=1.0, linestyle=':', alpha=0.7)
ax.axvline(x=ES_ENTRY, color=C_GRAY, linewidth=0.8, linestyle=':')

# Floor and ceiling
ax.axhline(y=-max_loss, color=C_RED, linewidth=1.0, linestyle='--', alpha=0.5)
ax.axhline(y=max_profit, color=C_GREEN, linewidth=1.0, linestyle='--', alpha=0.5)

ax.text(5510, -max_loss + 8, f'Floor: -{max_loss:.0f} pts (${max_loss * MULTIPLIER:,.0f})',
        fontsize=9, color=C_RED, fontweight='bold')
ax.text(5510, max_profit + 5, f'Ceiling: +{max_profit:.0f} pts (${max_profit * MULTIPLIER:,.0f})',
        fontsize=9, color=C_GREEN, fontweight='bold')

# Strike labels
ax.text(PUT_STRIKE + 5, -max_loss * 0.5, f'Put: {PUT_STRIKE}', fontsize=9, color=C_AMBER)
ax.text(CALL_STRIKE + 5, max_profit * 0.5, f'Call: {CALL_STRIKE}', fontsize=9, color=C_AMBER)

# Entry label
ax.text(ES_ENTRY + 5, 10, f'Entry: {ES_ENTRY}', fontsize=9, color=C_GRAY)

ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Collar: Long ES {ES_ENTRY} + Buy {PUT_STRIKE}P + Sell {CALL_STRIKE}C (21 DTE)')
ax.legend(loc='upper left')

textstr = (f'Net option credit: {net_credit:.1f} pts (${net_credit * MULTIPLIER:,.0f})\n'
           f'Max loss: {max_loss:.0f} pts | Max profit: {max_profit:.0f} pts\n'
           f'Protection starts: ES < {PUT_STRIKE} | Capped: ES > {CALL_STRIKE}')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.55, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/collar_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/collar_pnl.png")
