#!/usr/bin/env python3
"""
Greeks Interaction: Two scenarios showing how delta, theta, and vega
combine to determine option P&L.
Scenario A: Quiet market (small move, no vol change)
Scenario B: Crash (large move, VIX spike)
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
ES_START = 6100
BASE_IV = 0.15
RISK_FREE = 0.045
MULTIPLIER = 50
T_START = 5 / 252   # 5 DTE at purchase

# Scenario A: quiet
ES_END_A = 6080       # 20-point decline
IV_END_A = 0.15       # unchanged
DAYS_PASS = 5

# Scenario B: crash
ES_END_B = 5900       # 200-point crash
IV_END_B = 0.30       # VIX doubles

# ── Pricing Functions ───────────────────────────────────
def bs_put(S, K, T, r, sigma):
    if T <= 1e-10:
        return max(K - S, 0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

# ── Chart Style ─────────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.figsize': (14, 7), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 13, 'axes.titleweight': 'bold',
    'axes.labelsize': 11, 'lines.linewidth': 2,
    'legend.fontsize': 9, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
# Initial option value
initial_value = bs_put(ES_START, STRIKE, T_START, RISK_FREE, BASE_IV)

# Scenario A: after 5 days
T_end = max(T_START - DAYS_PASS / 252, 1e-10)
value_A = bs_put(ES_END_A, STRIKE, T_end, RISK_FREE, IV_END_A)
pnl_A = value_A - initial_value

# Decompose Scenario A
# Delta effect: value change from price move alone (at original T and IV)
value_price_only_A = bs_put(ES_END_A, STRIKE, T_START, RISK_FREE, BASE_IV)
delta_effect_A = value_price_only_A - initial_value

# Theta effect: value change from time alone (at original price and IV)
value_time_only_A = bs_put(ES_START, STRIKE, T_end, RISK_FREE, BASE_IV)
theta_effect_A = value_time_only_A - initial_value

# Vega effect (residual)
vega_effect_A = pnl_A - delta_effect_A - theta_effect_A

# Scenario B: after 5 days
value_B = bs_put(ES_END_B, STRIKE, T_end, RISK_FREE, IV_END_B)
pnl_B = value_B - initial_value

# Decompose Scenario B
value_price_only_B = bs_put(ES_END_B, STRIKE, T_START, RISK_FREE, BASE_IV)
delta_effect_B = value_price_only_B - initial_value

value_time_only_B = bs_put(ES_START, STRIKE, T_end, RISK_FREE, BASE_IV)
theta_effect_B = value_time_only_B - initial_value

vega_effect_B = pnl_B - delta_effect_B - theta_effect_B

# ── Plot ────────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))

# --- Scenario A ---
components_A = ['Delta\n(price move)', 'Theta\n(time decay)', 'Vega\n(IV change)', 'NET P&L']
values_A = [delta_effect_A, theta_effect_A, vega_effect_A, pnl_A]
colors_A = [C_GREEN if v >= 0 else C_RED for v in values_A]
colors_A[-1] = C_BLUE  # NET in blue

bars_A = ax1.bar(components_A, [v * MULTIPLIER for v in values_A], color=colors_A, 
                 width=0.6, edgecolor='white', linewidth=1.5)

for bar, val in zip(bars_A, values_A):
    dollar = val * MULTIPLIER
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20 * np.sign(dollar),
             f'{val:+.1f} pts\n(${dollar:+,.0f})', ha='center', va='bottom' if dollar >= 0 else 'top',
             fontsize=9, fontweight='bold')

ax1.axhline(y=0, color='black', linewidth=0.8)
ax1.set_ylabel('P&L ($)')
ax1.set_title(f'Scenario A: Quiet Market\nES {ES_START}→{ES_END_A} (−20 pts), VIX unchanged, 5 days')
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

# Add verdict
ax1.text(0.5, 0.95, f'Theta wins. Option LOSES ${abs(pnl_A)*MULTIPLIER:,.0f}.',
         transform=ax1.transAxes, fontsize=11, color=C_RED, fontweight='bold',
         ha='center', va='top', bbox=dict(boxstyle='round,pad=0.4', facecolor='#FEF2F2', edgecolor=C_RED))

# --- Scenario B ---
components_B = ['Delta\n(price move)', 'Theta\n(time decay)', 'Vega\n(IV change)', 'NET P&L']
values_B = [delta_effect_B, theta_effect_B, vega_effect_B, pnl_B]
colors_B = [C_GREEN if v >= 0 else C_RED for v in values_B]
colors_B[-1] = C_BLUE

bars_B = ax2.bar(components_B, [v * MULTIPLIER for v in values_B], color=colors_B,
                 width=0.6, edgecolor='white', linewidth=1.5)

for bar, val in zip(bars_B, values_B):
    dollar = val * MULTIPLIER
    y_pos = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, y_pos + 80 * np.sign(dollar),
             f'{val:+.1f} pts\n(${dollar:+,.0f})', ha='center', va='bottom' if dollar >= 0 else 'top',
             fontsize=9, fontweight='bold')

ax2.axhline(y=0, color='black', linewidth=0.8)
ax2.set_ylabel('P&L ($)')
ax2.set_title(f'Scenario B: Crash\nES {ES_START}→{ES_END_B} (−200 pts), VIX 15→30, 5 days')
ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

# Add verdict
ax2.text(0.5, 0.95, f'Delta + Vega overwhelm theta.\nOption GAINS ${pnl_B*MULTIPLIER:,.0f}.',
         transform=ax2.transAxes, fontsize=11, color=C_GREEN, fontweight='bold',
         ha='center', va='top', bbox=dict(boxstyle='round,pad=0.4', facecolor='#F0FDF4', edgecolor=C_GREEN))

fig.suptitle(f'Greeks Working Together: Same {STRIKE} Put, Two Outcomes', 
             fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('outputs/charts/greeks_interaction_scenario.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/greeks_interaction_scenario.png")
print(f"\nScenario A decomposition: delta={delta_effect_A:.1f}, theta={theta_effect_A:.1f}, vega={vega_effect_A:.1f}, net={pnl_A:.1f}")
print(f"Scenario B decomposition: delta={delta_effect_B:.1f}, theta={theta_effect_B:.1f}, vega={vega_effect_B:.1f}, net={pnl_B:.1f}")
