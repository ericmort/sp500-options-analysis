#!/usr/bin/env python3
"""
Long Strangle P&L: At expiration + before expiration (10 DTE).
Shows the flat-bottomed valley (dead zone) between the OTM strikes.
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
CALL_STRIKE = 6200
PUT_STRIKE = 6000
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

# Put skew for OTM put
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
call_iv = skew_iv(CALL_STRIKE, ES_PRICE)
put_iv = skew_iv(PUT_STRIKE, ES_PRICE)

call_premium = bs_call(ES_PRICE, CALL_STRIKE, T_entry, RISK_FREE, call_iv)
put_premium = bs_put(ES_PRICE, PUT_STRIKE, T_entry, RISK_FREE, put_iv)
total_premium = call_premium + put_premium

es_range = np.linspace(5700, 6500, 600)

# At expiration
call_payoff_exp = np.maximum(es_range - CALL_STRIKE, 0)
put_payoff_exp = np.maximum(PUT_STRIKE - es_range, 0)
pnl_expiration = (call_payoff_exp + put_payoff_exp) - total_premium

# At 10 DTE
T_10d = 10 / 252
pnl_10dte = np.array([
    bs_call(s, CALL_STRIKE, T_10d, RISK_FREE, call_iv) +
    bs_put(s, PUT_STRIKE, T_10d, RISK_FREE, put_iv) - total_premium
    for s in es_range
])

be_upper = CALL_STRIKE + total_premium
be_lower = PUT_STRIKE - total_premium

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
ax.axvline(x=PUT_STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axvline(x=CALL_STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.text(PUT_STRIKE + 5, max(pnl_expiration) * 0.8, f'Put: {PUT_STRIKE}', fontsize=9, color=C_GRAY)
ax.text(CALL_STRIKE + 5, max(pnl_expiration) * 0.8, f'Call: {CALL_STRIKE}', fontsize=9, color=C_GRAY)

# Dead zone annotation
ax.annotate('', xy=(PUT_STRIKE, -total_premium - 5),
            xytext=(CALL_STRIKE, -total_premium - 5),
            arrowprops=dict(arrowstyle='<->', color=C_AMBER, lw=1.5))
ax.text((PUT_STRIKE + CALL_STRIKE) / 2, -total_premium - 10,
        '"Dead zone" — max loss', fontsize=9, color=C_AMBER, ha='center')

# Breakevens
ax.axvline(x=be_upper, color=C_AMBER, linewidth=1.0, linestyle='--', alpha=0.6)
ax.axvline(x=be_lower, color=C_AMBER, linewidth=1.0, linestyle='--', alpha=0.6)
ax.text(be_upper + 5, 15, f'BE: {be_upper:.0f}', fontsize=9, color=C_AMBER)
ax.text(be_lower - 80, 15, f'BE: {be_lower:.0f}', fontsize=9, color=C_AMBER)

ax.set_xlabel('ES Price at Expiration')
ax.set_ylabel('P&L (points)')
ax.set_title(f'Long Strangle: Buy {CALL_STRIKE} Call + {PUT_STRIKE} Put (21 DTE)')
ax.legend(loc='upper right')

textstr = (f'Premium paid: {total_premium:.0f} pts (${total_premium * MULTIPLIER:,.0f})\n'
           f'Dead zone: {PUT_STRIKE}–{CALL_STRIKE} ({CALL_STRIKE - PUT_STRIKE} pts wide)\n'
           f'Breakeven: ES < {be_lower:.0f} or ES > {be_upper:.0f}')
props = dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.8)
ax.text(0.02, 0.98, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('outputs/charts/strategies/strangle_pnl.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/strangle_pnl.png")
