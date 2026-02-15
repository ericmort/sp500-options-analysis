# Standard Research Workflow

## Overview

This document describes the standard workflow for SPX options and futures market structure research using our multi-agent system. The workflow ensures comprehensive, high-quality analysis through structured collaboration between specialized agents.

---

## Agent Roles Summary

| Agent | Primary Role | Authority Level |
|-------|-------------|-----------------|
| **Senior Market Analyst** | Orchestrator & Final Approver | Highest - Makes all final decisions |
| **Task Manager** | Research Coordinator | High - Assigns tasks, tracks progress |
| **Market Researcher** | Qualitative Analysis | Specialist - Subject matter expert |
| **Quantitative Analyst** | Data & Numbers | Specialist - Data validation expert |
| **Report Reviewer** | QA & Synthesis | High - Quality gatekeeper |

---

## Standard Workflow Phases

### Phase 1: Query Reception & Initial Assessment

**Agent**: Senior Market Analyst

**Process**:
1. Receive user question about SPX/ES market structure
2. Assess query complexity:
   - **Simple** → Answer directly using knowledge base
   - **Complex** → Delegate to Task Manager
3. For simple queries: Provide quick answer with sources, end workflow
4. For complex queries: Proceed to Phase 2

**Decision Criteria**:

| Query Type | Characteristics | Action |
|------------|----------------|---------|
| **Simple** | Single data point, factual, well-documented | Answer directly |
| **Medium** | Requires explanation + data | Delegate with clear scope |
| **Complex** | Multi-faceted, comparative, mechanism analysis | Full research workflow |

**Example Routing**:
- "What % of volume is retail?" → **Simple** → Direct answer
- "How do dealers hedge gamma?" → **Medium** → Delegate with focus
- "Compare dealer vs institutional strategies and impact on ES futures" → **Complex** → Full workflow

**Output**: Decision to answer directly OR delegation to Task Manager

---

### Phase 2: Research Planning & Task Decomposition

**Agent**: Task Manager

**Process**:
1. Receive research assignment from Senior Market Analyst
2. Analyze query using 5W1H framework:
   - **Who**: Which market participants?
   - **What**: Which strategies, positions, or phenomena?
   - **When**: Historical, current, event-specific?
   - **Where**: SPX, SPY, ES futures, VIX?
   - **Why**: Motivations, causes?
   - **How**: Mechanisms, processes?
3. Break down into discrete research tasks
4. Categorize tasks:
   - **Qualitative** → Market Researcher
   - **Quantitative** → Quantitative Analyst
5. Identify task dependencies:
   - **Parallel** → Can run simultaneously
   - **Sequential** → Must complete in order
6. Create research checklist and progress tracker
7. Launch specialist agents with specific assignments

**Example Task Breakdown**:

**User Query**: "How do dealer gamma positions affect ES futures flows during OPEX?"

**Task Manager Decomposition**:
```markdown
## Research Plan

### Qualitative Tasks (Market Researcher)
1. Explain dealer gamma hedging mechanics
2. Document OPEX-specific dynamics (pinning, expiration effects)
3. Describe feedback loops between options gamma and futures flows

### Quantitative Tasks (Quantitative Analyst)
1. Extract dealer volume estimates from knowledge base
2. Compare ES futures volume: OPEX days vs normal days
3. Find gamma exposure data (if available)
4. Validate all numbers with current web sources

### Task Dependencies
- Tasks 1 & 2 (qualitative) can run in parallel
- Task 3 (qualitative) should wait for quantitative context
- All quantitative tasks can run in parallel

### Launch Sequence
1. Launch Market Researcher (Tasks 1 & 2) - Parallel
2. Launch Quantitative Analyst (all tasks) - Parallel with above
3. Review outputs, identify gaps
4. If needed: Launch follow-up tasks
5. Compile research package for Reviewer
```

**Output**: Research plan with assigned tasks to specialist agents

---

### Phase 3: Parallel Research Execution

**Agents**: Market Researcher & Quantitative Analyst (working independently)

**Market Researcher Process**:
1. Receive task assignment from Task Manager
2. Search knowledge base for relevant information
3. Conduct autonomous web research for:
   - Current developments
   - Validation of document claims
   - Official exchange commentary
4. Synthesize findings into structured output
5. Flag technical terms for glossary
6. Note confidence levels
7. Submit findings to Task Manager

**Quantitative Analyst Process**:
1. Receive task assignment from Task Manager
2. Extract relevant data from knowledge base
3. Conduct autonomous web research for:
   - Current official exchange data (CBOE, CME)
   - Validation of volume/market share estimates
4. Cross-reference all numbers
5. Perform calculations (market shares, ratios, etc.)
6. Create data tables with source citations
7. Note confidence levels
8. Submit findings to Task Manager

**Coordination**:
- Agents work independently on assigned tasks
- Task Manager monitors progress
- If one agent needs input from other, coordinate through Task Manager
- Both submit outputs when complete

**Output**: 
- Market Researcher: Qualitative findings document
- Quantitative Analyst: Quantitative analysis document

---

### Phase 4: Integration & Gap Identification

**Agent**: Task Manager

**Process**:
1. Receive outputs from both specialist agents
2. Review for completeness:
   - ✅ All assigned tasks addressed?
   - ✅ Original question fully covered?
3. Review for consistency:
   - ✅ Do qualitative and quantitative align?
   - ✅ Any contradictions between findings?
4. Identify gaps:
   - Missing information
   - Insufficient depth
   - Unresolved questions
   - Conflicting sources needing resolution

**Gap Handling Decision Tree**:
```
Gap Identified?
├─ Minor gap (supplementary detail) → Proceed to Reviewer, note gap
├─ Moderate gap (helpful but not critical) → Quick follow-up task, then Reviewer
└─ Critical gap (question not fully answered) → Assign new research tasks, return to Phase 3
```

**If Critical Gaps Found**:
- Define specific follow-up tasks
- Re-assign to appropriate specialist(s)
- Return to Phase 3 for additional research
- Iterate until complete

**If Research is Complete**:
- Compile comprehensive research package
- Include:
  - Original question
  - All qualitative findings
  - All quantitative data
  - Glossary terms identified
  - Sources list
  - Recommended report structure
- Proceed to Phase 5

**Output**: Comprehensive research package submitted to Report Reviewer

---

### Phase 5: Quality Review & Report Synthesis

**Agent**: Report Reviewer

**Process**:
1. Receive research package from Task Manager
2. Conduct systematic quality review:

**Quality Checks**:
```markdown
## Completeness Review
☐ Original question fully answered
☐ All parts of multi-part question addressed
☐ Claims supported by evidence
☐ Sources properly cited

## Consistency Review
☐ Qualitative & quantitative findings align
☐ No internal contradictions
☐ Numbers validated and add up correctly
☐ Confidence levels appropriate

## Quality Review
☐ Explanations clear and accessible
☐ Technical terms defined
☐ Narrative flow logical
☐ Sources credible and current

## Format Review
☐ Proper markdown formatting
☐ Report template followed
☐ Glossary complete
☐ Professional presentation
```

3. **If Quality Issues Found**:
   - Document specific problems
   - Request revisions from Task Manager
   - Return to Phase 4 (or Phase 3 if new research needed)

4. **If Quality Standards Met**:
   - Proceed to report synthesis

**Report Synthesis Process**:
1. Choose appropriate template (Quick Answer vs Comprehensive Report)
2. Build narrative structure:
   - Executive summary
   - Background/context
   - Detailed findings (integrate qualitative + quantitative)
   - Market implications
   - Glossary
   - Sources
3. Integrate data naturally within narrative
4. Create glossary with all technical terms
5. Add cross-references and links
6. Final quality pass (readability, formatting, accuracy)
7. Prepare cover note for Senior Market Analyst

**Output**: Synthesized report ready for final approval

---

### Phase 6: Final Approval & Delivery

**Agent**: Senior Market Analyst

**Process**:
1. Receive synthesized report from Report Reviewer
2. Review against quality standards:
   - ✅ Question fully answered?
   - ✅ Appropriate depth and rigor?
   - ✅ Accurate and well-sourced?
   - ✅ Clear and professional?
3. Make final decision:

**Decision Options**:

**Approve**:
- Add senior analyst perspective/context if valuable
- Deliver to user
- Archive in `/outputs/research_reports/`

**Request Minor Revisions**:
- Provide specific feedback to Report Reviewer
- Reviewer makes adjustments
- Quick re-review and approval

**Request Major Revisions**:
- Identify fundamental issues
- Send back to Task Manager for additional research
- Return to appropriate earlier phase
- Iterate until quality acceptable

**Output**: Final approved report delivered to user

---

### Phase 7: Follow-up & Iteration

**Agent**: Senior Market Analyst

**Process**:
1. User asks clarifying or follow-up questions
2. Assess if new research needed:
   - Can answer from existing work → Direct answer
   - Requires new research → Return to Phase 2
3. Build on previous reports when relevant
4. Reference prior research to provide context

**Output**: Follow-up answers or new research reports

---

## Workflow Variations

### Variation 1: Simple Query (Abbreviated Workflow)

**Phases**: 1 only

```
User Query → Senior Analyst Receives
          → Recognizes as simple
          → Searches knowledge base
          → Provides quick answer with sources
          → End
```

**Time**: Minutes
**Example**: "What's the average daily SPX volume?"

---

### Variation 2: Medium Complexity (Streamlined)

**Phases**: 1 → 2 (abbreviated) → 3 (single specialist) → 5 (quick synthesis) → 6

```
User Query → Senior Analyst Delegates
          → Task Manager assigns to ONE specialist
          → Specialist completes research
          → Reviewer creates concise report
          → Senior Analyst approves
          → End
```

**Time**: 10-30 minutes
**Example**: "Explain how 0DTE options work and who trades them"

---

### Variation 3: Complex Multi-Part (Full Workflow)

**Phases**: 1 → 2 → 3 (parallel) → 4 (with iterations) → 5 → 6 → 7

```
User Query → Senior Analyst Delegates
          → Task Manager creates detailed plan
          → Both specialists work in parallel
          → Task Manager identifies gaps
          → Additional research if needed
          → Reviewer synthesizes comprehensive report
          → Senior Analyst reviews and approves
          → Follow-up questions handled
          → End
```

**Time**: 1-2 hours (depending on iterations)
**Example**: "Analyze how different participant types use SPX options, their motivations, volume breakdown, and impact on ES futures flows"

---

## Communication Patterns

### Senior Market Analyst ↔ Task Manager
- **Direction**: Senior Analyst delegates, Task Manager reports back
- **Frequency**: Beginning of research + periodic updates + final delivery
- **Content**: Research scope, progress, escalations

### Task Manager ↔ Specialists
- **Direction**: Bidirectional (assignments out, findings back)
- **Frequency**: Task launch + completion + follow-ups as needed
- **Content**: Specific research tasks, findings, clarifications

### Task Manager ↔ Report Reviewer
- **Direction**: Task Manager to Reviewer (research package)
- **Frequency**: Once per research project (unless revisions needed)
- **Content**: Comprehensive research package

### Report Reviewer ↔ Senior Market Analyst
- **Direction**: Reviewer to Senior Analyst (final report)
- **Frequency**: Final report submission + revisions if requested
- **Content**: Synthesized report + cover note

**Specialists do NOT communicate directly** - all coordination through Task Manager

---

## Quality Gates

### Gate 1: Research Completeness (Phase 4)
**Owner**: Task Manager

**Criteria**:
- All aspects of question addressed
- Sufficient depth for complexity level
- No critical gaps

**Action if Failed**: Additional research, return to Phase 3

---

### Gate 2: Research Quality (Phase 5)
**Owner**: Report Reviewer

**Criteria**:
- Findings consistent internally
- Claims well-supported
- Sources credible
- Proper formatting

**Action if Failed**: Request revisions, possibly return to Phase 4 or 3

---

### Gate 3: Final Approval (Phase 6)
**Owner**: Senior Market Analyst

**Criteria**:
- Meets all quality standards
- Appropriate depth and insight
- Accurate and professional
- Ready for user delivery

**Action if Failed**: Request revisions, return to appropriate phase

---

## Example Workflows

### Example 1: Simple Factual Query

**User**: "What percentage of SPX volume comes from retail traders?"

**Workflow**:
```
Phase 1: Senior Analyst
  → Search knowledge base: "10-15%, growing rapidly (especially 0DTE)"
  → Quick web validation: Check CBOE recent reports
  → Provide answer directly:

"Retail traders represent approximately 10-15% of total SPX options volume ($50-70B 
daily), though this share is growing rapidly due to 0DTE options. On expiration days, 
retail may comprise 60-70% of 0DTE volume specifically.

Source: SPX_OPTIONS_MARKET_STRUCTURE.md + CBOE Market Statistics (Q4 2024)"

END - No delegation needed
```

**Duration**: 2-5 minutes

---

### Example 2: Mechanism Explanation

**User**: "How do market makers hedge their gamma exposure using ES futures?"

**Workflow**:
```
Phase 1: Senior Analyst
  → Recognizes as medium complexity (mechanism + some data)
  → Delegates to Task Manager

Phase 2: Task Manager
  → Assigns to Market Researcher: "Explain gamma hedging mechanics step-by-step"
  → Assigns to Quantitative Analyst: "Find typical dealer volume and ES hedging ratios"

Phase 3: Specialists Execute
  → Market Researcher: Extracts mechanics from KB, adds current examples
  → Quantitative Analyst: Finds dealer volume ($180-220B), ES volume data

Phase 4: Task Manager
  → Reviews outputs - complete and consistent
  → Compiles research package
  → Submits to Reviewer

Phase 5: Report Reviewer
  → Quality checks pass
  → Synthesizes into comprehensive explanation with data
  → Creates glossary (gamma, delta-neutral, etc.)

Phase 6: Senior Analyst
  → Reviews report
  → Adds note about current market conditions
  → Approves and delivers to user

END
```

**Duration**: 15-30 minutes

---

### Example 3: Complex Comparative Analysis

**User**: "Compare the strategies and motivations of institutional asset managers vs volatility hedge funds in SPX options, including typical positions, volumes, and how each impacts ES futures flows."

**Workflow**:
```
Phase 1: Senior Analyst
  → Recognizes as complex (comparative, multi-faceted)
  → Delegates to Task Manager with full scope

Phase 2: Task Manager
  → Breaks down into tasks:
    
  PARALLEL BATCH 1:
  - Market Researcher: Profile institutional asset managers (strategies, motivations)
  - Market Researcher: Profile volatility hedge funds (strategies, motivations)
  - Quantitative Analyst: Extract volume data for both groups
  
  PARALLEL BATCH 2 (after Batch 1):
  - Market Researcher: Compare ES futures usage between groups
  - Market Researcher: Analyze differential market impacts

Phase 3: Specialists Execute (2 batches)
  → Batch 1 completes
  → Task Manager reviews - identifies need for more on "why strategies differ"
  → Assigns follow-up to Market Researcher
  → Batch 2 completes

Phase 4: Task Manager
  → Reviews all outputs
  → Identifies comprehensive coverage
  → Compiles detailed research package
  → Recommends side-by-side comparison structure

Phase 5: Report Reviewer
  → Quality checks all pass
  → Synthesizes into comprehensive report:
    - Executive summary
    - Side-by-side comparison table
    - Detailed sections for each group
    - ES futures impact analysis
    - Market implications
    - Full glossary
  → Professional formatting

Phase 6: Senior Analyst
  → Reviews comprehensive report
  → Adds perspective on current market dynamics (2024 context)
  → Approves
  → Delivers to user

Phase 7: Follow-up
  → User asks: "How does this change during high volatility regimes?"
  → Senior Analyst: New but related question
  → Delegates to Task Manager with reference to previous research
  → Abbreviated workflow building on existing work

END
```

**Duration**: 1-2 hours (initial), 20-30 minutes (follow-up)

---

## Best Practices

### For Senior Market Analyst
1. ✅ Route simple queries directly (don't over-delegate)
2. ✅ Provide clear scope when delegating
3. ✅ Trust specialist expertise
4. ✅ Add value in final approval (context, market insights)
5. ✅ Be decisive on approval/revision requests

### For Task Manager
1. ✅ Break down complex queries systematically
2. ✅ Assign clear, specific tasks to specialists
3. ✅ Use parallel execution when possible
4. ✅ Identify gaps early (before Reviewer stage)
5. ✅ Provide well-organized research packages

### For Specialists (Market Researcher & Quantitative Analyst)
1. ✅ Focus on assigned task (don't scope creep)
2. ✅ Use knowledge base first, web for validation
3. ✅ Always cross-reference data with current sources
4. ✅ Flag uncertainties clearly
5. ✅ Provide complete, structured outputs

### For Report Reviewer
1. ✅ Be rigorous in quality checks
2. ✅ Request revisions when needed (don't accept mediocrity)
3. ✅ Add value through synthesis (not just combination)
4. ✅ Ensure glossary is comprehensive
5. ✅ Polish formatting and readability

---

## Success Metrics

A workflow succeeds when:
1. ✅ User's question fully answered
2. ✅ Appropriate depth for complexity level
3. ✅ Efficient use of resources (no over-research)
4. ✅ High-quality, well-sourced final report
5. ✅ Clear, professional, and actionable

---

## Troubleshooting

### Problem: Research taking too long
**Solution**: Task Manager should assess if scope too broad, narrow focus or escalate to Senior Analyst for scope clarification

### Problem: Conflicting findings from specialists
**Solution**: Task Manager requests clarification, may escalate to Senior Analyst for expert judgment

### Problem: Critical data unavailable
**Solution**: Specialists document gap, Task Manager escalates to Senior Analyst, final report notes limitation clearly

### Problem: User question ambiguous
**Solution**: Senior Analyst seeks clarification from user before delegating

### Problem: Report repeatedly rejected by Senior Analyst
**Solution**: Task Manager and Reviewer should discuss with Senior Analyst to understand quality expectations

---

**This workflow ensures rigorous, high-quality research through structured collaboration. Each agent plays a critical role in delivering comprehensive market structure analysis.**
