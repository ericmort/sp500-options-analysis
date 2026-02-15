#!/usr/bin/env python3
"""
Short Iron Condor Greek Dashboard: 4-panel chart.
Key insights: near-zero delta in center, gamma valleys at short strikes,
theta positive (earning) in the profit zone, vega negative (short vol).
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
SHORT_PUT = 6000
LONG_PUT = 5900
SHORT_CALL = 6200
LONG_CALL = 6300
BASE_IV = 0.15
RISK_FREE = 0.045
T_21D = 21 / 252
T_5D = 5 / 252

def skew_iv(K, S, base_iv=0.15):
    moneyness = (S - K) / S
    if moneyness > 0:
        return base_iv + 0.0002 * (S - K)
    return base_iv + 0.0002 * max(0, K - S) * 0.3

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
        theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T)
                 - r * K * np.exp(-r * T) * norm.cdf(d2)) / 365
    else:
        delta = norm.cdf(d1) - 1
        theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T)
                 + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365
    return {'delta': delta, 'gamma': gamma, 'theta': theta, 'vega': vega}

C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 10, 'axes.titlesize': 12, 'axes.titleweight': 'bold',
    'axes.labelsize': 10, 'lines.linewidth': 2.0,
    'legend.fontsize': 9, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5700, 6500, 400)

results = {}
for label, T in [('21 DTE', T_21D), ('5 DTE', T_5D)]:
    deltas, gammas, thetas, vegas = [], [], [], []
    for s in es_range:
        # Short iron condor: short put spread + short call spread
        # = short SHORT_PUT + long LONG_PUT + short SHORT_CALL + long LONG_CALL
        sp = bs_greeks(s, SHORT_PUT, T, RISK_FREE, skew_iv(SHORT_PUT, ES_PRICE), 'put')
        lp = bs_greeks(s, LONG_PUT, T, RISK_FREE, skew_iv(LONG_PUT, ES_PRICE), 'put')
        sc = bs_greeks(s, SHORT_CALL, T, RISK_FREE, skew_iv(SHORT_CALL, ES_PRICE), 'call')
        lc = bs_greeks(s, LONG_CALL, T, RISK_FREE, skew_iv(LONG_CALL, ES_PRICE), 'call')
        # Short = negate Greeks; long = keep
        d = -sp['delta'] + lp['delta'] - sc['delta'] + lc['delta']
        g = -sp['gamma'] + lp['gamma'] - sc['gamma'] + lc['gamma']
        t = -sp['theta'] + lp['theta'] - sc['theta'] + lc['theta']
        v = -sp['vega'] + lp['vega'] - sc['vega'] + lc['vega']
        deltas.append(d)
        gammas.append(g)
        thetas.append(t)
        vegas.append(v)
    results[label] = {
        'delta': np.array(deltas), 'gamma': np.array(gammas),
        'theta': np.array(thetas), 'vega': np.array(vegas),
    }

# ── Plot ────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(f'Short Iron Condor Greeks: {LONG_PUT}/{SHORT_PUT}P – {SHORT_CALL}/{LONG_CALL}C',
             fontsize=16, fontweight='bold', y=0.98)

strike_lines = [LONG_PUT, SHORT_PUT, SHORT_CALL, LONG_CALL]

# Panel 1: Delta
ax = axes[0, 0]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['delta'], color=color, label=label)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Delta: Near-Zero in the Profit Zone')
ax.set_ylabel('Position Delta')
ax.legend(loc='upper left')
# Shade the "quiet zone"
ax.axvspan(SHORT_PUT, SHORT_CALL, alpha=0.06, color=C_GREEN)
ax.text(ES_PRICE, ax.get_ylim()[1] * 0.85, 'Profit zone', fontsize=8,
        color=C_GREEN, ha='center', fontweight='bold')

# Panel 2: Gamma
ax = axes[0, 1]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['gamma'], color=color, label=label)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Gamma: Negative (Short Gamma Position)')
ax.set_ylabel('Position Gamma')
ax.legend(loc='lower right')
ax.annotate('Gamma risk concentrates\nat short strikes near expiry',
            xy=(SHORT_PUT, results['5 DTE']['gamma'][100]),
            fontsize=8, color=C_RED,
            xytext=(5750, results['5 DTE']['gamma'][100] * 1.5),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

# Panel 3: Theta
ax = axes[1, 0]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['theta'], color=color, label=label)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Theta: Earning Time Decay in the Center')
ax.set_ylabel('Position Theta (pts/day)')
ax.set_xlabel('ES Price')
ax.legend(loc='upper right')
ax.axvspan(SHORT_PUT, SHORT_CALL, alpha=0.06, color=C_GREEN)
ax.annotate('Positive theta =\nyou earn daily',
            xy=(ES_PRICE, results['5 DTE']['theta'][200]),
            fontsize=8, color=C_GREEN,
            xytext=(ES_PRICE + 130, results['5 DTE']['theta'][200] * 0.7),
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1))

# Panel 4: Vega
ax = axes[1, 1]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['vega'], color=color, label=label)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Vega: Short Vol (VIX Spike Hurts)')
ax.set_ylabel('Position Vega (pts per 1% IV)')
ax.set_xlabel('ES Price')
ax.legend(loc='lower right')
ax.annotate('Short vega = \nVIX spike is painful',
            xy=(ES_PRICE, results['21 DTE']['vega'][200]),
            fontsize=8, color=C_RED,
            xytext=(ES_PRICE + 130, results['21 DTE']['vega'][200] * 0.6),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig('outputs/charts/strategies/iron_condor_greeks.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/iron_condor_greeks.png")
