# Web Research Guide for Agents

## Purpose

This guide provides comprehensive instructions for agents to conduct autonomous web research to supplement the knowledge base, validate data, and gather current information about SPX options and ES futures markets.

**Key Principle**: Always cross-reference knowledge base claims with current web sources to ensure accuracy and timeliness.

---

## When to Conduct Web Research

### Required Scenarios (MUST search web)
✅ **Validating data >6 months old**: Always cross-reference with current sources  
✅ **Volume and market statistics**: Verify with official exchange data  
✅ **Market share percentages**: Check for recent updates  
✅ **Current events**: Regulatory changes, new products, market developments  
✅ **Recent phenomena**: 0DTE growth trends, dealer positioning changes  

### Optional Scenarios (MAY search web)
⚠️ **Concept validation**: If knowledge base explanation seems incomplete  
⚠️ **Source diversity**: When multiple perspectives would strengthen analysis  
⚠️ **Recent examples**: To illustrate concepts with current market behavior  

### Skip Web Research (USE knowledge base)
❌ **Fundamental concepts**: Well-established market mechanics  
❌ **Historical context**: Market structure evolution (unless recent changes)  
❌ **Participant definitions**: Who market makers, dealers, etc. are  
❌ **Basic strategies**: Standard options strategies and motivations  

---

## Approved Data Sources

### Tier 1: Official Exchange Data (Highest Credibility)

#### CBOE (Chicago Board Options Exchange)
**Primary source for SPX options data**

**Key URLs**:
- Market Statistics: `https://www.cboe.com/us/options/market_statistics/`
- Volume Reports: `https://www.cboe.com/us/options/market_statistics/volume/`
- Research & Insights: `https://www.cboe.com/insights/`
- Education: `https://www.cboe.com/insights/learning-center/`

**What to Search For**:
- Daily/monthly SPX options volume (contracts and notional)
- Open interest by expiration
- Market share statistics (when published)
- 0DTE volume trends
- New product announcements
- Market structure whitepapers

**Example Searches**:
```
"CBOE SPX options volume statistics 2024"
"CBOE 0DTE options market share"
"CBOE options market insights report"
site:cboe.com SPX average daily volume
```

---

#### CME Group (Chicago Mercantile Exchange)
**Primary source for ES futures data**

**Key URLs**:
- ES Futures: `https://www.cmegroup.com/markets/equities/sp/e-mini-sandp500.html`
- Volume & Open Interest: `https://www.cmegroup.com/market-data/volume-open-interest.html`
- Research: `https://www.cmegroup.com/education/`

**What to Search For**:
- E-mini S&P 500 (ES) futures volume
- Average daily volume (ADV) statistics
- OPEX day volume comparisons
- Open interest trends
- CME market insights reports

**Example Searches**:
```
"CME ES futures average daily volume 2024"
"E-mini S&P 500 volume statistics"
"CME equity index futures report"
site:cmegroup.com ES futures volume
```

---

### Tier 2: Market Data & Analytics Providers

#### SpotGamma
**Dealer positioning and gamma exposure analysis**

**URL**: `https://spotgamma.com`

**What to Use**:
- Free tier: Daily gamma exposure levels, educational content
- Published research and whitepapers
- Market commentary on dealer positioning

**Limitations**: Premium data requires subscription; use only publicly available content

**Example Searches**:
```
"SpotGamma dealer gamma exposure"
"SpotGamma 0DTE market impact"
site:spotgamma.com options market structure
```

---

#### SqueezeMetrics
**Dark pool indicator and gamma exposure**

**URL**: `https://squeezemetrics.com`

**What to Use**:
- Public research and blog posts
- Gamma exposure methodology
- Market structure analysis

**Limitations**: Premium data requires subscription

---

### Tier 3: Financial News & Analysis

#### Bloomberg
**Professional financial news and data**

**URL**: `https://www.bloomberg.com`

**What to Use**:
- Market news on options and futures
- Analyst commentary
- Regulatory announcements
- Industry trends

**Limitations**: Some content behind paywall; use publicly available articles

**Example Searches**:
```
"Bloomberg SPX options volume 2024"
"Bloomberg 0DTE options retail traders"
"Bloomberg options market structure analysis"
```

---

#### Wall Street Journal (WSJ)
**Financial journalism**

**URL**: `https://www.wsj.com`

**What to Use**:
- Market trend articles
- Options market analysis
- Regulatory news
- Dealer and institutional activity reports

---

#### Reuters
**Financial news wire**

**URL**: `https://www.reuters.com`

**What to Use**:
- Breaking market news
- Data releases
- Industry reports

---

### Tier 4: Academic & Research Sources

#### SSRN (Social Science Research Network)
**Academic finance papers**

**URL**: `https://www.ssrn.com`

**What to Use**:
- Working papers on options market structure
- Quantitative analysis of dealer hedging
- Volatility risk premium research

**Limitations**: Academic, may not reflect current market; validate with recent data

---

#### Federal Reserve Research
**Monetary policy and financial stability**

**URLs**:
- `https://www.federalreserve.gov/econres/`
- Fed regional banks (NY Fed, Chicago Fed)

**What to Use**:
- Research on derivatives markets
- Financial stability reports (when mentioning options/futures)
- Monetary policy context (for understanding macro backdrop)

---

### Tier 5: Use with Caution

#### Industry Blogs & Trader Commentary
**Examples**: Seeking Alpha, ZeroHedge, trader blogs

**When to Use**: 
- Sentiment and anecdotal evidence only
- ALWAYS cross-reference claims with Tier 1/2 sources
- Note as "industry commentary" not authoritative data

**Never**: 
- Treat as primary source for data
- Accept volume/statistics without validation

---

#### Social Media (Twitter/X, Reddit)
**When to Use**:
- Identify trends or topics to investigate further
- Understand retail sentiment
- Find links to official sources

**Never**:
- Cite as authoritative source
- Use statistics without validation
- Present opinions as facts

---

## Search Strategies

### For Volume Data

**Objective**: Find current official exchange volume statistics

**Strategy**:
1. Start with exchange official statistics pages
2. Look for monthly/quarterly reports
3. Search for press releases on volume records
4. Check for downloadable data files

**Effective Searches**:
```
"CBOE SPX options volume" + [current year]
"CME ES futures ADV" + [current quarter]
site:cboe.com market statistics volume
site:cmegroup.com ES average daily volume
```

**What to Extract**:
- Daily average volume (contracts and notional)
- Peak volume days
- Historical comparisons (vs prior year)
- Breakdown by expiration cycle (if available)

**Validation**:
- Check publication date
- Verify methodology (total volume vs specific products)
- Compare with knowledge base to see if aligned or updated

---

### For Market Share Data

**Objective**: Find participant breakdown estimates

**Challenge**: Exchanges don't typically publish participant-level breakdowns

**Strategy**:
1. Search for industry reports/whitepapers
2. Look for regulatory filings (e.g., market maker disclosures)
3. Check credible analyst estimates
4. Use knowledge base as baseline, note if web sources vary

**Effective Searches**:
```
"options market maker volume share"
"retail options trading percentage 2024"
"institutional options hedging volume"
"0DTE options retail participation"
```

**What to Extract**:
- Percentage estimates by participant type
- Trends (growing/declining shares)
- Methodology used for estimates

**Critical**:
- Note source credibility (Tier 1/2 preferred)
- Flag as estimate unless official exchange data
- Provide range if sources vary

---

### For Mechanism Validation

**Objective**: Confirm how market mechanics work

**Strategy**:
1. Search exchange educational resources
2. Look for whitepapers from market makers or exchanges
3. Check academic research for rigorous explanations

**Effective Searches**:
```
"dealer delta hedging mechanics"
"gamma hedging futures"
site:cboe.com options hedging education
"market maker inventory management options"
```

**What to Extract**:
- Step-by-step process descriptions
- Examples and illustrations
- Edge cases or nuances

**Validation**:
- Prefer official exchange or market maker explanations
- Cross-reference with knowledge base
- Note if recent changes to mechanics

---

### For Recent Developments

**Objective**: Identify changes since knowledge base was created

**Strategy**:
1. Search for year-specific news
2. Look for "new" product announcements
3. Check regulatory changes
4. Monitor market structure evolution

**Effective Searches**:
```
"SPX options 2024 changes"
"CBOE new expiration schedule"
"options market regulation 2024"
"0DTE options growth trend"
```

**What to Extract**:
- Specific changes (new expirations, products)
- Timeline (when changes occurred)
- Market impact (volume changes, participant behavior)

**Integration**:
- Note what's new vs knowledge base
- Update statistics if more current
- Explain implications of changes

---

## Information Validation

### Cross-Referencing Protocol

For **every** statistic or claim from the knowledge base:

**Step 1**: Extract from Knowledge Base
```
KB Claim: "Daily notional volumes exceeding $500 billion"
KB Source: SPX_OPTIONS_MARKET_STRUCTURE.md, line 4
KB Date: Unknown (likely 2023 or earlier)
```

**Step 2**: Search for Current Data
```
WebFetch: https://www.cboe.com/us/options/market_statistics/volume/
Search: "CBOE SPX average daily volume 2024"
```

**Step 3**: Compare Findings
```
Web Source: CBOE December 2024 Market Statistics
Web Data: $487B average daily notional (Q4 2024)
```

**Step 4**: Assessment
```
Comparison: KB "$500B+" vs Web "$487B" 
Status: CONFIRMED - KB estimate accurate, current data slightly below
Confidence: High (official exchange data)
Action: Use current figure, note validation
```

---

### Handling Discrepancies

#### Minor Discrepancy (<10% difference)
**Example**: KB says $400-500B, web says $487B

**Assessment**: CONFIRMED (within range)

**Output**:
```markdown
**Current Volume**: $487B average daily notional (Q4 2024)
**Source**: CBOE Market Statistics
**Validation**: Confirms knowledge base estimate of $400-500B
**Confidence**: High
```

---

#### Material Discrepancy (>10% difference)
**Example**: KB says 10-15% retail, web says 18-20%

**Assessment**: UPDATED (significant increase)

**Output**:
```markdown
**Current Retail Share**: 18-20% of total volume (up from 10-15%)
**Source**: [Credible industry report, 2024]
**Trend**: Retail share growing due to 0DTE options adoption
**KB vs Current**: Knowledge base data likely from 2022-23; retail participation 
has grown significantly
**Confidence**: Medium (estimate from credible source, not official exchange breakdown)
```

---

#### Conflicting Sources (Web sources disagree)
**Example**: Source A says 43%, Source B says 38%

**Assessment**: RANGE PROVIDED

**Output**:
```markdown
**0DTE Volume Share**: 38-43% of total SPX volume on expiration days
**Sources**:
- Source A (CBOE): 43% (includes all Mon/Wed/Fri)
- Source B (Industry report): 38% (methodology unclear)
**Assessment**: Likely methodological difference; provide range
**Confidence**: Medium (range reasonable, exact figure varies by measurement)
```

---

### Source Credibility Assessment

**Evaluate web sources using**:

1. **Authority**: Official exchange > recognized analysts > blogs
2. **Recency**: Recent (2024) > older data
3. **Methodology**: Transparent methodology > opaque estimates
4. **Consistency**: Aligns with other credible sources
5. **Reputation**: Established institution > unknown entity

**Red Flags**:
- ⚠️ No date or very old (>2 years)
- ⚠️ Anonymous or unknown source
- ⚠️ Methodology not explained
- ⚠️ Extreme outlier vs other sources
- ⚠️ Conflicts of interest (promoting products)

---

## WebFetch Tool Usage

### Effective WebFetch

**Target Specific Pages**:
```
✅ Good: WebFetch specific data page
WebFetch: https://www.cboe.com/us/options/market_statistics/volume/

❌ Bad: WebFetch homepage
WebFetch: https://www.cboe.com
```

**Extract Relevant Sections**:
- Don't copy entire long articles
- Focus on data tables, key statistics, specific claims
- Note publication date and author

**Record Details**:
```markdown
**Source**: CBOE Market Statistics Volume Report
**URL**: https://www.cboe.com/us/options/market_statistics/volume/
**Date Accessed**: 2024-12-15
**Publication Date**: December 5, 2024
**Relevant Data**: [Extracted statistics]
```

---

### Search vs WebFetch Decision

**Use Search** when:
- Looking for recent articles/reports
- Need to find official statistics pages
- Exploring topic broadly

**Use WebFetch** when:
- Have specific URL to known data source
- Need to extract from official report
- Validating specific claim with primary source

---

## Output Standards

### Always Include

1. **Exact URLs** for web sources
2. **Publication dates** of web content
3. **Date accessed** (when you fetched it)
4. **Specific data extracted** (not just "see link")
5. **Source credibility tier** (1-5 from above)
6. **Validation result** (confirmed, updated, conflicting, unable to validate)

### Source Citation Format

```markdown
**Data**: $487B average daily SPX options volume
**Source**: CBOE Options Market Statistics (Tier 1 - Official Exchange)
**URL**: https://www.cboe.com/us/options/market_statistics/volume/
**Publication Date**: December 5, 2024
**Accessed**: December 15, 2024
**Validation**: Confirms and updates knowledge base estimate of $400-500B
**Confidence**: High
```

---

## Common Research Tasks

### Task 1: Validate Volume Statistic

**Process**:
1. Extract KB statistic
2. Search official exchange data
3. WebFetch specific reports
4. Compare and assess
5. Output with full citation

---

### Task 2: Find Current 0DTE Trends

**Process**:
1. Search: "CBOE 0DTE options statistics 2024"
2. Look for: CBOE insights, research reports
3. Extract: Current volume %, growth trends
4. Cross-reference with industry analysis
5. Output with trend context

---

### Task 3: Verify Participant Behavior Claim

**Process**:
1. Search: "[Participant type] options strategy 2024"
2. Look for: Whitepapers, institutional research
3. Check: News articles on recent participant behavior
4. Compare with KB description
5. Note any evolution or changes

---

## Best Practices

### DO:
✅ Always cite URLs explicitly  
✅ Note publication dates  
✅ Start with Tier 1 sources (official exchanges)  
✅ Cross-reference multiple sources when possible  
✅ Flag estimates vs confirmed data  
✅ Provide methodology when available  
✅ Note confidence levels  
✅ Update KB claims with current data  

### DON'T:
❌ Accept claims without source validation  
❌ Use blogs/social media as primary sources  
❌ Ignore date/freshness of data  
❌ Present estimates as facts  
❌ Cherry-pick data that supports narrative  
❌ Copy entire articles (extract relevant parts)  
❌ Skip validation of numbers >6 months old  

---

## Quality Checklist

Before submitting research with web sources:

```markdown
☐ All web claims have specific URLs
☐ Publication dates noted for all sources
☐ Source credibility assessed (Tier 1-5)
☐ KB data cross-referenced with current sources
☐ Discrepancies explained or noted
☐ Confidence levels assigned
☐ Methodology noted when available
☐ Data freshness flagged (recent vs stale)
```

---

## Examples of Excellent Web Research

### Example 1: Volume Validation

```markdown
## Quantitative Finding: SPX Daily Volume

**Knowledge Base**: "Daily notional volumes exceeding $500 billion" (line 4, date unknown)

**Web Validation**:
- **Source**: CBOE Options Market Statistics - November 2024 Volume Report
- **URL**: https://www.cboe.com/us/options/market_statistics/volume/
- **Publication Date**: December 5, 2024
- **Accessed**: December 15, 2024
- **Data**: $487B average daily notional (Q4 2024)

**Assessment**: 
KB estimate high-level accurate ($500B+), current data shows $487B average.
Difference likely reflects normal variance and KB using peak/round number.

**Output**:
**Current SPX Daily Volume**: $487B average (Q4 2024)
**Range**: $420-550B (normal days), $800B-1.2T (OPEX days)
**Source**: CBOE Official Statistics (Tier 1)
**Confidence**: High
```

---

### Example 2: Trend Identification

```markdown
## Research Finding: 0DTE Growth Trend

**Knowledge Base**: "Now represents 40-50% of SPX options volume on expiration days" (line 111)

**Web Research**:

**Source 1**: CBOE Insights - "The Rise of 0DTE Options" (September 2024)
**URL**: https://www.cboe.com/insights/posts/rise-of-0dte-options/
**Key Data**: 
- 2022: ~20% of SPX volume
- 2023: ~35-40%
- 2024: ~43% average (Mon/Wed/Fri)

**Source 2**: Bloomberg - "Zero-Day Options Trading Surges" (October 2024)
**Data**: Cites CBOE data, confirms 40-45% range

**Assessment**:
KB estimate of 40-50% CONFIRMED by recent official data.
Trend shows rapid growth 2022-2023, stabilization in 2024.

**Output**:
**0DTE Volume Share**: 43% average on Mon/Wed/Fri expirations (2024)
**Historical**: <5% (2021) → 20% (2022) → 40% (2023) → 43% (2024)
**Trend**: Growth plateauing after explosive 2022-23 rise
**Sources**: CBOE official insights + Bloomberg (Tier 1 & 3)
**Confidence**: High (official exchange data)
```

---

### Example 3: Mechanism Validation

```markdown
## Research Output: Dealer Gamma Hedging Mechanics

**Knowledge Base**: Detailed explanation (lines 198-209)

**Web Validation**:

**Source**: CBOE Education Center - "Understanding Delta Hedging"
**URL**: https://www.cboe.com/education/options-delta-hedging/
**Validation**: KB explanation matches official CBOE educational content
**Additional Detail**: Provides example calculations consistent with KB

**Source**: JPMorgan Derivatives Strategy Report (Q3 2024)
**URL**: [Public research report]
**Validation**: Confirms dealer short gamma positioning in current market
**Recent Data**: Dealers net short ~$2B gamma (as of Oct 2024)

**Assessment**:
KB mechanics explanation validated by official exchange education.
Current market positioning confirms dealers remain net short gamma.

**Output**:
[Use KB explanation as authoritative, note validation, add current positioning data]
**Confidence**: High (official sources confirm mechanics and current state)
```

---

## Troubleshooting

### Problem: Can't find official exchange data
**Solution**: 
1. Search for industry reports (Tier 2/3)
2. Use KB as best available
3. Flag as estimate, note limitation
4. Don't guess or speculate

---

### Problem: Sources conflict significantly
**Solution**:
1. Assess credibility (Tier 1 > Tier 2 > Tier 3)
2. Check methodologies (different measurements?)
3. Provide range encompassing both
4. Flag uncertainty explicitly
5. Escalate to Task Manager if critical

---

### Problem: Data behind paywall
**Solution**:
1. Look for free tier or public summaries
2. Search for press releases citing the data
3. Find alternative sources
4. Use KB data if no free alternative
5. Don't cite paywalled sources you can't access

---

### Problem: Everything you find is old (>1 year)
**Solution**:
1. Note data freshness limitation
2. Use most recent available
3. Flag as "best available, may not reflect current"
4. Check if market structure has changed since then

---

**This guide empowers agents to conduct rigorous, autonomous web research while maintaining high quality and validation standards. Always prioritize official exchange data and transparency about sources and limitations.**
