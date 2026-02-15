#!/usr/bin/env python3
"""
Strategy Risk/Reward Comparison: Horizontal bar chart comparing all 7 full-treatment
strategies on max loss, max profit, breakeven range, and risk/reward ratio.
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import norm

# ── Pricing Functions ───────────────────────────────────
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
    if moneyness > 0: return base_iv + 0.0002 * (S - K)
    return base_iv + 0.0002 * max(0, K - S) * 0.3

# ── Parameters ──────────────────────────────────────────
S = 6100
r = 0.045
T = 21 / 252
IV = 0.15
M = 50  # multiplier

# ── Calculate strategy metrics ──────────────────────────
strategies = []

# 1. Long Straddle: buy 6100 call + 6100 put
call_prem = bs_call(S, 6100, T, r, IV)
put_prem = bs_put(S, 6100, T, r, IV)
total = call_prem + put_prem
strategies.append({
    'name': 'Long Straddle',
    'max_loss': total,
    'max_profit': None,  # unlimited
    'max_profit_display': 300,  # for display purposes
    'direction': 'Long vol',
    'color': '#2563EB',
})

# 2. Long Strangle: buy 5950 put + 6250 call
put_prem = bs_put(S, 5950, T, r, skew_iv(5950, S))
call_prem = bs_call(S, 6250, T, r, skew_iv(6250, S))
total = call_prem + put_prem
strategies.append({
    'name': 'Long Strangle',
    'max_loss': total,
    'max_profit': None,
    'max_profit_display': 300,
    'direction': 'Long vol',
    'color': '#7C3AED',
})

# 3. Put Spread: buy 6050 put, sell 5950 put
long_p = bs_put(S, 6050, T, r, skew_iv(6050, S))
short_p = bs_put(S, 5950, T, r, skew_iv(5950, S))
debit = long_p - short_p
strategies.append({
    'name': 'Put Spread\n(Bear)',
    'max_loss': debit,
    'max_profit': 100 - debit,
    'max_profit_display': 100 - debit,
    'direction': 'Bearish',
    'color': '#DC2626',
})

# 4. Call Spread: buy 6100 call, sell 6200 call
long_c = bs_call(S, 6100, T, r, skew_iv(6100, S))
short_c = bs_call(S, 6200, T, r, skew_iv(6200, S))
debit = long_c - short_c
strategies.append({
    'name': 'Call Spread\n(Bull)',
    'max_loss': debit,
    'max_profit': 100 - debit,
    'max_profit_display': 100 - debit,
    'direction': 'Bullish',
    'color': '#059669',
})

# 5. Iron Condor: sell 6000/5900 put spread + sell 6200/6300 call spread
sp = bs_put(S, 6000, T, r, skew_iv(6000, S))
lp = bs_put(S, 5900, T, r, skew_iv(5900, S))
sc = bs_call(S, 6200, T, r, skew_iv(6200, S))
lc = bs_call(S, 6300, T, r, skew_iv(6300, S))
credit = (sp - lp) + (sc - lc)
strategies.append({
    'name': 'Iron Condor',
    'max_loss': 100 - credit,
    'max_profit': credit,
    'max_profit_display': credit,
    'direction': 'Short vol',
    'color': '#D97706',
})

# 6. Collar: long ES + long 5800 put + short 6200 call
put_cost = bs_put(S, 5800, T, r, skew_iv(5800, S))
call_credit = bs_call(S, 6200, T, r, skew_iv(6200, S))
net_cost = put_cost - call_credit
strategies.append({
    'name': 'Collar',
    'max_loss': (S - 5800) + net_cost,
    'max_profit': (6200 - S) - net_cost,
    'max_profit_display': (6200 - S) - net_cost,
    'direction': 'Hedged long',
    'color': '#0891B2',
})

# 7. Covered Call (Overwrite): long ES + short 6200 call
call_credit = bs_call(S, 6200, T, r, skew_iv(6200, S))
strategies.append({
    'name': 'Covered Call',
    'max_loss': None,  # unlimited downside (like ES)
    'max_loss_display': 300,
    'max_profit': (6200 - S) + call_credit,
    'max_profit_display': (6200 - S) + call_credit,
    'direction': 'Biased long',
    'color': '#BE185D',
})

# ── Chart Style ─────────────────────────────────────────
C_RED = '#DC2626'
C_GREEN = '#059669'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 10, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 11, 'lines.linewidth': 2.0,
    'legend.fontsize': 9,
})

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 8))

y_pos = np.arange(len(strategies))
bar_height = 0.35

# Max loss bars (left side, red)
max_losses = []
loss_labels = []
for s in strategies:
    if s['max_loss'] is None:
        max_losses.append(s.get('max_loss_display', 300))
        loss_labels.append('Unlimited*')
    else:
        max_losses.append(s['max_loss'])
        loss_labels.append(f"{s['max_loss']:.0f} pts (${s['max_loss']*M:,.0f})")

# Max profit bars (right side, green)
max_profits = []
profit_labels = []
for s in strategies:
    if s['max_profit'] is None:
        max_profits.append(s.get('max_profit_display', 300))
        profit_labels.append('Unlimited*')
    else:
        max_profits.append(s['max_profit_display'])
        profit_labels.append(f"{s['max_profit_display']:.0f} pts (${s['max_profit_display']*M:,.0f})")

# Draw bars
bars_loss = ax.barh(y_pos + bar_height/2, [-x for x in max_losses], bar_height,
                     color=C_RED, alpha=0.7, edgecolor=C_RED, linewidth=0.5)
bars_profit = ax.barh(y_pos - bar_height/2, max_profits, bar_height,
                       color=C_GREEN, alpha=0.7, edgecolor=C_GREEN, linewidth=0.5)

# Hatch unlimited bars
for i, s in enumerate(strategies):
    if s['max_loss'] is None:
        bars_loss[i].set_hatch('///')
        bars_loss[i].set_alpha(0.4)
    if s['max_profit'] is None:
        bars_profit[i].set_hatch('///')
        bars_profit[i].set_alpha(0.4)

# Labels on bars
for i, (loss_lbl, profit_lbl) in enumerate(zip(loss_labels, profit_labels)):
    ax.text(-max_losses[i] - 5, y_pos[i] + bar_height/2, loss_lbl,
            va='center', ha='right', fontsize=8, color=C_RED, fontweight='bold')
    ax.text(max_profits[i] + 5, y_pos[i] - bar_height/2, profit_lbl,
            va='center', ha='left', fontsize=8, color=C_GREEN, fontweight='bold')

# Strategy names and direction
ax.set_yticks(y_pos)
ax.set_yticklabels([s['name'] for s in strategies], fontsize=10, fontweight='bold')

# Direction labels
for i, s in enumerate(strategies):
    ax.text(-5, y_pos[i], s['direction'], va='center', ha='right',
            fontsize=7, color=C_GRAY, style='italic')

# Center line
ax.axvline(x=0, color='black', linewidth=1.2)

# Labels
ax.set_xlabel('Points (ES × $50/pt)', fontsize=11)
ax.set_title('Strategy Risk/Reward Comparison (21 DTE, ES=6100, VIX=15)',
             fontsize=14, fontweight='bold')

# Legend
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor=C_RED, alpha=0.7, label='Max Loss'),
    Patch(facecolor=C_GREEN, alpha=0.7, label='Max Profit'),
    Patch(facecolor='white', edgecolor=C_GRAY, hatch='///', label='Unlimited (300 pts shown)'),
]
ax.legend(handles=legend_elements, loc='lower right', fontsize=9)

# Invert y axis so first strategy is on top
ax.invert_yaxis()

# Clean up x-axis
ax.set_xlim(-350, 350)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{abs(x):.0f}'))

# Add "← LOSS" and "PROFIT →" labels
ax.text(-175, -0.8, '← MAX LOSS', ha='center', fontsize=10, color=C_RED, fontweight='bold')
ax.text(175, -0.8, 'MAX PROFIT →', ha='center', fontsize=10, color=C_GREEN, fontweight='bold')

# Note
fig.text(0.5, 0.01, '* Hatched bars = unlimited risk/reward (300 pts shown for scale). All values at expiration.',
         ha='center', fontsize=8, color=C_GRAY, style='italic')

plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig('outputs/charts/strategies/strategy_risk_reward_comparison.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/strategy_risk_reward_comparison.png")
