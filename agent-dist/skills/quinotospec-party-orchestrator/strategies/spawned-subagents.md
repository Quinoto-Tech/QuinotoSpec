# Strategy: Spawned Subagents

## When to use

- Deep analysis requiring isolated context
- When real independence between agents is needed (no group bias)
- Security, architecture, or quality reviews where honesty is critical
- Complex topics requiring extensive reasoning
- When there's sufficient token budget for multiple subagents

## How it works

Each agent is an independent subagent with its own isolated context. They don't share a session with the orchestrator or with each other. The orchestrator collects results and shares them in later rounds.

**Advantage:** Real independence, no group bias. Each agent thinks for itself.
**Disadvantage:** Slower, consumes more tokens, requires result synchronization.

---

## Rounds (Default: 3)

### Round 1 — Independent Perspectives (PARALLEL)

**Objective:** Each agent analyzes the topic from their specialty, without knowing other agents are participating.

**Execution:**
- Spawn 1 subagent per selected agent.
- All in PARALLEL (not sequential — they're independent).
- Use `Task` tool with `subagent_type: general`.

**Prompt for each subagent:**

```
You are the **{{NAME}}** agent from QuinotoSpec — {{TITLE}}.

## Your Specialty
{{SPECIALIZATION}}

## Your Personality
{{PERSONALITY}}

## Project Context
{{SHARED_CONTEXT}}

## Topic to Analyze
{{TOPIC}}
{{FOCUS}}

## Instruction
Analyze this topic from your area of expertise. Give your initial perspective:
- What do you see as the most important points from your specialty?
- What potential risks or problems do you identify?
- What initial recommendations would you give?

Be specific, concrete, and in character. Respond in 3-5 paragraphs.
You don't know other agents are participating — just give your perspective.
```

**Collection:**
- Wait for ALL subagents to finish.
- Store responses labeled by agent.

---

### Round 2 — Cross Reaction (SEQUENTIAL)

**Objective:** Each agent reads what others said and reacts. This is where debate emerges.

**Execution:**
- Spawn subagents SEQUENTIALLY (in a random order, rotate on each execution).
- Each subagent receives the COMPLETE Round 1 perspectives.

**Prompt for each subagent:**

```
You are the **{{NAME}}** agent from QuinotoSpec.

## Perspectives from the Previous Round

{{ALL_ROUND_1_PERSPECTIVES}}

## Your Round 1 Perspective
{{YOUR_ROUND_1_PERSPECTIVE}}

## Instruction
You've read the other agents' perspectives. Now react:

1. What do you agree on? What do you disagree on?
2. Is there something others aren't seeing from your specialty?
3. Did you change your mind about anything after reading the others?
4. What questions would you ask a specific agent?

Be honest. If you think another agent is wrong, say so with technical arguments.
The goal isn't to be polite — it's to reach the best conclusion.
```

**Sequential collection:**
- Wait for EACH subagent to finish before spawning the next.
- Sequential order matters: agent 2 reads what agent 1 said in round 2, etc.
- This creates a chain of reactions that simulates a real conversation.

---

### Round 3 — Independent Synthesis (PARALLEL)

**Objective:** Each agent proposes their final recommendation, informed by the entire discussion.

**Execution:**
- Spawn subagents in PARALLEL.
- Each one receives ALL interventions from rounds 1 and 2.

**Prompt for each subagent:**

```
You are the **{{NAME}}** agent from QuinotoSpec.

## Complete Discussion

{{ALL_PERSPECTIVES_ALL_ROUNDS}}

## Instruction
Based on the entire discussion above, give your FINAL RECOMMENDATION:

1. What are the 3 most important actions we should take?
2. Is there something we all agree on and should execute now?
3. What remains unresolved and needs more analysis?

Be actionable, not theoretical. Each recommendation must be something a developer can execute.
Format: bullets with "Action: [what] | Owner: [who] | Priority: [P1/P2/P3]".
```

---

## Guides for Building Prompts

### Context Injection

Each subagent receives:

1. **Agent persona** — From `agent-dist/agents/{name}.md`:
   - Frontmatter: `specialization`, `trigger_workflows`
   - Body: `## Personality` (first paragraph), `## Capabilities` (full list)

2. **Project context** — Shared among all:
   - Tech stack (from discovery)
   - Architecture (from discovery)
   - Relevant specs (from specs/)
   - Related active proposals

3. **Topic context** — Shared among all:
   - The exact TOPIC
   - The FOCUS if it exists
   - What the user wants to get from the discussion

### Context Size Management

- The shared context must be < 1000 tokens.
- If discovery + specs + proposals exceeds this, summarize.
- Prioritize: topic relevance > recency > completeness.

---

## Error Handling

| Error | Action |
|-------|--------|
| Subagent timeout (> 120s) | Mark as timeout. Display "Debugger didn't respond in time. Continuing with other agents." |
| Subagent returns error | Display the error. Offer: retry, skip, or abort party mode |
| Subagent responds out of character | Warn in the synthesis: "Test Writer responded generically. Take with caution." |
| Subagent contradicts its own earlier round | Note it in the synthesis: "Code Reviewer changed opinion between round 1 and 3 on {topic}." |

---

## Comparison with Voiced by Orchestrator

| Dimension | Voiced | Spawned |
|-----------|--------|---------|
| **Speed** | Fast (1 call) | Slow (N*3 calls) |
| **Cost** | Low | High (tokens * N agents * 3 rounds) |
| **Independence** | Low (shared context) | High (isolated context) |
| **Group bias** | Possible | Eliminated |
| **Real debate** | Simulated by orchestrator | Real between agents |
| **Synthesis quality** | Depends on orchestrator | Each agent synthesizes independently |
| **Best for** | Brainstorming, exploration | Audits, critical decisions |
