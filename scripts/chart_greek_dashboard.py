#!/usr/bin/env python3
"""
Greek Dashboard — 4-panel chart showing Delta, Gamma, Theta, and Vega
for a single 6100 put at 5 DTE, across ES prices.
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
BASE_IV = 0.15
RISK_FREE = 0.045
T = 5 / 252   # 5 DTE
MULTIPLIER = 50

# ── Pricing Functions ───────────────────────────────────
def bs_greeks(S, K, T, r, sigma, option_type='put'):
    if T <= 1e-10:
        intrinsic = max(K - S, 0) if option_type == 'put' else max(S - K, 0)
        return {'delta': -1.0 if (option_type == 'put' and S < K) else 0.0,
                'gamma': 0.0, 'theta': 0.0, 'vega': 0.0}
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    pdf_d1 = norm.pdf(d1)
    sqrt_T = np.sqrt(T)

    delta = norm.cdf(d1) - 1  # put delta
    gamma = pdf_d1 / (S * sigma * sqrt_T)
    theta = (-(S * pdf_d1 * sigma) / (2 * sqrt_T)
             + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365
    vega = S * pdf_d1 * sqrt_T / 100

    return {'delta': delta, 'gamma': gamma, 'theta': theta, 'vega': vega}

# ── Chart Style ─────────────────────────────────────────
C_BLUE = '#2563EB'
C_RED = '#DC2626'
C_GREEN = '#059669'
C_AMBER = '#D97706'
C_GRAY = '#6B7280'

plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'axes.grid': True, 'grid.alpha': 0.3, 'grid.linestyle': '--',
    'font.size': 10, 'axes.titlesize': 12, 'axes.titleweight': 'bold',
    'axes.labelsize': 10, 'lines.linewidth': 2.5,
})

# ── Calculations ────────────────────────────────────────
es_range = np.linspace(5800, 6400, 300)

greeks_data = [bs_greeks(s, STRIKE, T, RISK_FREE, BASE_IV) for s in es_range]
deltas = [g['delta'] for g in greeks_data]
gammas = [g['gamma'] for g in greeks_data]
thetas = [g['theta'] for g in greeks_data]
vegas = [g['vega'] for g in greeks_data]

# ── Plot ────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Delta
ax = axes[0, 0]
ax.plot(es_range, deltas, color=C_BLUE, linewidth=2.5)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axhline(y=-0.50, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axhline(y=0, color='black', linewidth=0.5)
ax.axhline(y=-1, color='black', linewidth=0.5)
ax.set_ylabel('Delta (Δ)')
ax.set_title('Delta: Directional Exposure')
ax.annotate('ATM ≈ −0.50', xy=(STRIKE, -0.50), fontsize=9, color=C_AMBER,
            xytext=(STRIKE + 80, -0.35),
            arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1))

# Gamma
ax = axes[0, 1]
ax.plot(es_range, gammas, color=C_RED, linewidth=2.5)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.set_ylabel('Gamma (Γ per point)')
ax.set_title('Gamma: Rate of Delta Change')
ax.annotate('Peak at strike', xy=(STRIKE, max(gammas)), fontsize=9, color=C_AMBER,
            xytext=(STRIKE + 80, max(gammas) * 0.85),
            arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1))

# Theta
ax = axes[1, 0]
ax.plot(es_range, thetas, color=C_GREEN, linewidth=2.5)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.axhline(y=0, color='black', linewidth=0.5)
ax.set_xlabel('ES Price')
ax.set_ylabel('Theta (points/day)')
ax.set_title('Theta: Daily Time Decay')
ax.annotate('Most negative at strike\n(highest daily cost)', xy=(STRIKE, min(thetas)),
            fontsize=9, color=C_AMBER,
            xytext=(STRIKE + 80, min(thetas) * 0.6),
            arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1))

# Vega
ax = axes[1, 1]
ax.plot(es_range, vegas, color=C_AMBER, linewidth=2.5)
ax.axvline(x=STRIKE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.set_xlabel('ES Price')
ax.set_ylabel('Vega (pts per 1% IV)')
ax.set_title('Vega: Volatility Sensitivity')
ax.annotate('Peak at strike', xy=(STRIKE, max(vegas)), fontsize=9, color=C_BLUE,
            xytext=(STRIKE + 80, max(vegas) * 0.85),
            arrowprops=dict(arrowstyle='->', color=C_BLUE, lw=1))

fig.suptitle(f'Greek Dashboard: {STRIKE} Put at 5 DTE (IV={BASE_IV*100:.0f}%)',
             fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/charts/greek_dashboard_single_option.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/greek_dashboard_single_option.png")
