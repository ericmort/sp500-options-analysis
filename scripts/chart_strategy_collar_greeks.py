#!/usr/bin/env python3
"""
Collar Greek Dashboard: Shows how a collar modifies naked ES exposure.
Key insight: Delta goes from constant +1.00 (naked ES) to a bounded,
S-shaped profile. Gamma and theta appear where the naked ES had none.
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
PUT_STRIKE = 5800
CALL_STRIKE = 6200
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
es_range = np.linspace(5400, 6600, 400)

# Compute collar Greeks for 21 DTE (the main view)
T = T_21D
naked_delta = np.ones_like(es_range)  # ES futures delta = +1.00 always
collar_deltas, collar_gammas, collar_thetas, collar_vegas = [], [], [], []

for s in es_range:
    # Collar = long ES + long put + short call
    # ES Greeks: delta=1, gamma=0, theta=0, vega=0
    put_g = bs_greeks(s, PUT_STRIKE, T, RISK_FREE, skew_iv(PUT_STRIKE, ES_PRICE), 'put')
    call_g = bs_greeks(s, CALL_STRIKE, T, RISK_FREE, skew_iv(CALL_STRIKE, ES_PRICE), 'call')
    # Long put + short call
    collar_deltas.append(1.0 + put_g['delta'] - call_g['delta'])
    collar_gammas.append(put_g['gamma'] - call_g['gamma'])
    collar_thetas.append(put_g['theta'] - call_g['theta'])  # long put theta + short call theta
    collar_vegas.append(put_g['vega'] - call_g['vega'])

collar_deltas = np.array(collar_deltas)
collar_gammas = np.array(collar_gammas)
collar_thetas = np.array(collar_thetas)
collar_vegas = np.array(collar_vegas)

# Also compute 5 DTE for delta comparison
collar_deltas_5d = []
for s in es_range:
    put_g = bs_greeks(s, PUT_STRIKE, T_5D, RISK_FREE, skew_iv(PUT_STRIKE, ES_PRICE), 'put')
    call_g = bs_greeks(s, CALL_STRIKE, T_5D, RISK_FREE, skew_iv(CALL_STRIKE, ES_PRICE), 'call')
    collar_deltas_5d.append(1.0 + put_g['delta'] - call_g['delta'])
collar_deltas_5d = np.array(collar_deltas_5d)

# ── Plot ────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(f'Collar Greeks: Long ES + Long {PUT_STRIKE} Put + Short {CALL_STRIKE} Call',
             fontsize=16, fontweight='bold', y=0.98)

strike_lines = [PUT_STRIKE, CALL_STRIKE]

# Panel 1: Delta — the key chart
ax = axes[0, 0]
ax.plot(es_range, naked_delta, color=C_GRAY, linewidth=1.5, linestyle='--', label='Naked ES (delta=1.00)')
ax.plot(es_range, collar_deltas, color=C_BLUE, linewidth=2.5, label='Collar (21 DTE)')
ax.plot(es_range, collar_deltas_5d, color=C_RED, linewidth=2.0, label='Collar (5 DTE)')
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Delta: From Constant 1.00 to Bounded Profile')
ax.set_ylabel('Position Delta')
ax.set_ylim(-0.1, 1.3)
ax.legend(loc='center left')
ax.annotate('Put absorbs\ndownside delta',
            xy=(5600, collar_deltas_5d[50]),
            fontsize=8, color=C_RED,
            xytext=(5500, 0.5),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))
ax.annotate('Short call caps\nupside delta',
            xy=(6450, collar_deltas_5d[-50]),
            fontsize=8, color=C_RED,
            xytext=(6400, 0.5),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

# Panel 2: Gamma
ax = axes[0, 1]
ax.plot(es_range, np.zeros_like(es_range), color=C_GRAY, linewidth=1.5, linestyle='--', label='Naked ES (gamma=0)')
ax.plot(es_range, collar_gammas, color=C_BLUE, linewidth=2.5, label='Collar (21 DTE)')
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Gamma: The Collar Creates Gamma Exposure')
ax.set_ylabel('Position Gamma')
ax.legend(loc='upper right')
ax.annotate(f'Long gamma\nnear {PUT_STRIKE} put',
            xy=(PUT_STRIKE, collar_gammas[100]),
            fontsize=8, color=C_GREEN,
            xytext=(PUT_STRIKE - 200, collar_gammas[100] * 1.5),
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1))
ax.annotate(f'Short gamma\nnear {CALL_STRIKE} call',
            xy=(CALL_STRIKE, collar_gammas[300]),
            fontsize=8, color=C_RED,
            xytext=(CALL_STRIKE + 50, collar_gammas[300] * 1.5),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

# Panel 3: Theta
ax = axes[1, 0]
ax.plot(es_range, np.zeros_like(es_range), color=C_GRAY, linewidth=1.5, linestyle='--', label='Naked ES (theta=0)')
ax.plot(es_range, collar_thetas, color=C_BLUE, linewidth=2.5, label='Collar (21 DTE)')
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Theta: Time Decay Profile')
ax.set_ylabel('Position Theta (pts/day)')
ax.set_xlabel('ES Price')
ax.legend(loc='lower right')
# The collar theta is interesting — near the put it's negative (paying),
# near the call it can be positive (earning from short call)
ax.annotate('Paying theta:\nlong put decays',
            xy=(PUT_STRIKE, collar_thetas[100]),
            fontsize=8, color=C_RED,
            xytext=(PUT_STRIKE - 200, collar_thetas[100] - 0.3),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))
ax.annotate('Earning theta:\nshort call decays\nin your favor',
            xy=(CALL_STRIKE, collar_thetas[300]),
            fontsize=8, color=C_GREEN,
            xytext=(CALL_STRIKE + 80, collar_thetas[300] + 0.3),
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1))

# Panel 4: Vega
ax = axes[1, 1]
ax.plot(es_range, np.zeros_like(es_range), color=C_GRAY, linewidth=1.5, linestyle='--', label='Naked ES (vega=0)')
ax.plot(es_range, collar_vegas, color=C_BLUE, linewidth=2.5, label='Collar (21 DTE)')
ax.axhline(y=0, color=C_GRAY, linewidth=0.8)
for sk in strike_lines:
    ax.axvline(x=sk, color=C_GRAY, linewidth=0.5, linestyle=':')
ax.set_title('Vega: Volatility Sensitivity')
ax.set_ylabel('Position Vega (pts per 1% IV)')
ax.set_xlabel('ES Price')
ax.legend(loc='lower right')
ax.annotate('Long vega from put\n(VIX spike helps)',
            xy=(PUT_STRIKE, collar_vegas[100]),
            fontsize=8, color=C_GREEN,
            xytext=(PUT_STRIKE - 200, collar_vegas[100] + 1.5),
            arrowprops=dict(arrowstyle='->', color=C_GREEN, lw=1))
ax.annotate('Short vega from call\n(VIX spike hurts)',
            xy=(CALL_STRIKE, collar_vegas[300]),
            fontsize=8, color=C_RED,
            xytext=(CALL_STRIKE + 80, collar_vegas[300] - 1.5),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1))

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig('outputs/charts/strategies/collar_greeks.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/strategies/collar_greeks.png")
