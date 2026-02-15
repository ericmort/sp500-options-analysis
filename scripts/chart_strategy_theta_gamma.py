#!/usr/bin/env python3
"""
Theta vs Gamma Scatter Plot: Shows the fundamental trade-off.
Every strategy is either paying theta to own gamma (long vol)
or earning theta while being short gamma (short vol).
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import norm

# ── Pricing & Greeks ───────────────────────────────────
def bs_greeks(S, K, T, r, sigma, option_type='call'):
    if T <= 1e-10:
        d = 1.0 if (option_type == 'call' and S > K) else (-1.0 if (option_type == 'put' and S < K) else 0.0)
        return {'delta': d, 'gamma': 0.0, 'theta': 0.0, 'vega': 0.0}
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    pdf_d1 = norm.pdf(d1)
    sqrt_T = np.sqrt(T)
    gamma = pdf_d1 / (S * sigma * sqrt_T)
    vega = S * pdf_d1 * sqrt_T / 100
    if option_type == 'call':
        delta = norm.cdf(d1)
        theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T) - r * K * np.exp(-r * T) * norm.cdf(d2)) / 365
    else:
        delta = norm.cdf(d1) - 1
        theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T) + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365
    return {'delta': delta, 'gamma': gamma, 'theta': theta, 'vega': vega}

def skew_iv(K, S, base_iv=0.15):
    moneyness = (S - K) / S
    if moneyness > 0: return base_iv + 0.0002 * (S - K)
    return base_iv + 0.0002 * max(0, K - S) * 0.3

# ── Parameters ──────────────────────────────────────────
S = 6100
r = 0.045
T = 21 / 252
IV = 0.15

# ── Compute position Greeks at ATM for each strategy ────
def strategy_greeks(legs):
    """legs = list of (strike, type, sign, iv_override)
    sign: +1 = long, -1 = short
    """
    total = {'gamma': 0.0, 'theta': 0.0, 'vega': 0.0, 'delta': 0.0}
    for strike, otype, sign, iv in legs:
        g = bs_greeks(S, strike, T, r, iv, otype)
        for k in total:
            total[k] += sign * g[k]
    return total

strategies = []

# 1. Long Straddle
g = strategy_greeks([(6100, 'call', 1, IV), (6100, 'put', 1, IV)])
strategies.append({'name': 'Long Straddle', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#2563EB', 'marker': 'o', 'size': 200})

# 2. Long Strangle
g = strategy_greeks([(6250, 'call', 1, skew_iv(6250, S)), (5950, 'put', 1, skew_iv(5950, S))])
strategies.append({'name': 'Long Strangle', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#7C3AED', 'marker': 'o', 'size': 200})

# 3. Bear Put Spread
g = strategy_greeks([(6050, 'put', 1, skew_iv(6050, S)), (5950, 'put', -1, skew_iv(5950, S))])
strategies.append({'name': 'Put Spread', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#DC2626', 'marker': 's', 'size': 180})

# 4. Bull Call Spread
g = strategy_greeks([(6100, 'call', 1, skew_iv(6100, S)), (6200, 'call', -1, skew_iv(6200, S))])
strategies.append({'name': 'Call Spread', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#059669', 'marker': 's', 'size': 180})

# 5. Iron Condor (short)
g = strategy_greeks([
    (6000, 'put', -1, skew_iv(6000, S)), (5900, 'put', 1, skew_iv(5900, S)),
    (6200, 'call', -1, skew_iv(6200, S)), (6300, 'call', 1, skew_iv(6300, S)),
])
strategies.append({'name': 'Iron Condor', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#D97706', 'marker': 'D', 'size': 200})

# 6. Collar (long ES + long put + short call) — options portion only
g = strategy_greeks([(5800, 'put', 1, skew_iv(5800, S)), (6200, 'call', -1, skew_iv(6200, S))])
strategies.append({'name': 'Collar', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#0891B2', 'marker': '^', 'size': 200})

# 7. Covered Call (short call only — ES has no gamma/theta)
g = strategy_greeks([(6200, 'call', -1, skew_iv(6200, S))])
strategies.append({'name': 'Covered Call', 'gamma': g['gamma'], 'theta': g['theta'],
                   'color': '#BE185D', 'marker': 'v', 'size': 200})

# ── Chart Style ─────────────────────────────────────────
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.figsize': (10, 8), 'figure.facecolor': 'white',
    'axes.facecolor': 'white', 'axes.grid': True,
    'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'lines.linewidth': 2.0,
})

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

# Draw quadrant lines
ax.axhline(y=0, color='black', linewidth=1.0)
ax.axvline(x=0, color='black', linewidth=1.0)

# Scatter each strategy
for s in strategies:
    ax.scatter(s['gamma'], s['theta'], color=s['color'], marker=s['marker'],
               s=s['size'], zorder=5, edgecolors='white', linewidth=1.5)

# Label each point
offsets = {
    'Long Straddle': (10, 10),
    'Long Strangle': (10, -15),
    'Put Spread': (10, 10),
    'Call Spread': (10, -15),
    'Iron Condor': (10, 10),
    'Collar': (10, -15),
    'Covered Call': (10, 10),
}
for s in strategies:
    ox, oy = offsets.get(s['name'], (10, 5))
    ax.annotate(s['name'], xy=(s['gamma'], s['theta']),
                xytext=(ox, oy), textcoords='offset points',
                fontsize=10, fontweight='bold', color=s['color'],
                arrowprops=dict(arrowstyle='->', color=s['color'], lw=1.0, alpha=0.5))

# Quadrant labels
xlim = ax.get_xlim()
ylim = ax.get_ylim()

# Top-right: long gamma, positive theta (rare / impossible for vanilla)
ax.text(xlim[1] * 0.6, ylim[1] * 0.85, 'Long gamma\n+ Earn theta\n(the dream — rare)',
        fontsize=9, color=C_GRAY, ha='center', va='center',
        bbox=dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.7))

# Top-left: short gamma, positive theta
ax.text(xlim[0] * 0.6, ylim[1] * 0.85, 'Short gamma\n+ Earn theta\n(bet on calm)',
        fontsize=9, color='#D97706', ha='center', va='center', fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#FEF3C7', alpha=0.7))

# Bottom-right: long gamma, negative theta
ax.text(xlim[1] * 0.6, ylim[0] * 0.85, 'Long gamma\n+ Pay theta\n(bet on movement)',
        fontsize=9, color='#2563EB', ha='center', va='center', fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#DBEAFE', alpha=0.7))

# Bottom-left: short gamma, negative theta (also rare for vanilla)
ax.text(xlim[0] * 0.6, ylim[0] * 0.85, 'Short gamma\n+ Pay theta\n(worst of both)',
        fontsize=9, color=C_GRAY, ha='center', va='center',
        bbox=dict(boxstyle='round', facecolor='#F3F4F6', alpha=0.7))

# Labels
ax.set_xlabel('Position Gamma (at ES=6100)')
ax.set_ylabel('Position Theta (pts/day, at ES=6100)')
ax.set_title('The Theta/Gamma Trade-Off: Every Strategy Picks a Side')

# Subtitle
ax.text(0.5, 1.02, '21 DTE, ES=6100, VIX=15 — evaluated at current spot',
        transform=ax.transAxes, fontsize=9, color=C_GRAY, ha='center')

plt.tight_layout()
plt.savefig('outputs/charts/strategies/strategy_theta_gamma_tradeoff.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/strategy_theta_gamma_tradeoff.png")
