# Quick Start Guide - SPX Market Structure AI Agents

## 5-Minute Overview

This system provides AI-powered research on SPX options and ES futures market structure. Ask questions about market participants, trading strategies, volumes, and market dynamics - receive comprehensive, well-sourced analysis.

---

## How It Works

```
You ask a question
    ↓
Senior Market Analyst receives it
    ↓
Simple question? → Direct answer (2-5 min)
Complex question? → Research team analyzes (15-60 min)
    ↓
Receive comprehensive report
```

---

## Getting Started (3 Steps)

### Step 1: Understand What the System Does

**Good For**:
- ✅ "Who are the main players in SPX options and what do they do?"
- ✅ "How do market makers hedge their gamma exposure?"
- ✅ "What's the volume breakdown by participant type?"
- ✅ "Explain 0DTE options and their market impact"

**Not For**:
- ❌ Real-time pricing or specific trade recommendations
- ❌ Individual stock analysis
- ❌ Investment advice

### Step 2: Read the Core Document

**File**: `SPX_OPTIONS_MARKET_STRUCTURE.md`

This 333-line document is the foundation. Skim it to understand:
- The 7 market participant types
- How options and futures interact
- Key market dynamics (0DTE, OPEX, dealer positioning)

**Time**: 15-20 minutes to skim, 45 minutes to read thoroughly

### Step 3: Try the Agent System

**Using OpenCode or similar LLM agent framework**:

1. Load the **Senior Market Analyst** prompt: `agents/prompts/01_senior_market_analyst.md`
2. Give it access to:
   - Knowledge base (`knowledge_base/`)
   - Web fetch capabilities
   - Task tool (to call sub-agents)
3. Ask your question!

---

## Example Usage Session

### Simple Question

**You**: "What percentage of SPX options volume comes from retail traders?"

**Senior Market Analyst**:
```markdown
## Quick Answer: Retail Share of SPX Options Volume

Retail traders represent approximately 12-15% of total SPX options volume 
($50-70B daily), though this share has grown rapidly since 2022 due to 0DTE options.

On 0DTE expiration days specifically, retail may comprise 60-70% of 0DTE volume, 
making them the dominant force in this segment.

**Key Data**:
- Total retail: $60B daily (12% of $500B total)
- 0DTE retail: ~$230B on expiration days (60-70% of 0DTE)

**Sources**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 96-120), validated with 
CBOE Q4 2024 data

**Confidence**: High
```

**Time**: 2-3 minutes

---

### Complex Question

**You**: "How do dealer gamma positions affect ES futures flows during options expiration?"

**Senior Market Analyst** → Delegates to Task Manager → Coordinates research:

**Task Manager**:
- Assigns qualitative research to Market Researcher (explain mechanisms)
- Assigns quantitative research to Quantitative Analyst (find volume data)
- Both agents work in parallel

**Market Researcher** produces:
- Explanation of gamma hedging mechanics
- OPEX dynamics and pinning effects
- Step-by-step breakdown of feedback loops

**Quantitative Analyst** produces:
- ES futures volume: Normal vs OPEX days
- Dealer volume estimates
- Gamma exposure data (if available)

**Task Manager** → Compiles package → Sends to Report Reviewer

**Report Reviewer**:
- Synthesizes qualitative + quantitative findings
- Creates comprehensive report with glossary
- Validates quality, consistency, completeness

**Report Reviewer** → Sends to Senior Market Analyst

**Senior Market Analyst**:
- Reviews final report
- Adds market context
- Approves and delivers to you

**You receive**:
```markdown
# Research Report: Dealer Gamma Hedging Impact on ES Futures During OPEX

## Executive Summary
[2-3 sentence synthesis]

## Key Findings

### Finding 1: Dealer Short Gamma Positioning
[Detailed explanation with data...]

### Finding 2: Mechanical Hedging Requirements
[Step-by-step process...]

### Finding 3: OPEX Amplification Effect
[How expiration intensifies flows...]

### Finding 4: ES Futures Volume Impact
[Quantitative analysis...]

## Market Implications
[What this means for trading, volatility, etc.]

## Glossary
[All technical terms explained]

## Sources
[Full citations with URLs and dates]
```

**Time**: 30-60 minutes

---

## File Map: Where to Find What

| I Want To... | Go Here |
|--------------|---------|
| **Understand the system** | `agents/README.md` |
| **See the workflow** | `agents/workflows/standard_research_workflow.md` |
| **Use an agent** | `agents/prompts/[agent_name].md` |
| **Find a document** | `knowledge_base/catalog.md` |
| **See output templates** | `agents/templates/` |
| **Learn web research** | `agents/tools/web_research_guide.md` |
| **Read market structure** | `SPX_OPTIONS_MARKET_STRUCTURE.md` |

---

## Agent Quick Reference

### When to Use Which Agent

**Start Here Always**:
- **Senior Market Analyst** (`01_senior_market_analyst.md`)
  - Receives all questions
  - Routes simple vs complex
  - Final approver

**Delegated By Senior Analyst**:
- **Task Manager** (`02_task_manager.md`)
  - Breaks down complex questions
  - Coordinates research team

**Delegated By Task Manager**:
- **Market Researcher** (`03_market_researcher.md`)
  - Explains concepts, strategies, behaviors
  - Conducts qualitative analysis
  
- **Quantitative Analyst** (`04_quantitative_analyst.md`)
  - Finds and validates numbers
  - Creates data tables

**Receives From Task Manager**:
- **Report Reviewer** (`05_report_reviewer.md`)
  - Quality assurance
  - Synthesizes reports

**Flow**: You → Senior Analyst → (optionally) Task Manager → Specialists → Reviewer → Senior Analyst → You

---

## Common Questions

### "How do I load the agents?"

**Using OpenCode or similar**:
1. Load agent prompt from `agents/prompts/`
2. Provide access to:
   - `knowledge_base/` directory
   - WebFetch tool for web research
   - Task tool to spawn sub-agents
3. Set working directory to project root

### "Do I need all 5 agents for every question?"

**No!** 
- Simple questions: Senior Analyst only
- Medium questions: Senior Analyst + 2-3 agents
- Complex questions: Full team of 5

The Senior Analyst decides what's needed.

### "Can agents search the web?"

**Yes** - they have full autonomy to:
- Validate data with CBOE, CME
- Find recent market developments
- Cross-reference all statistics

See `agents/tools/web_research_guide.md` for details.

### "How accurate is the information?"

**Quality Controls**:
- Always cite sources (knowledge base + web)
- Cross-reference all data >6 months old
- Provide confidence levels (High/Medium/Low)
- Multiple review gates before final approval

### "Can I add my own documents?"

**Yes!**
1. Place in `knowledge_base/supplementary/`
2. Update `knowledge_base/catalog.md`
3. Agents will automatically search it

---

## Tips for Best Results

### Ask Specific Questions
✅ **Good**: "How do volatility hedge funds use SPX options and what motivates them?"
❌ **Vague**: "Tell me about options"

### Indicate Desired Depth
✅ "Provide a comprehensive analysis of..."
✅ "Give me a quick overview of..."

### Ask Follow-ups
The system builds on previous answers - ask follow-up questions to go deeper

### Check Confidence Levels
Reports include confidence assessments - pay attention to High/Medium/Low

---

## Troubleshooting

**Issue**: Agent can't find information
→ Check `knowledge_base/catalog.md` - may need to add documents

**Issue**: Response seems outdated
→ Agents should auto-validate with web; check if cross-referencing was done

**Issue**: Question not understood
→ Senior Analyst will ask for clarification - provide more specifics

**Issue**: Taking too long
→ Complex questions can take 30-60 min; Task Manager monitors and escalates if blocked

---

## Next Steps

### Beginner
1. ✅ Read this guide (you're here!)
2. ✅ Skim `SPX_OPTIONS_MARKET_STRUCTURE.md`
3. ✅ Try a simple question with Senior Market Analyst
4. ✅ Review the output

### Intermediate
1. ✅ Read `agents/README.md` in full
2. ✅ Review `agents/workflows/standard_research_workflow.md`
3. ✅ Try a complex multi-part question
4. ✅ Examine how agents collaborate

### Advanced
1. ✅ Study all agent prompts
2. ✅ Add your own documents to knowledge base
3. ✅ Customize agent prompts for your use case
4. ✅ Build specialized sub-agents

---

## Quick Command Reference

### Using OpenCode Task Tool

**Invoke Senior Market Analyst**:
```
task(
  description="Analyze SPX market structure", 
  prompt="[Your question here]",
  subagent_type="general"
)
```

**The Senior Analyst will handle all delegation** - you don't need to invoke other agents directly.

---

## Resources

**Documentation**:
- `README.md` - Project overview
- `agents/README.md` - Full agent documentation
- `agents/workflows/standard_research_workflow.md` - Detailed workflow
- `knowledge_base/catalog.md` - Document index

**Core Reference**:
- `SPX_OPTIONS_MARKET_STRUCTURE.md` - Foundation document (333 lines)

**Templates**:
- `agents/templates/research_report_template.md` - Comprehensive reports
- `agents/templates/quick_answer_template.md` - Quick answers

---

**Ready? Start with a question for the Senior Market Analyst!**

Example first questions:
- "What are the main types of SPX options market participants?"
- "Explain how 0DTE options work and their market impact"
- "How do dealer gamma positions affect market behavior?"
