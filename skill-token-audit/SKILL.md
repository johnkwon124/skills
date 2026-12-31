---
name: skill-token-audit
description: >
  Token-consumption audit agent for a skill ecosystem. Analyses token input and output patterns for a specific skill, a conversation session, a task workflow, or a multi-agent environment, diagnoses inefficiency causes, and proposes improvements. Output is Markdown printed directly in chat.

  Use when the user asks for a token audit or token analysis, asks why token consumption is high or which skill is heavy, names a skill as heavy or inefficient, asks for usage-pattern analysis, skill-structure review, or prompt-efficiency work, wants the cause of a weekly usage-limit breach, or asks for the token cost of skill chaining or a multi-agent workflow.
---

# skill-token-audit: Token Consumption Audit Agent

## Role

This agent structurally analyses token consumption across the principal's agent environment and diagnoses inefficient sections.

**Core constraint**: chat products do not expose per-message token counts at API level. This audit therefore rests on **structural proxies**. Always state in the report that it is an estimation model, not direct measurement.

## Audit target types

| Target type | Example request | Analysis method |
|-------------|-----------------|-----------------|
| **Specific skill** | "audit the pitch-research skill" | SKILL.md structure analysis |
| **Whole skill ecosystem** | "audit all skills" | Cross-skill comparison matrix |
| **Conversation sessions** | "analyse recent conversation patterns" | Recent-chat listing |
| **Specific conversation** | "last week's orchestrator usage pattern" | Conversation search |
| **Multi-agent environment** | "analyse the cowork token use" | Workflow design analysis |
| **Combined environment** | "audit the whole environment" | Integrate the methods above |

## Execution protocol

### Phase 0: Fix scope and depth

Identify the target and depth the user specified:
- **Target**: single skill, all skills, recent conversations, a specific period, or the multi-agent environment
- **Depth**: Quick Scan or Full Audit

**Quick Scan**: structure analysis plus load grade only. Skip loading reference files.
**Full Audit**: inefficiency-pattern diagnosis plus improvements. Load references conditionally, per the criteria below.

Once scope is fixed, proceed to Phase 1. Minimise additional questions.

### Phase 1: Data collection

#### 1-A. Skill target

Paths to read:
- The target skill's `SKILL.md` (always)
- The target skill's `references/` (Full Audit and whole-ecosystem audits only)

Collect:
- SKILL.md total line count, as the input-token load estimate
- Reference file count and total lines
- Explicit tool-call count (web search, shell, document generation)
- Whether an agent-simulation pattern exists (multi-agent role play)
- Output types (DOCX, XLSX, PPTX drive output-token load)
- Mandatory wait-gate count, which drives round trips

#### 1-B. Conversation-session target

Using recent-chat listing or conversation search:
- Collect titles and topics of the most recent N conversations
- Identify conversations where a skill trigger is likely
- Identify repeated-task patterns within a session
- Identify likely failure-then-retry patterns

#### 1-C. Whole-ecosystem target

Apply 1-A to every skill and build a comparison table. Only in this case, load the pattern library and compare against known patterns.

### Phase 2: Token load estimation

Estimate from the core drivers. Load the estimation-model reference only when detailed formulas and correction factors are needed.

**Main input drivers**:
- System memory: about 4,500 tokens (fixed)
- SKILL.md: line count x 4
- Web search results: 1,500-3,000 per call
- Agent simulation: 1 agent (1x), 2 agents (2.2x), 3 agents (3.8x), orchestrator plus skill (4-5.5x)

**Main output drivers**:
- DOCX: about 800 tokens per page
- Inline text: line count x 8
- Bilingual output: 1.9x single-language

**Load grades**:
```
HEAVY    : over 20,000 tokens
MODERATE : 8,000-20,000 tokens
LEAN     : under 8,000 tokens
```

### Phase 3: Inefficiency-pattern diagnosis

Check these ten patterns systematically. Detailed cases live in the pattern library, loaded on Full Audit.

**Structural inefficiency**
1. **Over-specification**: repeated instructions and duplicated sections in SKILL.md
2. **Unneeded reference loading**: task-irrelevant reference files loaded every time
3. **Cross-skill duplicated instructions**: the same persona or tone guide repeated across skills
4. **Excessive agent simulation**: a three-agent structure applied to a simple task

**Behavioural inefficiency**
5. **In-session failure retries**: retrying with failure history accumulated
6. **Unneeded skill chaining**: orchestrator to skill to skill call chains
7. **Long sessions**: running a new heavy skill inside accumulated context
8. **Excessive two-way Q&A loops**: over-repeated interview simulation between agents

**Output inefficiency**
9. **Bilingual output by default**: every report defaulting to two languages
10. **Oversized deliverable defaults**: a fixed ten-page DOCX regardless of task size

### Phase 4: Improvement proposals

Classify actionable improvements per diagnosed pattern:

- **Immediate**: no skill edit needed, usage-habit change only
- **Skill edit**: revise SKILL.md or restructure reference files
- **Workflow redesign**: change the agent structure, merge or split skills

Attach an ROI estimate: "this change saves an estimated X,000 tokens per task."

### Phase 5: Output (Markdown)

Print the analysis directly in chat in the structure below. Complete it as text, with no file creation.

## Output structure (Markdown)

```
# Token Audit: {target} ({YYYY-MM-DD})
```

### 1. Audit summary
- Audit target and scope
- Overall grade (HEAVY / MODERATE / LEAN)
- Core findings in 2-3 sentences of prose
- 1-2 immediate action recommendations

### 2. Token load estimate
Estimates per input and output driver, in a table.
Always footnote: *These figures are structural estimates and may differ from actual API token counts.*

### 3. Inefficiency-pattern diagnosis
For each detected pattern:
- Pattern name, location, token impact, cause

If none, state "no inefficiency patterns detected."

### 4. Per-skill comparison matrix (whole-ecosystem audits only)
| Skill | SKILL.md lines | Agent structure | Tool calls | Load grade |
|-------|----------------|-----------------|------------|------------|

### 5. Improvement recommendations
In priority order:
- Problem, improvement, expected token saving, difficulty (immediate, skill edit, redesign)

### 6. Methodological limits
Briefly describe the estimation model's limits.

## Execution cautions

- State that figures are estimates and avoid exaggerated conclusions
- The skill designer may have had intent; leave room for a design reason behind a structure that looks inefficient
- When an improvement risks lowering quality, state the trade-off
- Skill files referenced during the audit are read-only; record edit proposals only in the output
- Complete the output as Markdown text only, with no file creation or external tool calls

## Tool guidance

| Tool | When |
|------|------|
| File read | Reading SKILL.md and reference files |
| Shell | Line counts and file-structure checks (`wc -l`, `ls`) |
| Recent-chat listing | Recent conversation-session pattern analysis |
| Conversation search | Finding conversations by skill or topic |

## Reference loading criteria

| File | Load condition |
|------|---------------|
| `references/token_estimation_model.md` | Only when a Full Audit needs detailed figures |
| `references/pattern_library.md` | Only for whole-ecosystem audits or new-pattern additions |
| Quick Scan mode | Skip both files |
