# SPX Options & Futures Market Structure Analysis - AI Agent System

## Overview

This directory contains a sophisticated multi-agent AI system designed for high-level analysis and research of the S&P 500 options and futures markets. The system focuses on understanding market structure, participant behavior, trading strategies, and cross-market dynamics rather than granular trade-by-trade analysis.

**Purpose**: Answer complex questions about **who** the market players are, **what** they do, **why** they do it, **how much** volume they represent, and **how** their actions affect market dynamics.

---

## Agent Architecture

### Multi-Agent Hierarchy

```
┌─────────────────────────────────────────────────────────┐
│          Senior Market Analyst (Primary Agent)          │
│         Final authority, orchestrator, approver         │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┼────────────────────┐
        │            │                    │
        ▼            │                    ▼
┌──────────────────┐ │          ┌──────────────────┐
│  Task Manager    │ │     ┌───►│ Report Reviewer  │
│  & Senior        │◄┘     │    │  & Synthesizer   │
│  Researcher      │───────┘    │                  │
└────┬─────────────┘            └──────────────────┘
     │                                   ▲
     │                                   │
     └──┬────────────┬───────────────────┤
        │            │                   │
        ▼            ▼                   │
┌──────────────┐ ┌──────────────┐ ┌─────┴────────┐
│   Market     │ │ Quantitative │ │    Quant     │
│  Structure   │ │   Analyst    │ │ Visualization│
│  Researcher  │ │ (Data/Nums)  │ │   Analyst    │
│ (Qualitative)│ │              │ │  (Charts)    │
└──────────────┘ └──────────────┘ └──────────────┘
```

---

### Agent Roles

#### 1. **Senior Market Analyst** (Primary Agent)
**Prompt**: `agents/prompts/01_senior_market_analyst.md`

**Role**: Orchestrator and final decision-maker

**Responsibilities**:
- Receive user questions
- Route simple queries (answer directly) vs complex queries (delegate)
- Review and approve final reports
- Handle follow-up questions
- Add senior analyst perspective and market context

**When to Invoke**: Always start here with user questions

---

#### 2. **Task Manager & Senior Researcher**
**Prompt**: `agents/prompts/02_task_manager.md`

**Role**: Research coordinator and project manager

**Responsibilities**:
- Break down complex questions into actionable research tasks
- Assign tasks to specialist agents (Market Researcher, Quantitative Analyst)
- Track progress and identify gaps
- Coordinate parallel and sequential research workstreams
- Compile comprehensive research packages for Report Reviewer

**When to Invoke**: Via delegation from Senior Market Analyst for complex queries

---

#### 3. **Market Structure Researcher**
**Prompt**: `agents/prompts/03_market_researcher.md`

**Role**: Qualitative analysis specialist

**Responsibilities**:
- Explain market participant behavior and motivations
- Document trading strategies and mechanisms
- Analyze cross-market relationships (options ↔ futures)
- Conduct autonomous web research for current developments
- Provide narrative explanations of market dynamics

**When to Invoke**: Via Task Manager for qualitative research needs

---

#### 4. **Quantitative Analyst**
**Prompt**: `agents/prompts/04_quantitative_analyst.md`

**Role**: Data extraction and validation specialist

**Responsibilities**:
- Extract volume data and market statistics
- Calculate market shares and ratios
- Validate all numbers with web cross-referencing
- Create data tables and summaries
- Assess data quality and confidence levels

**When to Invoke**: Via Task Manager for quantitative research needs

---

#### 5. **Report Reviewer & Synthesizer**
**Prompt**: `agents/prompts/05_report_reviewer.md`

**Role**: Quality assurance and report synthesis expert

**Responsibilities**:
- Review research for completeness, consistency, and quality
- Synthesize qualitative + quantitative findings into polished reports
- Create comprehensive glossaries for technical terms
- Format professional markdown reports
- Request revisions or approve for Senior Analyst review

**When to Invoke**: Via Task Manager after specialist research is complete

---

#### 6. **Quantitative Visualization Analyst**
**Prompt**: `agents/prompts/06_quant_visualization_analyst.md`

**Role**: Chart and diagram generation specialist

**Responsibilities**:
- Create publication-quality charts illustrating options concepts and Greek behavior
- Implement Black-Scholes pricing with realistic put skew for accurate visualizations
- Produce payoff/P&L diagrams, Greek profile charts, volatility surface plots, and scenario analysis charts
- Write self-contained Python scripts (matplotlib/numpy/scipy) saved to `scripts/`
- Output high-quality PNGs to `outputs/charts/`
- Follow consistent visual design standards (color palette, annotations, layout)

**Environment**: Python 3.14 venv (`.venv/`) with matplotlib, numpy, scipy

**When to Invoke**: Via Senior Market Analyst when reports need visual illustrations

---

## Key Features

### 1. **Autonomous Web Research**
- All agents can search the web independently
- **Required**: Always cross-reference knowledge base data with current sources
- Focus on official exchange data (CBOE, CME) and credible analysis
- See: `agents/tools/web_research_guide.md`

### 2. **Knowledge Base Catalog System**
- Indexed catalog of all reference documents
- Topic-based search capabilities
- Line-level references for precise sourcing
- See: `knowledge_base/catalog.md`

### 3. **Comprehensive Glossary Support**
- Technical terms explained inline and in dedicated glossary sections
- Consistent definitions across all reports
- Educational focus for readers

### 4. **Balanced Qualitative + Quantitative Analysis**
- Market structure explained (why/how)
- Data provided (how much/who)
- Context integrated (what it means)

### 5. **Rigorous Quality Control**
- Multiple quality gates (Task Manager, Report Reviewer, Senior Analyst)
- Source validation requirements
- Confidence level assessments
- Transparent about limitations

---

## Workflow

### Standard Research Process

```
User Question
    ↓
Senior Market Analyst (Phase 1: Reception & Assessment)
    ↓
    ├─ Simple Query → Direct Answer → END
    │
    └─ Complex Query → Delegate to Task Manager
                            ↓
                     (Phase 2: Planning)
                Task Manager breaks down query
                            ↓
                  ┌─────────┴─────────┐
                  ▼                   ▼
        (Phase 3: Research)   (Phase 3: Research)
     Market Researcher      Quantitative Analyst
     (Qualitative)          (Data/Numbers)
                  │                   │
                  └─────────┬─────────┘
                            ↓
                  (Phase 4: Integration)
                   Task Manager reviews
                   & compiles package
                            ↓
                  (Phase 5: Synthesis)
                    Report Reviewer
                  (QA & Report Building)
                            ↓
                  (Phase 6: Approval)
                 Senior Market Analyst
                 (Final Review & Delivery)
                            ↓
                    User receives report
                            ↓
                  (Phase 7: Follow-up)
                   Handle clarifications
```

**See detailed workflow**: `agents/workflows/standard_research_workflow.md`

---

## File Structure

```
agents/
├── README.md                          # This file - system overview
│
├── prompts/                           # Agent configuration
│   ├── 01_senior_market_analyst.md   # Primary orchestrator
│   ├── 02_task_manager.md            # Research coordinator
│   ├── 03_market_researcher.md       # Qualitative specialist
│   ├── 04_quantitative_analyst.md    # Data specialist
│   ├── 05_report_reviewer.md         # QA & synthesis
│   └── 06_quant_visualization_analyst.md  # Chart & diagram specialist
│
├── workflows/                         # Process documentation
│   └── standard_research_workflow.md # Step-by-step collaboration
│
├── tools/                             # Tool guides for agents
│   └── web_research_guide.md         # Web research methodology
│
└── templates/                         # Output templates
    ├── research_report_template.md   # Comprehensive reports
    └── quick_answer_template.md      # Brief Q&A format

knowledge_base/
├── catalog.md                         # Searchable document index
├── primary/                           # Core reference documents
│   └── SPX_OPTIONS_MARKET_STRUCTURE.md (symlinked)
└── supplementary/                     # Additional materials

outputs/
├── research_reports/                  # Generated comprehensive reports
├── quick_answers/                     # Generated quick answers
└── charts/                            # Generated chart PNGs

scripts/                               # Python chart/visualization scripts
```

---

## Usage Guide

### For Users: How to Ask Questions

**Good Questions** (specific, clear scope):
- "What percentage of SPX options volume comes from retail traders?"
- "How do market makers hedge their gamma exposure using ES futures?"
- "Compare institutional asset manager strategies vs volatility hedge funds"
- "Explain the impact of 0DTE options on market structure since 2022"

**Too Vague** (need clarification):
- "Tell me about options" → Which aspect? Market structure, strategies, pricing?
- "How does trading work?" → Which instruments? Which participants?

**Out of Scope** (system focuses on high-level structure, not execution):
- "What's the current SPX price?" → Real-time pricing (use market data)
- "Analyze trade flow at 3:47pm today" → Granular flow analysis
- "Recommend a specific trade" → Investment advice

### Starting a Research Session

1. **Invoke Senior Market Analyst** with your question
2. Senior Analyst will:
   - Answer simple questions directly (2-5 minutes)
   - Delegate complex questions to research team (15 minutes - 2 hours)
3. Receive comprehensive report or quick answer
4. Ask follow-up questions as needed

### Example Queries by Complexity

**Simple (Direct Answer)**:
- "What's the average daily volume of SPX options?"
- "Who are the main market makers?"
- "What does 0DTE mean?"

**Medium (Coordinated Research)**:
- "Explain dealer gamma hedging mechanics"
- "What motivates retail traders to use 0DTE options?"
- "How has 0DTE volume changed over time?"

**Complex (Full Research Workflow)**:
- "Analyze how different participant types use SPX options and their impact on ES futures"
- "Compare market structure on OPEX days vs normal days across all participant types"
- "Explain the relationship between dealer positioning, volatility regime, and market behavior"

---

## Configuration Specifications

### Agent Behavior Specifications

**Web Research**: Autonomous (agents search web without asking permission)

**Report Length**: Comprehensive (3-5 pages for complex topics)

**Data Validation**: Always cross-reference (all data validated with current web sources)

**Glossary**: Links provided when needed (technical terms explained inline + glossary section)

**Knowledge Base**: Index/catalog system (all documents indexed in `knowledge_base/catalog.md`)

### Quality Standards

**Sources**: 
- Tier 1 (Highest): Official exchanges (CBOE, CME)
- Tier 2: Recognized market data providers (SpotGamma, SqueezeMetrics)
- Tier 3: Financial news (Bloomberg, WSJ, Reuters)
- Tier 4: Academic research
- Tier 5: Industry commentary (use with caution)

**Confidence Levels**:
- **High**: Official exchange data, <3 months old, multiple sources confirm
- **Medium**: Credible estimates, 3-12 months old, single reputable source
- **Low**: Wide ranges, >12 months old, conflicting sources, speculation

**Data Freshness**: Flag data >6 months old, validate with current sources

---

## Example Research Outputs

### Simple Query Example

**User**: "What percentage of SPX volume comes from retail traders?"

**Output** (2-3 minutes):
```markdown
## Quick Answer: Retail Share of SPX Options Volume

Retail traders represent approximately **12-15% of total SPX options volume** 
($50-70B daily notional), though this share has grown rapidly since 2022 due to 
0DTE options popularity.

On 0DTE expiration days specifically, retail may comprise **60-70% of 0DTE 
volume**, making them the dominant force in this segment despite being a 
smaller overall market participant.

**Key Data**:
- Total retail volume: $50-70B daily (12-15% of total)
- 0DTE retail volume: ~$230B on expiration days (60-70% of 0DTE segment)

**Sources**: SPX_OPTIONS_MARKET_STRUCTURE.md, validated with CBOE Q4 2024 data

**Confidence**: High (official CBOE total volume, medium-confidence estimates 
for retail breakdown)
```

---

### Complex Query Example

**User**: "How do dealer gamma positions affect ES futures flows during OPEX?"

**Output** (30-60 minutes):
```markdown
# Research Report: Dealer Gamma Hedging Impact on ES Futures During OPEX

## Executive Summary

Dealer gamma positioning creates mechanical hedging flows in ES futures that 
amplify on options expiration (OPEX) days. When dealers are net short gamma 
(typical state), they must chase market moves by buying ES futures into rallies 
and selling into declines, creating feedback loops. On OPEX days, this effect 
intensifies due to elevated options volume ($800B-1.2T vs $400-500B normal days), 
driving ES futures volume 40-50% above normal levels.

## Key Findings

### Finding 1: Dealer Short Gamma Positioning
[Detailed explanation of how dealers end up short gamma...]

### Finding 2: Mechanical Hedging Requirements
[Step-by-step breakdown of delta hedging process...]

### Finding 3: OPEX Amplification Effect
[How expiration dynamics intensify hedging flows...]

### Finding 4: ES Futures Volume Impact
[Quantitative analysis of volume changes on OPEX...]

## Quantitative Summary
[Data tables with sources and confidence levels...]

## Market Implications
[What this means for market behavior, volatility, etc...]

## Glossary
[Technical terms defined...]

## Sources
[Complete source list with URLs and dates...]
```

---

## Best Practices

### For Agent Operators

1. **Start with Senior Market Analyst**: Always invoke primary agent first
2. **Trust the Workflow**: Let agents handle delegation and coordination
3. **Review Quality**: Check confidence levels and source citations
4. **Iterate**: Ask follow-up questions to deepen understanding
5. **Build Knowledge**: Add new documents to knowledge base as you expand

### For Adding Documents

1. Place in `knowledge_base/primary/` or `knowledge_base/supplementary/`
2. Update `knowledge_base/catalog.md` with full entry
3. Add topic index cross-references
4. Note limitations and validation requirements
5. Inform agents of new resources

### For System Maintenance

- **Monthly**: Review and update knowledge base catalog
- **Quarterly**: Validate that primary documents reflect current market structure
- **As Needed**: Add new agent prompts for specialized analysis (e.g., VIX markets)
- **Continuous**: Archive generated reports in `/outputs/` for future reference

---

## Limitations & Scope

### In Scope ✅
- High-level market structure analysis
- Participant identification and profiling
- Strategy explanations and motivations
- Volume breakdowns and market shares
- Cross-market relationships (options ↔ futures)
- Market dynamics and behavioral patterns
- Regulatory and structural context

### Out of Scope ❌
- Real-time pricing or quotes
- Specific trade recommendations
- Detailed order flow analysis (sub-second level)
- Portfolio construction advice
- Risk management for specific positions
- Legal or tax advice
- Individual stock analysis (focus is index derivatives)

---

## Troubleshooting

### Issue: Agent not finding information
**Solution**: Check `knowledge_base/catalog.md` to verify document coverage; may need to add new documents

### Issue: Research taking too long
**Solution**: Task Manager will escalate; may need to narrow scope or accept partial answer

### Issue: Conflicting information from multiple sources
**Solution**: Report Reviewer will flag; Senior Analyst makes final judgment call

### Issue: Data seems outdated
**Solution**: Agents are required to cross-reference with current web sources; check if validation was performed

### Issue: Question is ambiguous
**Solution**: Senior Market Analyst will request clarification before proceeding

---

## Future Enhancements

**Delivered**:
- ✅ Visual diagram generation — Quantitative Visualization Analyst (Agent #06)

**Planned**:
- Additional knowledge base documents (VIX, equity options, international markets)
- Specialized sub-agents for crisis analysis or regulatory research
- Integration with proprietary data sources (if available)
- Historical trend analysis capabilities
- Comparative studies across different market regimes

**Under Consideration**:
- Executive summary extraction from long documents
- Alert system for significant market structure changes
- Integration with quantitative backtesting frameworks

---

## Support & Feedback

**Documentation**:
- Agent Prompts: `agents/prompts/`
- Workflows: `agents/workflows/`
- Templates: `agents/templates/`
- Tools: `agents/tools/`

**Knowledge Base**:
- Catalog: `knowledge_base/catalog.md`
- Primary Docs: `knowledge_base/primary/`

**Contact**: [Your contact information or team]

---

## Version

**System Version**: 1.1  
**Created**: December 2024  
**Last Updated**: February 2026  
**Status**: Production Ready

---

**Ready to begin? Invoke the Senior Market Analyst with your market structure question!**
