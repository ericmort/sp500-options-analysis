#!/usr/bin/env python3
"""
Short Iron Condor P&L: At expiration + before expiration (10 DTE).
Shows the "mesa" shape — flat profit zone with defined loss wings.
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
# Short put spread (bull put spread)
SHORT_PUT = 6000
LONG_PUT = 5900
# Short call spread (bear call spread)
SHORT_CALL = 6200
LONG_CALL = 6300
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

# Put spread credit
short_put_premium = bs_put(ES_PRICE, SHORT_PUT, T_entry, RISK_FREE, skew_iv(SHORT_PUT, ES_PRICE))
long_put_premium = bs_put(ES_PRICE, LONG_PUT, T_entry, RISK_FREE, skew_iv(LONG_PUT, ES_PRICE))
put_spread_credit = short_put_premium - long_put_premium

# Call spread credit
short_call_premium = bs_call(ES_PRICE, SHORT_CALL, T_entry, RISK_FREE, skew_iv(SHORT_CALL, ES_PRICE))
long_call_premium = bs_call(ES_PRICE, LONG_CALL, T_entry, RISK_FREE, skew_iv(LONG_CALL, ES_PRICE))
call_spread_credit = short_call_premium - long_call_premium

total_credit = put_spread_credit + call_spread_credit
spread_width = SHORT_PUT - LONG_PUT  # = 100
max_loss = spread_width - total_credit

es_range = np.linspace(5700, 6500, 600)

# At expiration
put_spread_payoff = np.minimum(np.maximum(SHORT_PUT - es_range, 0) - np.maximum(LONG_PUT - es_range, 0), 0)
call_spread_payoff = np.minimum(np.maximum(es_range - SHORT_CALL, 0) - np.maximum(es_range - LONG_CALL, 0), 0)
# We sold spreads, so we add payoff + credit
pnl_expiration = -(np.maximum(SHORT_PUT - es_range, 0) - np.maximum(LONG_PUT - es_range, 0)) \
                 -(np.maximum(es_range - SHORT_CALL, 0) - np.maximum(es_range - LONG_CALL, 0)) \
                 + total_credit

# At 10 DTE
T_10d = 10 / 252
pnl_10dte = np.array([
    # Short put spread value
    -(bs_put(s, SHORT_PUT, T_10d, RISK_FREE, skew_iv(SHORT_PUT, ES_PRICE))
      - bs_put(s, LONG_PUT, T_10d, RISK_FREE, skew_iv(LONG_PUT, ES_PRICE)))
    # Short call spread value
    -(bs_call(s, SHORT_CALL, T_10d, RISK_FREE, skew_iv(SHORT_CALL, ES_PRICE))
      - bs_call(s, LONG_CALL, T_10d, RISK_FREE, skew_iv(LONG_CALL, ES_PRICE)))
    + total_credit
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
for strike in [LONG_PUT, SHORT_PUT, SHORT_CALL, LONG_CALL]:
    ax.axvline(x=strike, color=C_GRAY, linewidth=0.7, linestyle=':')

# Max profit / max loss
ax.axhline(y=total_credit, color=C_GREEN, linewidth=1.0, linestyle='--', alpha=0.5)
ax.axhline(y=-max_loss, color=C_RED, linewidth=1.0, linestyle='--', alpha=0.5)

ax.text(6050, total_credit + 2, f'Max profit: {total_credit:.0f} pts (${total_credit * MULTIPLIER:,.0f})',
        fontsize=9, color=C_GREEN, fontweight='bold')
ax.text(5710, -max_loss - 5, f'Max loss: {max_loss:.0f} pts (${max_loss * MULTIPLIER:,.0f})',
        fontsize=9, color=C_RED, fontweight='bold')

# Profit zone annotation
ax.annotate('', xy=(SHORT_PUT, total_credit + 6),
            xytext=(SHORT_CALL, total_credit + 6),
            arrowprops=dict(arrowstyle='<->', color=C_GREEN, lw=1.5))
ax.text((SHORT_PUT + SHORT_CALL) / 2, total_credit + 8,
        'Profit zone', fontsize=9, color=C_GREEN, ha='center', fontweight='bold')

# Wing labels
ax.text(LONG_PUT - 5, -max_loss * 0.5, f'{LONG_PUT}', fontsize=8, color=C_GRAY, ha='right')
ax.text(SHORT_PUT + 3, -max_loss * 0.5, f'{SHORT_PUT}', fontsize=8, color=C_GRAY)
ax.text(SHORT_CALL + 3, -max_loss * 0.5, f'{SHORT_CALL}', fontsize=8, color=C_GRAY)
ax.text(LONG_CALL + 3, -max_loss * 0.5, f'{LONG_CALL}', fontsize=8, color=C_GRAY)

ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Short Iron Condor: {LONG_PUT}/{SHORT_PUT}P - {SHORT_CALL}/{LONG_CALL}C (21 DTE)')
ax.legend(loc='lower right')

textstr = (f'Total credit: {total_credit:.0f} pts (${total_credit * MULTIPLIER:,.0f})\n'
           f'Risk/Reward: {max_loss/total_credit:.1f}:1\n'
           f'Profit zone: {SHORT_PUT}–{SHORT_CALL} ({SHORT_CALL-SHORT_PUT} pts wide)')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.40, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/iron_condor_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/iron_condor_pnl.png")
