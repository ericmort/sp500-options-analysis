#!/usr/bin/env python3
"""
Covered Call P&L: Long ES + short OTM call.
Shows capped upside with small premium cushion on downside.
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
CALL_STRIKE = 6200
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
call_premium = bs_call(ES_ENTRY, CALL_STRIKE, T_entry, RISK_FREE, BASE_IV)

es_range = np.linspace(5700, 6500, 600)

# Naked ES P&L
es_pnl = es_range - ES_ENTRY

# Covered call at expiration
call_payoff = -np.maximum(es_range - CALL_STRIKE, 0)  # Short call payoff
covered_call_pnl_exp = es_pnl + call_payoff + call_premium

# Covered call at 10 DTE
T_10d = 10 / 252
covered_call_pnl_10dte = np.array([
    (s - ES_ENTRY) + (call_premium - bs_call(s, CALL_STRIKE, T_10d, RISK_FREE, BASE_IV))
    for s in es_range
])

max_profit = (CALL_STRIKE - ES_ENTRY) + call_premium
effective_entry = ES_ENTRY - call_premium

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.axhline(y=0, color=C_GRAY, linewidth=0.8, linestyle='-')

# Naked ES for reference
ax.plot(es_range, es_pnl, color=C_GRAY, linewidth=1.5, linestyle='--',
        alpha=0.5, label='Naked long ES')

# Covered call
ax.plot(es_range, covered_call_pnl_exp, color=C_RED, linewidth=2.0,
        label='Covered call at expiration')
ax.plot(es_range, covered_call_pnl_10dte, color=C_BLUE, linewidth=2.5,
        label='Covered call at 10 DTE')

ax.fill_between(es_range, covered_call_pnl_exp, 0,
                where=covered_call_pnl_exp > 0, alpha=0.1, color=C_GREEN)
ax.fill_between(es_range, covered_call_pnl_exp, 0,
                where=covered_call_pnl_exp < 0, alpha=0.1, color=C_RED)

# Strike line
ax.axvline(x=CALL_STRIKE, color=C_AMBER, linewidth=1.0, linestyle=':', alpha=0.7)
ax.axvline(x=ES_ENTRY, color=C_GRAY, linewidth=0.8, linestyle=':')

# Max profit ceiling
ax.axhline(y=max_profit, color=C_GREEN, linewidth=1.0, linestyle='--', alpha=0.5)
ax.text(5710, max_profit + 3, f'Max profit: {max_profit:.0f} pts (${max_profit * MULTIPLIER:,.0f})',
        fontsize=9, color=C_GREEN, fontweight='bold')

# Premium cushion annotation
ax.annotate(f'Premium cushion: {call_premium:.0f} pts',
            xy=(effective_entry, 0), fontsize=9, color=C_AMBER,
            xytext=(effective_entry - 150, -40),
            arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1.2))

# Divergence annotation — where naked ES keeps going but covered call is flat
ax.annotate('Gains surrendered\nabove strike',
            xy=(6350, max_profit), fontsize=9, color=C_RED,
            fontweight='bold',
            xytext=(6300, max_profit - 60),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

# Labels
ax.text(CALL_STRIKE + 5, max_profit * 0.4, f'Call: {CALL_STRIKE}', fontsize=9, color=C_AMBER)
ax.text(ES_ENTRY + 5, -20, f'Entry: {ES_ENTRY}', fontsize=9, color=C_GRAY)

ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Covered Call: Long ES {ES_ENTRY} + Sell {CALL_STRIKE} Call (21 DTE)')
ax.legend(loc='upper left')

textstr = (f'Premium received: {call_premium:.0f} pts (${call_premium * MULTIPLIER:,.0f})\n'
           f'Effective entry: {effective_entry:.0f} (lowered by premium)\n'
           f'Max profit: {max_profit:.0f} pts at ES ≥ {CALL_STRIKE}\n'
           f'Downside: unlimited (small premium cushion only)')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.45, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/covered_call_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/covered_call_pnl.png")
