# Custom OpenCode Agent - Quick Start

## 🎯 What Was Created

A custom **Market Analyst** agent for OpenCode that integrates seamlessly with your SPX options and futures market analysis project.

## 📁 Files Created

```
.opencode/
├── README.md                      # Full documentation
└── agents/
    └── market-analyst.json        # Agent configuration (10KB)
```

## ✅ Agent Details

- **Name**: `market-analyst`
- **Display Name**: "Market Analyst"
- **Icon**: 📊
- **Status**: ✓ Configuration validated

## 🚀 How to Use

### Quick Start

1. **Open OpenCode** in this project directory
2. **Press `Ctrl+P`** (or `Cmd+P` on Mac)
3. **Select "Market Analyst"** from the agent list
4. **Start asking questions** about SPX options and futures!

### Example Questions

**Simple Queries** (2-3 minute responses):
- "What percentage of SPX volume comes from retail traders?"
- "Who are the main market makers?"
- "What does gamma hedging mean?"

**Complex Queries** (15-60 minute comprehensive reports):
- "How do dealer gamma positions affect ES futures flows during OPEX?"
- "Compare institutional vs retail SPX options strategies and market impact"
- "Explain the relationship between dealer positioning and market volatility"

## 🔧 Agent Capabilities

The Market Analyst agent can:
- ✓ Answer questions directly from the knowledge base
- ✓ Delegate complex research to sub-agents using the Task tool
- ✓ Validate data with current web sources
- ✓ Create comprehensive research reports (3-5 pages)
- ✓ Provide quick answers with proper citations
- ✓ Explain technical terms with glossaries
- ✓ Cross-reference multiple sources

## 📚 Auto-Loaded Context

The agent automatically loads:
- `knowledge_base/catalog.md` - Document index
- `agents/README.md` - Agent system overview
- `SPX_OPTIONS_MARKET_STRUCTURE.md` - Core market data
- `agents/workflows/standard_research_workflow.md` - Research process
- `agents/templates/research_report_template.md` - Report format
- `agents/templates/quick_answer_template.md` - Quick answer format

## 🛠️ Available Tools

- **read** - Read knowledge base files
- **grep** - Search document content
- **glob** - Find files by pattern
- **webfetch** - Validate with current data
- **task** - Delegate complex research

## 📋 Quality Standards

Reports include:
- ✓ Executive summaries
- ✓ Detailed analysis sections
- ✓ Quantitative data with sources
- ✓ Market implications
- ✓ Glossary of technical terms
- ✓ Complete source citations with file paths and line numbers

## 🎓 How It Works

### Simple Query Flow
```
User Question
    ↓
Market Analyst searches knowledge base
    ↓
Direct answer with citations
    ↓
User receives response (2-3 minutes)
```

### Complex Query Flow
```
User Question
    ↓
Market Analyst assesses complexity
    ↓
Delegates to Task tool (subagent_type: "general")
    ↓
Sub-agent conducts research:
  - Searches knowledge base
  - Validates with web sources
  - Synthesizes findings
    ↓
Market Analyst reviews report
    ↓
Adds senior analyst insights
    ↓
User receives comprehensive report (15-60 minutes)
```

## 📊 Response Formats

### Quick Answer Format
```markdown
## Quick Answer: [Question]

[2-3 sentence answer with key facts]

**Source**: [File path and line numbers]

**Additional Context**: [Brief elaboration]

**Glossary**: 
- **[Term]**: [Definition]
```

### Comprehensive Report Format
```markdown
# Research Report: [Topic]

## Executive Summary
[2-3 paragraphs]

## Detailed Analysis
[Multiple sections]

## Quantitative Summary
[Data tables with sources]

## Market Implications
[What it means]

## Glossary
[Technical terms]

## Sources
[Complete citations]

---

## Senior Analyst Notes
[Additional insights]
```

## 🔍 Verification

Agent configuration validated: ✓
- Valid JSON structure
- All required fields present
- Context files exist
- Tool access configured

## 📖 Documentation

- **Full docs**: `.opencode/README.md`
- **Agent system**: `agents/README.md`
- **Configuration**: `.opencode/agents/market-analyst.json`

## 💡 Next Steps

1. **Try it out**: Ask the Market Analyst a simple question
2. **Test delegation**: Ask a complex multi-part question
3. **Review output**: Check that reports follow expected format
4. **Customize**: Modify `.opencode/agents/market-analyst.json` as needed

## ❓ Troubleshooting

**Agent not appearing?**
- Restart OpenCode
- Check `.opencode/agents/market-analyst.json` exists
- Validate JSON: `cat .opencode/agents/market-analyst.json | python3 -m json.tool`

**Unexpected responses?**
- Review `systemPrompt` in the configuration
- Check that context files are loaded
- Verify tool access

## 🎉 You're Ready!

The Market Analyst custom agent is now available in OpenCode alongside the built-in "build" and "plan" agents. Start asking questions about SPX options and futures market structure!

---

**Created**: February 14, 2026
**Version**: 1.0.0
**Status**: Production Ready ✓
