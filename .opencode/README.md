# OpenCode Custom Agent Configuration

## Overview

This directory contains custom OpenCode agent configurations for the Financial Analysis project. These agents extend OpenCode's built-in capabilities with specialized domain expertise.

## Available Custom Agents

### 📊 Market Analyst

**Agent ID**: `market-analyst`

**Description**: Senior Market Analyst specializing in SPX options and futures market structure analysis. Expert in market participants, hedging dynamics, and cross-market relationships.

**Capabilities**:
- Market structure analysis
- Participant behavior research
- Options and futures market dynamics
- Dealer hedging analysis
- Cross-market relationships
- Volume and flow analysis
- Strategy explanations
- Data validation and cross-referencing

**Best For**:
- Analyzing SPX options and ES futures market structure
- Understanding market participant behavior and motivations
- Researching dealer positioning and hedging dynamics
- Explaining cross-market relationships and feedback loops
- Validating market data with current sources

---

## How to Use Custom Agents

### Method 1: Using OpenCode UI (Recommended)

1. Open OpenCode in this project directory
2. Press `Ctrl+P` (or `Cmd+P` on Mac) to open the command palette
3. Look for "Select Agent" or "Switch Agent" option
4. You should see "Market Analyst" alongside built-in agents like "build" and "plan"
5. Select "Market Analyst" to activate it

### Method 2: Using OpenCode Agent Selector

When OpenCode starts, you may see an agent selection prompt. The custom agents will appear in the list with their display names:
- **Market Analyst** 📊 - SPX options and futures market analysis

### Method 3: Direct Configuration

You can reference the agent in OpenCode configuration files or commands using the agent ID: `market-analyst`

---

## Agent Configuration Details

### Configuration File

- **Location**: `.opencode/agents/market-analyst.json`
- **Format**: JSON
- **Schema**: OpenCode Agent Configuration v1.0

### Context Files

The Market Analyst agent automatically loads these context files:
- `knowledge_base/catalog.md` - Document index
- `agents/README.md` - Agent system documentation
- `SPX_OPTIONS_MARKET_STRUCTURE.md` - Core market structure document
- `agents/workflows/standard_research_workflow.md` - Research workflows
- `agents/templates/research_report_template.md` - Report template
- `agents/templates/quick_answer_template.md` - Quick answer template

### Available Tools

The agent has access to:
- **read** - Read files from the knowledge base
- **grep** - Search content across documents
- **glob** - Find files by pattern
- **webfetch** - Validate data with current web sources
- **task** - Delegate complex research to sub-agents

---

## Example Usage

### Simple Query (Direct Answer)

```
User: "What percentage of SPX volume comes from retail traders?"

Market Analyst: 
## Quick Answer: Retail Share of SPX Options Volume

Retail traders represent approximately **12-15% of total SPX options volume** 
($50-70B daily notional), though this share has grown rapidly since 2022 due to 
0DTE options popularity.

**Source**: SPX_OPTIONS_MARKET_STRUCTURE.md (lines 145-152)

**Glossary**:
- **0DTE**: Zero days to expiration - options expiring on the same trading day
- **Notional value**: Face value of position (strike × contracts × multiplier)
```

### Complex Query (Comprehensive Research)

```
User: "How do dealer gamma positions affect ES futures flows during OPEX?"

Market Analyst:
I'm conducting comprehensive research on this topic. This will involve:
- Analyzing dealer gamma hedging mechanics
- Examining OPEX-specific dynamics
- Researching ES futures integration
- Validating current volume data with web sources

[Agent then uses Task tool to delegate research and returns with detailed report]
```

---

## Customizing Agents

### Adding New Agents

1. Create a new JSON file in `.opencode/agents/`
2. Follow the schema from `market-analyst.json`
3. Define:
   - `name` (unique ID)
   - `displayName` (shown in UI)
   - `description` (agent purpose)
   - `systemPrompt` (agent instructions)
   - `contextFiles` (auto-loaded files)
   - `capabilities` (what the agent can do)
   - `tools` (available tools)

### Modifying Existing Agents

1. Edit the JSON file in `.opencode/agents/`
2. Update the `systemPrompt` to change agent behavior
3. Modify `contextFiles` to change auto-loaded context
4. Adjust `capabilities` to reflect new features
5. Save and restart OpenCode to reload configuration

---

## File Structure

```
.opencode/
├── README.md                      # This file
└── agents/
    └── market-analyst.json        # Market Analyst agent configuration

Related Project Files:
├── knowledge_base/                # Knowledge base documents
│   ├── catalog.md                # Document index
│   ├── primary/                  # Core reference documents
│   └── supplementary/            # Additional materials
├── agents/                        # Agent system
│   ├── README.md                 # Agent documentation
│   ├── prompts/                  # Agent prompts
│   ├── workflows/                # Research workflows
│   ├── templates/                # Output templates
│   └── tools/                    # Tool guides
└── outputs/                       # Generated research
    ├── research_reports/         # Comprehensive reports
    └── quick_answers/            # Quick answers
```

---

## Troubleshooting

### Agent Not Appearing in OpenCode

1. Check that the JSON file is valid: `cat .opencode/agents/market-analyst.json | jq`
2. Verify the file is in the correct location: `.opencode/agents/`
3. Restart OpenCode to reload agent configurations
4. Check OpenCode logs for configuration errors

### Agent Not Loading Context Files

1. Verify that context files exist in the specified paths
2. Check that paths are relative to the project root
3. Ensure files are readable (check permissions)

### Agent Giving Unexpected Responses

1. Review the `systemPrompt` in the agent configuration
2. Check that `contextFiles` contain the expected information
3. Verify that the agent has access to required tools
4. Review agent behavior against the prompt instructions

---

## Support

For issues or questions about custom agents:

1. Review this README
2. Check agent configuration in `.opencode/agents/`
3. Review agent documentation in `agents/README.md`
4. Check OpenCode documentation at https://opencode.ai/docs

---

## Version History

**v1.0.0** (February 2026)
- Initial custom agent configuration
- Market Analyst agent for SPX options and futures analysis
- Integration with existing agent system architecture
- Context file auto-loading
- Tool access configuration

---

**For more information about the agent system, see `agents/README.md`**
