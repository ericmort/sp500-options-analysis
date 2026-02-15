#!/usr/bin/env python3
"""
Put and Call Payoff at Expiration — the classic "hockey stick" diagrams.
Shows long put and long call payoff profiles at expiration.
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ── Parameters ──────────────────────────────────────────
STRIKE = 6100
PREMIUM_PUT = 25      # points paid for the put
PREMIUM_CALL = 25     # points paid for the call
MULTIPLIER = 50

# ── Color Palette ───────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_GRAY = '#6B7280'
C_AMBER = '#D97706'

# ── Chart Style ─────────────────────────────────────────
plt.rcParams.update({
    'figure.figsize': (14, 6), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.5,
    'legend.fontsize': 10, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5700, 6500, 500)

# Long Put P&L at expiration
put_payoff = np.maximum(STRIKE - es_range, 0) - PREMIUM_PUT
put_payoff_dollar = put_payoff * MULTIPLIER

# Long Call P&L at expiration
call_payoff = np.maximum(es_range - STRIKE, 0) - PREMIUM_CALL
call_payoff_dollar = call_payoff * MULTIPLIER

# ── Plot ────────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# --- Long Put ---
ax1.plot(es_range, put_payoff_dollar, color=C_BLUE, linewidth=2.5)
ax1.axhline(y=0, color='black', linewidth=0.8)
ax1.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Shade profit/loss
ax1.fill_between(es_range, put_payoff_dollar, 0, where=(put_payoff_dollar >= 0),
                 color=C_GREEN, alpha=0.1)
ax1.fill_between(es_range, put_payoff_dollar, 0, where=(put_payoff_dollar < 0),
                 color=C_RED, alpha=0.1)

# Max loss line
max_loss_put = -PREMIUM_PUT * MULTIPLIER
ax1.axhline(y=max_loss_put, color=C_RED, linewidth=1, linestyle=':', alpha=0.6)

# Breakeven
breakeven_put = STRIKE - PREMIUM_PUT
ax1.plot(breakeven_put, 0, 'o', color=C_AMBER, markersize=8, zorder=5)
ax1.annotate(f'Breakeven: {breakeven_put}', xy=(breakeven_put, 0),
             xytext=(breakeven_put + 50, 2000), fontsize=9, color=C_AMBER,
             arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1.2))

# Annotations
ax1.annotate(f'Max loss: ${max_loss_put:,.0f}\n(premium paid)',
             xy=(6300, max_loss_put), fontsize=9, color=C_RED,
             xytext=(6250, max_loss_put - 3000),
             arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

ax1.annotate(f'Strike: {STRIKE}', xy=(STRIKE, -500), fontsize=9, color=C_GRAY,
             xytext=(STRIKE + 60, -3500),
             arrowprops=dict(arrowstyle='->', color=C_GRAY, lw=1))

ax1.set_xlabel('ES Price at Expiration')
ax1.set_ylabel('Profit / Loss ($)')
ax1.set_title(f'Long Put at Expiration (Strike {STRIKE})')
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax1.set_ylim(-3000, 15000)

# --- Long Call ---
ax2.plot(es_range, call_payoff_dollar, color=C_AMBER, linewidth=2.5)
ax2.axhline(y=0, color='black', linewidth=0.8)
ax2.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')

# Shade profit/loss
ax2.fill_between(es_range, call_payoff_dollar, 0, where=(call_payoff_dollar >= 0),
                 color=C_GREEN, alpha=0.1)
ax2.fill_between(es_range, call_payoff_dollar, 0, where=(call_payoff_dollar < 0),
                 color=C_RED, alpha=0.1)

# Max loss line
max_loss_call = -PREMIUM_CALL * MULTIPLIER
ax2.axhline(y=max_loss_call, color=C_RED, linewidth=1, linestyle=':', alpha=0.6)

# Breakeven
breakeven_call = STRIKE + PREMIUM_CALL
ax2.plot(breakeven_call, 0, 'o', color=C_AMBER, markersize=8, zorder=5)
ax2.annotate(f'Breakeven: {breakeven_call}', xy=(breakeven_call, 0),
             xytext=(breakeven_call + 50, 2000), fontsize=9, color=C_AMBER,
             arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1.2))

ax2.annotate(f'Max loss: ${max_loss_call:,.0f}\n(premium paid)',
             xy=(5850, max_loss_call), fontsize=9, color=C_RED,
             xytext=(5780, max_loss_call - 3000),
             arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

ax2.annotate(f'Strike: {STRIKE}', xy=(STRIKE, -500), fontsize=9, color=C_GRAY,
             xytext=(STRIKE - 200, -3500),
             arrowprops=dict(arrowstyle='->', color=C_GRAY, lw=1))

ax2.set_xlabel('ES Price at Expiration')
ax2.set_ylabel('Profit / Loss ($)')
ax2.set_title(f'Long Call at Expiration (Strike {STRIKE})')
ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax2.set_ylim(-3000, 15000)

fig.suptitle('Option Payoff at Expiration: The Hockey Stick', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('outputs/charts/put_call_payoff_at_expiration.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/put_call_payoff_at_expiration.png")
