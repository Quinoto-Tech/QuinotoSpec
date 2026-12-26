---
name: quinotospec-party-mode
description: Multi-agent round table — agents discuss, debate, and collaborate in character on a topic
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.party-mode` command delegates here by file.

# Skill: Party Mode

Gathers QuinotoSpec's specialized agents at a round table to discuss a topic from multiple perspectives. Agents interact in character — they debate, challenge, build on each other's ideas, and reach more robust conclusions than any individual agent.

**Two execution modes:**
- **Voiced by Orchestrator** (default): The main agent voices 2-4 agents in a fluid exchange. Fast, conversational.
- **Spawned Subagents** (`--subagents`): Genuinely independent subagents. For deep analysis and honest reviews.

---

## Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `TOPIC` | Yes | The topic or question to discuss |
| `--agents <list>` | No | Agents to include (comma-separated). Default: most relevant |
| `--rounds <N>` | No | Number of discussion rounds (default: 3) |
| `--subagents` | No | Use independent subagents instead of voicing |
| `--focus <aspect>` | No | Focus the discussion on a specific aspect |
| `--output <path>` | No | Save the transcript (default: display in console) |

---

## Step 0 — Resolve the Roster

1. Scan `agent-dist/agents/` (or `.quinoto-spec/agents/` if an override exists) to list available agents.
2. Read each agent's frontmatter: `name`, `specialization`, `trigger_workflows`.
3. If `--agents` was passed, filter only those. Validate they exist.
4. If `--agents` was NOT passed:
   - Analyze the `TOPIC` to infer which specialties are relevant.
   - Select 2-4 agents whose specialties cover the topic.
   - Show the selection: `Selected agents: Architect (design), Security Auditor (vulnerabilities), Test Writer (coverage).`
   - Ask for confirmation. The user can add/remove agents.

---

## Step 1 — Define the Context

1. If the project has `.quinoto-spec/`, read relevant context:
   - `.quinoto-spec/discovery/` for stack and architecture
   - `.quinoto-spec/specs/` for current requirements
   - Active `.quinoto-spec/proposals/` for ongoing initiatives
2. Build a context summary to share with all agents.
3. If `--focus`, add the specific aspect to the context.

---

## Step 2 — Execute the Round Table

### Voiced by Orchestrator Mode (default)

The main agent (orchestrator) executes the rounds by voicing each agent in character.

**Orchestrator rules:**

1. **Never break the 4th wall** — Don't say "now the Architect speaks." Just change voice.
2. **Short turns** — 2-4 sentences per intervention. This is a conversation, not reports.
3. **People clash** — If everyone agrees, the orchestrator MUST inject a contrarian viewpoint. Premature consensus is a failure mode.
4. **Build on ideas** — Each agent can reference what another said: "The Architect is right about latency, but is underestimating maintenance cost..."
5. **Health monitoring**:
   - If everyone agrees for 2 consecutive turns → inject contrarian perspective
   - If the discussion goes in circles → name the impasse and suggest next step
   - If one agent dominates → give turns to those who haven't spoken
6. **The user directs** — The user can interrupt at any time:
   - "Security Auditor, what do you think about that?"
   - "Bring in the Test Writer"
   - "Dig deeper into that point"
   - "Next topic"

**Format for each intervention:**

```
🛡️ **Security Auditor:** The POST /api/users endpoint doesn't validate Content-Type. An attacker could send XML and exploit the parser. I recommend adding strict validation and a WAF.

🏗️ **Architect:** I agree with the risk, but adding a WAF now is premature. Let's first validate inputs at the middleware layer. If traffic grows, then we evaluate WAF.
```

**Round structure:**

| Round | Objective | Dynamic |
|-------|-----------|---------|
| **Round 1 — Perspectives** | Each agent gives their initial view of the topic | 1 intervention per agent |
| **Round 2 — Debate** | Agents react to each other's perspectives | 2-3 total interventions, focus on friction points |
| **Round 3 — Synthesis** | Agents converge on actionable recommendations | 1 final intervention per agent, focused on "what to do" |

If `--rounds` is different, adjust the structure.

### Spawned Subagents Mode (`--subagents`)

For deep analysis and honest reviews. Each agent is an independent subagent with isolated context.

1. **First round — Independent:**
   - Spawn one subagent per selected agent, IN PARALLEL.
   - Each subagent receives:
     - Their personality and specialization definition
     - The project context
     - The TOPIC and `--focus` if applicable
     - Instruction: "Give your initial perspective on this topic, in character."
   - Collect all responses.

2. **Second round — Reaction:**
   - Spawn subagents SEQUENTIALLY (they need to see what others said).
   - Each subagent receives the Round 1 perspectives.
   - Instruction: "React to what the other agents said. Where do you agree? Where do you disagree? What's missing?"

3. **Third round — Synthesis:**
   - Spawn subagents in PARALLEL with all previous interventions.
   - Instruction: "Based on the entire discussion, what is your final recommendation? Be specific and actionable."

---

## Step 2b — Decision Alignment (Grill, adaptive)

After the debate rounds and before offering a post-action, align with the user on important decisions that remain open. This phase is default and adaptive; if there are no important pending decisions, announce it and continue without interrogation.

1. Review the shared context and discussion. Classify findings as:
   - **Facts:** backed by Discovery, specs, proposals, code, tests, or documentation; cite the source when available.
   - **User decisions:** explicit choices made during this session.
   - **Assumptions/recommendations:** agent proposals that aren't yet approved decisions.
   - **Dissent and open questions:** still-viable alternatives, unknowns, and dependencies.
2. Don't ask the user about facts the agent can investigate in the repo or accessible documentation. If a fact requires deeper investigation, do it first; if it can't be verified, declare it as unknown rather than turning it into a preference question.
3. Build a decision tree. Only ask about decisions that change the outcome. Resolve the pending decision that others depend on first; after each answer, update the tree.
4. Make **one decision per turn** and wait for the response before asking the next. Each question must be concrete, offer real alternatives, and end with a reasoned recommendation explaining the trade-off. The user can accept, choose another option, propose their own, or postpone.
5. The panel can argue and recommend, even disagree with the user with reasons, but **agent consensus doesn't decide for the user**. Keep relevant dissents visible; don't erase them to force unanimity.
6. If a user leaves a decision open, label it as provisional/blocked in the ledger. If an answer requires a prototype, measurement, or external evidence, stop that branch and recommend the experiment; don't keep guessing or expand low-fidelity questions.
7. With `--no-grill`, skip only this question phase and keep open decisions and assumptions in the synthesis. The option doesn't turn recommendations into confirmed decisions.
8. When closing the alignment, present a compact ledger: decision and response, rationale, status (confirmed/provisional), facts with source, assumptions, non-goals, and pending dissents. Before starting a downstream action (e.g., creating or modifying a proposal), wait for explicit user confirmation of that understanding.
9. If the topic has no consequential open decisions, say so ("no important pending decisions") and don't force questions.
10. `--yes` can skip operational confirmations like validating the roster or output destination, but **never** can answer human decisions or skip the understanding confirmation. Runtime permissions/tools still apply.

When Party Mode runs from `create-proposal --party`, it returns the confirmed decisions in a reusable ledger. Create Proposal should incorporate it and not ask again, unless new contradictory evidence arises.

---

## Step 3 — Synthesis and Conclusions

After the rounds:

1. **Distill key themes:**
   - Consensus points (everyone agreed)
   - Dissent points (where there was productive friction)
   - Actionable recommendations (what to do concretely)
   - Relevant facts with their sources
   - Confirmed user decisions, separated from recommendations/assumptions
   - Assumptions, non-goals, and still-open decisions

2. **Output format:**

```markdown
# Party Mode: {{TOPIC}}

**Date:** {{DATE}}
**Agents:** {{LIST}}
**Mode:** {{VOICED | SPAWNED}}
**Rounds:** {{N}}

---

## Discussion Summary

### Consensus Points
- ...
### Dissent Points
- ...
### Actionable Recommendations
- [ ] ...
- [ ] ...

### Decision Ledger
| Decision | Response | Rationale | Status |
|---|---|---|---|
| ... | ... | ... | Confirmed / Provisional |

### Facts and Assumptions
- **Fact (source):** ...
- **Assumption/non-goal:** ...

---

## Transcript

{{FULL_TRANSCRIPT}}
```

3. If `--output`, save to the specified path.
4. If not, display in console and ask whether to save.

---

## Step 4 — Integration with QuinotoSpec

After the round table, offer actions:

```
What would you like to do with these conclusions?

1. Create proposal (@quinotospec.create-proposal)
2. Add to existing proposal
3. Create RFC (@quinotospec.create-rfc)
4. Save and continue later
5. Nothing, it was just exploratory
```

Before executing an option that creates or modifies artifacts, show the final ledger and wait for explicit confirmation. If the chosen option is Create Proposal, transfer the ledger and relevant dissents as context; don't turn recommendations into approval or re-ask already confirmed decisions.

---

## Step 5 — Changelog (MANDATORY)

Run the `quinotospec-update-changelog` skill:
- **Action Title**: Party Mode: {{TOPIC_TRUNCATED}}
- **Summary**: Round table with {{N}} agents ({{LIST}}) on "{{TOPIC}}". Mode: {{MODE}}. {{M}} actionable recommendations generated.

---

## Flags

| Flag | Description |
|------|-------------|
| `--agents <list>` | Specific comma-separated agents |
| `--rounds <N>` | Number of rounds (default: 3) |
| `--subagents` | Use independent subagents |
| `--focus <aspect>` | Focus on a specific aspect |
| `--output <path>` | Save transcript to file |
| `--no-grill` | Skip the adaptive question phase; record open decisions/assumptions in the synthesis |
| `--yes` | Skip operational confirmations; never human decisions or understanding confirmation |

---

## Examples

```
# Open discussion on a topic
@quinotospec.party-mode "Monolith or microservices for the new payments module?"

# With specific agents
@quinotospec.party-mode "How to improve API security?" --agents security-auditor,architect,devops-engineer

# Deep analysis with independent subagents
@quinotospec.party-mode "Is migrating to Rust viable?" --subagents --rounds 4

# Focused on an aspect
@quinotospec.party-mode "Review current architecture" --focus "scalability and failure points"

# Save result
@quinotospec.party-mode "Testing strategy" --output .quinoto-spec/party-mode/testing-strategy.md
```
