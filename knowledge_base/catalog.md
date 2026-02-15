# Knowledge Base Catalog

**Last Updated**: 2026-02-15  
**Catalog Version**: 4.0  

---

## Purpose

This catalog provides a searchable index of all documents in the knowledge base. Agents should consult this catalog first when beginning research to understand available resources.

---

## Document Organization

### Primary Documents
**Location**: `/knowledge_base/primary/`

Core reference materials that serve as authoritative sources for market structure analysis.

### Supplementary Documents
**Location**: `/knowledge_base/supplementary/`

Additional research materials, reports, and reference documents that complement primary sources.

---

## Primary Documents

### 1. SPX Options Market Structure

**Filename**: `SPX_OPTIONS_MARKET_STRUCTURE.md`  
**Location**: `/knowledge_base/primary/SPX_OPTIONS_MARKET_STRUCTURE.md`  
**Type**: Market structure analysis  
**Topics**: SPX options, ES futures, market participants, trading strategies  
**Date Created**: [Original - likely 2023]  
**Last Updated**: Unknown  
**Status**: Active - Primary reference  

**Scope**:
- Comprehensive analysis of S&P 500 options market
- Seven market participant categories with strategies and motivations
- Volume breakdowns and market share estimates
- Integration between SPX options and ES futures
- 0DTE phenomenon and market dynamics
- Data sources and trading implications

**Key Sections**:
1. Overview (lines 1-5)
2. Market Participants by Segment (lines 8-192)
   - Market Makers / Dealers (lines 10-37)
   - Institutional Asset Managers (lines 40-64)
   - Volatility Traders / Hedge Funds (lines 67-92)
   - Retail / Individual Investors (lines 94-120)
   - Structured Products Issuers (lines 122-147)
   - Corporate Treasury / Buyback Desks (lines 149-168)
   - Systematic / Quantitative Funds (lines 171-192)
3. Integration: SPX Options ↔ ES Futures (lines 194-235)
4. Key Market Dynamics (lines 237-261)
5. Estimated Daily Volume Breakdown (lines 263-281)
6. Practical Implications for Traders (lines 283-300)
7. Data Sources & Tools (lines 302-320)
8. Conclusion (lines 322-333)

**Best Used For**:
- Understanding market participant types and behaviors
- Volume estimates and market share data
- Hedging mechanics and feedback loops
- 0DTE options market structure
- ES futures integration with options flows
- Starting point for almost any SPX market structure question

**Limitations**:
- Date unknown (likely 2023), requires validation of current data
- Volume estimates are ranges, not exact figures
- Participant breakdowns are industry estimates, not official
- May not reflect very recent developments (2024+)

**Cross-Reference Requirements**:
- Volume data should be validated with current CBOE/CME statistics
- Market share percentages should be checked against recent industry reports
- 0DTE trends should be updated with latest data
- Any data >6 months old should be cross-referenced

---

### 2. SPX Options Market Structure Full Analysis

**Filename**: `SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md`  
**Location**: `/SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md` (project root)  
**Type**: Market structure analysis (expanded prose)  
**Topics**: SPX options, ES futures, market participants, trading strategies, dealer dynamics, 0DTE  
**Date Created**: 2026-02  
**Last Updated**: 2026-02  
**Status**: Active - Primary reference  
**Lines**: ~523  

**Scope**:
- Full prose expansion of the bullet-point SPX_OPTIONS_MARKET_STRUCTURE.md
- Deep treatment of all 7 market participant segments with motivations, strategies, and ES impact
- SPX↔ES integration mechanics explained in narrative form
- Key market dynamics with practical examples
- Volume breakdowns and market share estimates with context

**Best Used For**:
- Deep understanding of any market participant category
- Understanding the "why" behind market structure phenomena
- Connecting options market dynamics to ES futures price action
- Comprehensive onboarding for someone new to SPX/ES market structure

**Cross-References**:
- Expands on: SPX_OPTIONS_MARKET_STRUCTURE.md (the original bullet-point source)
- Referenced by: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md

---

### 3. Options Strategy Primer for ES Traders

**Filename**: `OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md`  
**Location**: `/OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md` (project root)  
**Type**: Strategy reference / educational  
**Topics**: Greeks intuition, options structures, straddles, strangles, spreads, iron condors, collars, calendars, dispersion, variance swaps, gamma scalping, ES flow signatures  
**Date Created**: 2026-02  
**Last Updated**: 2026-02  
**Status**: Active - Primary reference  
**Lines**: ~695  

**Scope**:
- Greeks intuition guide (delta, gamma, theta, vega) written for futures traders
- 11 non-basic options structures with construction, Greek profiles, ES flow signatures
- "What to watch for" sections connecting each strategy to observable ES behavior
- Quick-reference cheat sheet
- Three ES regimes framework (trending, range-bound, volatile)

**Key Sections**:
- Greeks Intuition Guide
- Structures: Straddle, Strangle, Put Spread, Call Spread, Iron Condor, Collar, Covered Call, Calendar Spread, Dispersion Trading, Variance Swap, Gamma Scalping
- ES Regimes Framework
- Quick-Reference Cheat Sheet

**Best Used For**:
- Understanding what any options structure does and why someone trades it
- Connecting options activity to ES price patterns
- Identifying which options flows create which ES futures signatures
- Quick reference during live trading

**Cross-References**:
- Builds on: SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- Referenced by: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md

---

### 4. Options as Stop-Loss Alternatives for ES Traders

**Filename**: `OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md`  
**Location**: `/OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md` (project root)  
**Type**: Applied strategy analysis  
**Topics**: Stop losses, protective puts, collars, put spreads, disaster puts, synthetic longs, 0DTE puts, ES options specs, risk management  
**Date Created**: 2026-02  
**Last Updated**: 2026-02  
**Status**: Active - Primary reference  
**Lines**: ~499  

**Scope**:
- Evaluates 7 strategies for using options instead of stop losses
- Detailed premium estimates by expiration and VIX level
- Greek profiles for each combined position (ES + options)
- Honest cost-vs-benefit analysis for a 15–30 point profit target trader
- Hybrid recommendation matrix (when to use stops, when to use options)
- Implementation checklist

**Key Sections**:
1. Why You're Asking the Right Question (problem with stops)
2. The Instruments (ES options specs, MES options)
3. How Much Does Protection Cost (premium tables)
4. Strategy-by-Strategy Evaluation (7 strategies)
5. When Options Beat Stops and When They Don't
6. The Recommended Approach (tiered system)
7. Practical Implementation Checklist
8. Summary Decision Table

**Best Used For**:
- Deciding whether to use a stop loss or an option on any given trade
- Quick premium estimates for ES options at various strikes and expirations
- Understanding the economics of options as insurance
- The tiered recommendation system (Tier 1: stops, Tier 2: disaster puts, Tier 3: collars)

**Key Finding**: Disaster puts ($50–150) for overnight holds + collars for swing trades + stops for intraday = optimal hybrid approach.

**Cross-References**:
- Builds on: SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md, OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md
- Extended by: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md

---

### 5. Catastrophic Risk Protection Without Stop Losses

**Filename**: `CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md`  
**Location**: `/CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md` (project root)  
**Type**: Applied strategy analysis  
**Topics**: Tail risk, catastrophic protection, deep OTM puts, collars, risk reversals, ratio spreads, put ladders, calendar spreads, VIX calls, put skew  
**Date Created**: 2026-02-14  
**Last Updated**: 2026-02-14  
**Status**: Active - Primary reference  
**Lines**: ~760  

**Scope**:
- Evaluates 10 cost-reduction strategies for catastrophic tail-risk protection
- Assumes NO stop loss, accepts losses up to 300 points ($15,000), protects beyond that
- Detailed premium estimates for deep OTM (5% below entry) options
- Includes put skew effects in all pricing
- **Week-by-week rolling mechanics** for maintaining protection during a sustained crash
- Crash scenario analysis (flash crash, Black Monday, COVID 2020)
- Clear warnings against self-defeating strategies (ratio spreads, strangle-funded puts)

**Key Sections**:
1. The Setup (philosophy, protection threshold, comparison to previous analysis)
2. Baseline Premium Estimates (300 pts OTM, by expiration and VIX)
3. Strategy-by-Strategy Evaluation (10 strategies with ratings)
4. Strategy Comparison Matrix
5. The Recommended Approach (collar as primary, naked put as fallback)
6. Rolling Protection During a Sustained Crash (week-by-week walkthrough, decision framework)
7. Crash Scenario Analysis (3 scenarios with P&L tables)

**Best Used For**:
- Evaluating how to protect against catastrophic losses without stop losses
- Understanding which "cost reduction" strategies actually work vs which are dangerous
- Collar construction and economics for deep OTM protection
- Understanding why ratio spreads and put ladders are dangerous for tail hedging

**Key Finding**: The collar is the clear winner — selling a call 100–150 pts above entry easily funds a put 300 pts below entry at zero cost or a net credit. Avoid ratio spreads and put ladders (they add naked short put exposure in exactly the crash scenario being hedged).

**Cross-References**:
- Builds on: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md
- Extends: The "disaster put" concept from document #4 to a full no-stop-loss framework

---

### 6. How Options and Their Greeks Actually Work

**Filename**: `HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md`  
**Location**: `/HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md` (project root)  
**Type**: Visual/educational deep dive  
**Topics**: Options pricing, intrinsic/extrinsic value, delta, gamma, theta, vega, put skew, 0DTE dynamics, pin risk, OPEX pinning, Greek interactions, expiration transformation  
**Date Created**: 2026-02-15  
**Last Updated**: 2026-02-15  
**Status**: Active - Primary reference  
**Lines**: ~500+  
**Charts**: 13 supporting charts in `outputs/charts/`  

**Scope**:
- Visual, chart-heavy deep dive into options pricing and Greek behavior
- "Physics textbook" approach — builds intuition through pictures, not formulas
- Every concept connected back to practical ES trading implications
- 13 Python-generated charts illustrating key concepts
- Covers the full lifecycle: from 21 DTE smooth curves to 0DTE step functions
- Pin risk and OPEX pinning mechanics explained visually

**Key Sections**:
1. What an Option Is Actually Worth (intrinsic vs extrinsic, time value)
2. Delta: Your Option's Speedometer (S-curves across expirations)
3. Gamma: The Acceleration (bell curves, gamma explosion near expiry)
4. Theta: The Clock Is Ticking (decay curves, theta vs strike)
5. Vega: Volatility Sensitivity (vega profiles, put skew)
6. How the Greeks Work Together (quiet day vs crash scenario decomposition)
7. How Expiration Transforms Everything (0DTE dynamics, pin risk)
8. Practical Takeaways for ES Trading (five key insights)

**Supporting Charts** (in `outputs/charts/`):
- `put_call_payoff_at_expiration.png` — Hockey stick payoff diagrams
- `put_value_before_vs_at_expiration.png` — Value curves converging to payoff
- `delta_vs_es_price_put.png` — Delta S-curves at 1/5/21 DTE
- `gamma_vs_es_price.png` — Gamma bell curves at 1/5/21 DTE
- `gamma_evolution_over_time.png` — ATM gamma explosion as DTE decreases
- `theta_decay_curve.png` — Non-linear theta decay
- `theta_vs_strike.png` — Theta across strikes by expiration
- `vega_vs_es_price.png` — Vega profiles at 1/5/21 DTE
- `volatility_skew.png` — IV smile/skew across strikes
- `greeks_interaction_scenario.png` — Quiet vs crash scenario decomposition
- `greek_dashboard_single_option.png` — 4-panel all-Greeks dashboard
- `expiration_transformation.png` — Same put at 21/5/1/0.25 DTE overlaid
- `pin_risk_gamma_spike.png` — Gamma spike at high-OI strike near expiry

**Best Used For**:
- Building visual intuition for options pricing and Greeks
- Understanding why 0DTE options behave so differently from weekly/monthly options
- Seeing how gamma, theta, and vega interact in real scenarios
- Understanding OPEX pinning mechanics and pin risk
- Visual reference companion to the prose in documents #2–5

**Cross-References**:
- Complements: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md (adds visual depth to the Greeks intuition section)
- Supports: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (visual foundation for understanding protection strategies)
- Agent: 06_quant_visualization_analyst.md (chart standards and pricing functions)

---

### 7. Options Strategies: A Visual Guide to How They Actually Work

**Filename**: `OPTIONS_STRATEGIES_VISUAL_GUIDE.md`  
**Location**: `/OPTIONS_STRATEGIES_VISUAL_GUIDE.md` (project root)  
**Type**: Visual/educational deep dive  
**Topics**: Multi-leg strategies, P&L payoff charts, Greek decomposition, straddle, strangle, put spread, call spread, iron condor, collar, covered call, calendar spread, dispersion, variance swap, gamma scalping, theta/gamma trade-off  
**Date Created**: 2026-02-15  
**Last Updated**: 2026-02-15  
**Status**: Active - Primary reference  
**Lines**: ~700+  
**Charts**: 14 supporting charts in `outputs/charts/strategies/`  

**Scope**:
- Chart-heavy deep dive bridging the Greeks document (#6) and the Strategy Primer (#3)
- Full treatment (P&L chart + Greek dashboard) for 7 core strategies
- Lighter treatment (discussion + combined chart) for 4 advanced strategies
- Every strategy analyzed through the lens of an ES futures trader
- Multi-leg Greek addition as the unifying principle
- Strategy comparison chart and theta/gamma trade-off scatter plot

**Key Sections**:
1. The One Rule That Unlocks Everything (multi-leg Greek addition)
2. Long Straddle (V-shaped payoff, gamma as the critical Greek)
3. Long Strangle (wider breakevens, cheaper premium)
4. Bear Put Spread (defined risk bearish bet)
5. Bull Call Spread (defined risk bullish bet)
6. Short Iron Condor (mesa-shaped payoff, theta is king)
7. Collar (ES exposure with bounded risk)
8. Covered Call / Overwrite (income generation, short gamma risk)
9. The Lighter Four: Calendar Spread, Dispersion, Variance Swap, Gamma Scalping
10. Strategy Comparison & Theta/Gamma Trade-Off
11. Connecting It All Back to ES Trading

**Supporting Charts** (in `outputs/charts/strategies/`):
- `multi_leg_greek_addition.png` — Educational: call delta + put delta = straddle delta
- `straddle_pnl.png` — Long straddle P&L at expiration and 10 DTE
- `straddle_greeks.png` — 4-panel Greek dashboard (delta, gamma, theta, vega)
- `strangle_pnl.png` — Long strangle P&L at expiration and 10 DTE
- `put_spread_pnl.png` — Bear put spread P&L at expiration and 10 DTE
- `call_spread_pnl.png` — Bull call spread P&L at expiration and 10 DTE
- `iron_condor_pnl.png` — Short iron condor P&L (mesa shape)
- `iron_condor_greeks.png` — 4-panel Greek dashboard showing short gamma/theta dynamics
- `collar_pnl.png` — Collar P&L vs naked ES
- `collar_greeks.png` — 4-panel showing delta bounded from constant 1.00
- `covered_call_pnl.png` — Covered call P&L vs naked ES
- `calendar_spread_pnl.png` — Calendar put spread P&L at front-month expiry
- `strategy_risk_reward_comparison.png` — All 7 strategies max loss vs max profit
- `strategy_theta_gamma_tradeoff.png` — Scatter plot: every strategy picks a side

**Best Used For**:
- Visual understanding of how multi-leg strategies create their payoff shapes
- Identifying the "critical Greek" for each strategy type
- Comparing strategies on risk/reward and theta/gamma exposure
- Understanding which strategies are long vol vs short vol
- ES trading context: how each strategy's hedging creates observable ES flow patterns

**Key Insights**:
- Greeks are additive across legs — this single principle unlocks all strategy analysis
- Every strategy is either paying theta to own gamma (long vol) or earning theta while being short gamma (short vol)
- The collar transforms ES from constant delta=1.00 to a bounded, S-shaped delta profile
- Iron condor earns theta in a "quiet zone" but faces gamma risk at the wings

**Cross-References**:
- Builds on: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (visual Greek foundation), OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md (strategy descriptions)
- Complements: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (practical application of strategies covered here)
- Agent: 06_quant_visualization_analyst.md (chart standards and pricing functions)

---

## Supplementary Documents

### [To be added as knowledge base expands]

**Examples of future additions**:
- VIX market structure analysis
- Single-stock options vs index options
- International equity derivatives markets
- Options market crisis analysis (2020, 2008)
- Regulatory framework for derivatives
- Historical market structure evolution

---

## Topic Index

Use this index to quickly find relevant documents by topic.

### Market Participants
- **Market Makers / Dealers**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 10-37), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Institutional Asset Managers**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 40-64), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Volatility Hedge Funds**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 67-92), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Retail Investors**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 94-120), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Structured Products**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 122-147), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Corporate Treasury**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 149-168), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Systematic Funds**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 171-192), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md

### Trading Strategies
- **Delta Hedging**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 14-19, 198-202), OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md
- **Gamma Hedging**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 35-36, 204-209), OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md
- **Covered Calls**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 44-47), OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 8)
- **Put Spreads**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 44-47), OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 4)
- **Call Spreads**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 5)
- **Collars**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 7)
- **Straddles**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 2, with P&L and Greek charts)
- **Strangles**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 3)
- **Iron Condors**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 6, with P&L and Greek charts)
- **Dispersion Trading**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 72, 251-254), OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 9)
- **Calendar Spreads**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 9, with P&L chart)
- **Variance Swaps**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 9)
- **Gamma Scalping**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 9)
- **0DTE Trading**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 99-120, 240-245), OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md
- **Volatility Arbitrage**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 77-81)
- **Disaster Puts**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md
- **Risk Reversals**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md
- **Ratio Put Spreads**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (warning: not recommended)
- **Theta/Gamma Trade-Off**: OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 10, scatter plot)

### Risk Management
- **Stop Losses vs Options**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (comprehensive)
- **Catastrophic/Tail Risk Protection**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (comprehensive)
- **Rolling Options During a Crash**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Part 6)
- **Event Risk Hedging**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (Part 5-6)
- **Position Sizing with Options**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Senior Analyst Notes)
- **VIX as Hedge**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Strategy 9)

### Options Pricing & Greeks
- **Greeks Intuition Guide**: OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md
- **Greeks Visual Deep Dive**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (comprehensive, chart-heavy)
- **Multi-Leg Greek Addition**: OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 1, educational chart)
- **Strategy Greek Profiles (visual)**: OPTIONS_STRATEGIES_VISUAL_GUIDE.md (straddle, iron condor, collar dashboards)
- **Delta Behavior**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 2)
- **Gamma Behavior**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Parts 3, 7)
- **Theta Behavior**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 4)
- **Theta/Gamma Trade-Off**: OPTIONS_STRATEGIES_VISUAL_GUIDE.md (Part 10, scatter plot showing all strategies)
- **Vega & Volatility Skew**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 5)
- **Greek Interactions**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 6)
- **0DTE / Expiration Dynamics**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 7)
- **Pin Risk / OPEX Pinning**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 7)
- **ES Option Premium Estimates**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (Part 3)
- **Deep OTM Premium Estimates**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Part 2)
- **Put Skew Effects**: CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Part 2), HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 5)
- **VIX Sensitivity Tables**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md

### Market Mechanics
- **Options-Futures Integration**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 194-235), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **Dealer Positioning**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 256-260), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md
- **OPEX Dynamics**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 211-215), HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 7)
- **Gamma Exposure**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 204-209), HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Parts 3, 7)
- **Volatility Risk Premium**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 246-249)
- **0DTE Dynamics**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 7), SPX_OPTIONS_MARKET_STRUCTURE.md (lines 99-120)
- **Pin Risk**: HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md (Part 7)

### Products & Instruments
- **SPX Options**: SPX_OPTIONS_MARKET_STRUCTURE.md (comprehensive)
- **ES Futures & Options**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 194-235), OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (Part 2)
- **MES Options**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md, CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md
- **SPY Options**: SPX_OPTIONS_MARKET_STRUCTURE.md (line 63)
- **VIX Derivatives**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 74, 85), CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Strategy 9)

### Volume & Data
- **Daily Volume Estimates**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 4, 217-223, 263-275)
- **Market Share by Participant**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 263-275)
- **0DTE Volume**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 111, 278-280)
- **OPEX Volume**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 221)

### Data Sources
- **Real-Time Data Providers**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 305-310)
- **Historical Analysis Tools**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 312-315)
- **Open Interest Tracking**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 317-320)
- **Options Calculators & Tools**: OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (Part 7)

---

## Document Reading Order (Recommended)

For someone new to this knowledge base:

1. **SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md** — Start here. Understand who the players are and how the market works.
2. **HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md** — Visual foundation. See how options pricing and Greeks behave through charts.
3. **OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md** — Learn the options structures and their Greek profiles.
4. **OPTIONS_STRATEGIES_VISUAL_GUIDE.md** — See each strategy's P&L and Greeks visually. Understand the theta/gamma trade-off.
5. **OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md** — Apply options knowledge to practical ES risk management.
6. **CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md** — Deep dive into tail-risk protection for a no-stop-loss trading approach.

The original **SPX_OPTIONS_MARKET_STRUCTURE.md** serves as a compact reference/cheat sheet for the full analysis in document #1.

---

## Search Tips

### By Participant Type
**Query Pattern**: "Who are [participant type]?"

**Example**: "Who are market makers?"
→ SPX_OPTIONS_MARKET_STRUCTURE.md (lines 10-37), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md

### By Strategy
**Query Pattern**: "How does [strategy] work?"

**Example**: "How does a collar work for ES traders?"
→ OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md (Collar section), OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (Strategy 2), CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (Strategy 3)

### By Risk Management Question
**Query Pattern**: "How do I protect against [scenario]?"

**Example**: "How do I protect against overnight gaps?"
→ OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md (Parts 4-6)

**Example**: "How do I protect against a black swan crash?"
→ CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md (comprehensive)

### By Volume Data
**Query Pattern**: "What is the volume of [X]?"

**Example**: "What is the volume of 0DTE options?"
→ SPX_OPTIONS_MARKET_STRUCTURE.md, lines 111, 278-280

### By Market Dynamic
**Query Pattern**: "How does [X] affect [Y]?"

**Example**: "How does dealer gamma affect ES futures?"
→ SPX_OPTIONS_MARKET_STRUCTURE.md (lines 198-209), SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md

---

## Document Status Legend

- **Active**: Current primary reference, should be consulted
- **Supplementary**: Additional context, use as needed
- **Deprecated**: Outdated, use only for historical context
- **Draft**: Work in progress, use with caution

---

## Maintenance

### Adding New Documents

When adding documents to knowledge base:

1. Add to appropriate directory (`primary/` or `supplementary/`)
2. Update this catalog with new entry
3. Include: filename, location, type, topics, date, status
4. Add key sections or line references for easy navigation
5. Update topic index with cross-references
6. Note limitations or validation requirements

### Updating Existing Documents

When updating documents:

1. Note "Last Updated" date in catalog entry
2. Add version notes if significant changes
3. Update topic index if sections have moved
4. Flag if previous analysis needs re-validation

---

## Quick Reference for Agents

### Starting a New Research Task?

1. **Check this catalog** for relevant documents
2. **Use topic index** to find specific sections
3. **Note limitations** (especially data freshness)
4. **Plan validation** (what needs web cross-reference)

### Common Questions → Document Lookup

| Question Type | Primary Document | Section |
|---------------|------------------|---------|
| "Who are the players?" | SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md | Full document |
| "What are the volumes?" | SPX_OPTIONS_MARKET_STRUCTURE.md | Lines 263-281 |
| "How does hedging work?" | SPX_OPTIONS_MARKET_STRUCTURE_FULL_ANALYSIS.md, OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md | Integration sections, Greeks guide |
| "What is 0DTE?" | SPX_OPTIONS_MARKET_STRUCTURE.md, HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md | Lines 99-120, Part 7 |
| "What do the Greeks look like?" | HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md | Parts 2-6, all charts |
| "What do strategy Greeks look like?" | OPTIONS_STRATEGIES_VISUAL_GUIDE.md | Greek dashboards (straddle, iron condor, collar) |
| "How does gamma/pin risk work?" | HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md | Part 7 |
| "Should I use stops or options?" | OPTIONS_AS_STOP_LOSS_ALTERNATIVES_FOR_ES_TRADERS.md | Parts 5-6 |
| "How do I hedge tail risk?" | CATASTROPHIC_RISK_PROTECTION_WITHOUT_STOP_LOSSES.md | Parts 3-5 |
| "What does [options structure] do?" | OPTIONS_STRATEGY_PRIMER_FOR_ES_TRADERS.md, OPTIONS_STRATEGIES_VISUAL_GUIDE.md | Strategy section + P&L chart |
| "Long vol vs short vol?" | OPTIONS_STRATEGIES_VISUAL_GUIDE.md | Theta/gamma scatter, Part 10 |
| "Compare strategies visually?" | OPTIONS_STRATEGIES_VISUAL_GUIDE.md | Risk/reward comparison, Part 10 |
| "What data sources exist?" | SPX_OPTIONS_MARKET_STRUCTURE.md | Lines 302-320 |

---

## Future Catalog Enhancements

As knowledge base grows:

- [x] Include document cross-references ("See also...") — added in v2.0
- [x] Include common question mappings — expanded in v2.0
- [x] Add recommended reading order — added in v2.0
- [x] Add visual/chart-based document with supporting images — added in v3.0 (HOW_OPTIONS_AND_GREEKS_ACTUALLY_WORK.md + 13 charts)
- [x] Add visual strategy guide with P&L and Greek charts — added in v4.0 (OPTIONS_STRATEGIES_VISUAL_GUIDE.md + 14 charts)
- [ ] Add subject matter tags for advanced searching
- [ ] Create thematic collections (e.g., "Crisis Analysis Bundle")
- [ ] Add difficulty ratings (Introductory/Intermediate/Advanced)
- [ ] Version control for updated documents
- [ ] Move documents from project root into knowledge_base/ subdirectories

---

**Catalog Maintained By**: Senior Market Analyst  
**Review Frequency**: Monthly or when new documents added  
**Last Review**: 2026-02-15  
**Next Review**: 2026-03-15
