#!/usr/bin/env python3
"""
Volatility Skew — Implied Volatility Smile Across Strikes
Shows how deep OTM puts trade at elevated IV (the put skew).
"""
import os
os.environ['MPLCONFIGDIR'] = '/tmp/mpl_config'

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ── Parameters ──────────────────────────────────────────
ES_PRICE = 6100
BASE_IV = 0.15  # ATM IV

# ── Skew Model ──────────────────────────────────────────
def skew_iv(K, S=ES_PRICE, base_iv=BASE_IV, skew_strength=0.0002):
    """Model implied volatility with put skew."""
    moneyness = (S - K) / S  # positive for OTM puts
    if K < S:  # OTM put
        return base_iv + skew_strength * (S - K)
    elif K > S:  # OTM call
        return base_iv + skew_strength * (K - S) * 0.25  # mild call skew
    else:
        return base_iv

# ── Chart Style ─────────────────────────────────────────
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
strikes = np.linspace(5500, 6700, 400)
ivs = [skew_iv(k) * 100 for k in strikes]  # in percentage

# ── Plot ────────────────────────────────────────────────
fig, ax = plt.subplots()

ax.plot(strikes, ivs, color=C_BLUE, linewidth=2.5)

# ATM reference
ax.axvline(x=ES_PRICE, color=C_GRAY, linewidth=0.8, linestyle=':')
ax.plot(ES_PRICE, BASE_IV * 100, 'o', color=C_AMBER, markersize=8, zorder=5)
ax.annotate(f'ATM: {BASE_IV*100:.0f}% IV', xy=(ES_PRICE, BASE_IV * 100),
            fontsize=9, color=C_AMBER,
            xytext=(ES_PRICE + 80, BASE_IV * 100 + 1),
            arrowprops=dict(arrowstyle='->', color=C_AMBER, lw=1.2))

# Deep OTM put zone
iv_5800 = skew_iv(5800) * 100
ax.plot(5800, iv_5800, 'o', color=C_RED, markersize=8, zorder=5)
ax.annotate(f'300 pts OTM: {iv_5800:.0f}% IV\n(2× ATM — the "disaster put" zone)',
            xy=(5800, iv_5800), fontsize=9, color=C_RED,
            xytext=(5600, iv_5800 - 3),
            arrowprops=dict(arrowstyle='->', color=C_RED, lw=1.2))

# Shade the put skew zone
ax.axvspan(5500, ES_PRICE, alpha=0.04, color=C_RED)
ax.text(5750, min(ivs) + 1, 'Put skew zone\n(elevated IV for OTM puts)',
        fontsize=9, color=C_RED, ha='center')

# Shade the call side
ax.axvspan(ES_PRICE, 6700, alpha=0.04, color=C_GREEN)
ax.text(6400, min(ivs) + 1, 'Call side\n(mild skew)',
        fontsize=9, color=C_GREEN, ha='center')

# Why skew exists
ax.text(5550, max(ivs) - 2,
        'Put skew exists because:\n• Structural demand for crash protection\n• Institutions buy puts, pushing up IV\n• Makes deep OTM puts 2–3× "fair" price',
        fontsize=8, color=C_GRAY, verticalalignment='top',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#F3F4F6', edgecolor=C_GRAY))

ax.set_xlabel('Strike Price')
ax.set_ylabel('Implied Volatility (%)')
ax.set_title(f'Volatility Skew: IV Across Strikes (ES at {ES_PRICE})')

plt.tight_layout()
plt.savefig('outputs/charts/volatility_skew.png', dpi=150,
            bbox_inches='tight', facecolor='white', edgecolor='none')
plt.close()
print("Chart saved to outputs/charts/volatility_skew.png")
