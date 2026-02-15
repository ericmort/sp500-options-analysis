#!/usr/bin/env python3
"""
Long Straddle Greek Dashboard: 4-panel chart showing how each Greek
behaves across ES price for a long straddle (long call + long put, same strike).
Key insight: delta diverges from 0, gamma double-peaks, theta is a valley, vega peaks.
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
ES_PRICE = 6100
BASE_IV = 0.15
RISK_FREE = 0.045
T_21D = 21 / 252
T_5D = 5 / 252

# ── Pricing & Greeks ───────────────────────────────────
def bs_greeks(S, K, T, r, sigma, option_type='call'):
    """Returns dict with delta, gamma, theta (per day), vega (per 1% IV)."""
    if T <= 1e-10:
        intrinsic = max(S - K, 0) if option_type == 'call' else max(K - S, 0)
        d = 1.0 if (option_type == 'call' and S > K) else (-1.0 if (option_type == 'put' and S < K) else 0.0)
        return {'delta': d, 'gamma': 0.0, 'theta': 0.0, 'vega': 0.0}
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    pdf_d1 = norm.pdf(d1)
    sqrt_T = np.sqrt(T)

    gamma = pdf_d1 / (S * sigma * sqrt_T)
    vega = S * pdf_d1 * sqrt_T / 100  # per 1% IV change

    if option_type == 'call':
        delta = norm.cdf(d1)
        theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T)
                 - r * K * np.exp(-r * T) * norm.cdf(d2)) / 365
    else:
        delta = norm.cdf(d1) - 1
        theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T)
                 + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365

    return {'delta': delta, 'gamma': gamma, 'theta': theta, 'vega': vega}

# ── Color Palette ───────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

# ── Chart Style ─────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 10, 'axes.titlesize': 12, 'axes.titleweight': 'bold',
    'axes.labelsize': 10, 'lines.linewidth': 2.0,
    'legend.fontsize': 9, 'legend.framealpha': 0.9,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5800, 6400, 300)

# Compute straddle Greeks at two expirations
results = {}
for label, T in [('21 DTE', T_21D), ('5 DTE', T_5D)]:
    deltas, gammas, thetas, vegas = [], [], [], []
    for s in es_range:
        call_g = bs_greeks(s, STRIKE, T, RISK_FREE, BASE_IV, 'call')
        put_g = bs_greeks(s, STRIKE, T, RISK_FREE, BASE_IV, 'put')
        # Straddle = long call + long put → add Greeks
        deltas.append(call_g['delta'] + put_g['delta'])
        gammas.append(call_g['gamma'] + put_g['gamma'])
        thetas.append(call_g['theta'] + put_g['theta'])
        vegas.append(call_g['vega'] + put_g['vega'])
    results[label] = {
        'delta': np.array(deltas), 'gamma': np.array(gammas),
        'theta': np.array(thetas), 'vega': np.array(vegas),
    }

# ── Plot ────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(f'Long Straddle Greeks: {STRIKE} Strike (Call + Put)',
             fontsize=16, fontweight='bold', y=0.98)

# Panel 1: Delta
ax = axes[0, 0]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['delta'], color=color, label=label)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Delta: Directional Exposure')
ax.set_ylabel('Combined Delta')
ax.legend(loc='upper left')
ax.annotate('Put dominates\n(bearish delta)', xy=(5850, results['21 DTE']['delta'][25]),
            fontsize=8, color=C_BLUE, ha='center',
            xytext=(5850, results['21 DTE']['delta'][25] - 0.15),
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1))
ax.annotate('Call dominates\n(bullish delta)', xy=(6350, results['21 DTE']['delta'][-25]),
            fontsize=8, color=C_BLUE, ha='center',
            xytext=(6350, results['21 DTE']['delta'][-25] + 0.15),
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1))

# Panel 2: Gamma
ax = axes[0, 1]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['gamma'], color=color, label=label)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Gamma: Rate of Delta Change')
ax.set_ylabel('Combined Gamma')
ax.legend(loc='upper right')
ax.annotate('Gamma concentrates\nat strike near expiry',
            xy=(STRIKE, results['5 DTE']['gamma'][150]),
            fontsize=8, color=C_RED,
            xytext=(STRIKE + 100, results['5 DTE']['gamma'][150] * 0.7),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

# Panel 3: Theta
ax = axes[1, 0]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['theta'], color=color, label=label)
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Theta: Daily Time Decay (Cost)')
ax.set_ylabel('Combined Theta (pts/day)')
ax.set_xlabel('ES Price')
ax.legend(loc='lower right')
ax.annotate('Theta pain\nworst at strike',
            xy=(STRIKE, results['5 DTE']['theta'][150]),
            fontsize=8, color=C_RED,
            xytext=(STRIKE + 120, results['5 DTE']['theta'][150] * 0.6),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

# Panel 4: Vega
ax = axes[1, 1]
for label, color in [('21 DTE', C_BLUE), ('5 DTE', C_RED)]:
    ax.plot(es_range, results[label]['vega'], color=color, label=label)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.7, linestyle=':')
ax.set_title('Vega: Volatility Sensitivity')
ax.set_ylabel('Combined Vega (pts per 1% IV)')
ax.set_xlabel('ES Price')
ax.legend(loc='upper right')
ax.annotate('Long vol:\nVIX spike helps',
            xy=(STRIKE, results['21 DTE']['vega'][150]),
            fontsize=8, color=C_BLUE,
            xytext=(STRIKE + 120, results['21 DTE']['vega'][150] * 0.85),
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1))

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig('outputs/charts/strategies/straddle_greeks.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/straddle_greeks.png")
