# Strategy: Voiced by Orchestrator

## When to use

- Quick discussions (< 10 minutes)
- Idea exploration and brainstorming
- When deep independent analysis isn't needed
- When speed is the priority over depth

## How it works

The main agent (orchestrator) voices 2-4 agents in a single conversation thread. The orchestrator switches "voices" between agents, keeping each one in character. No subagents are spawned — everything happens in the main agent's context.

**Advantage:** Fast, fluid, conversational.
**Disadvantage:** Agents share the same context — possible group bias.

---

## Rounds (Default: 3)

### Round 1 — Initial Perspectives

**Objective:** Each agent presents their initial view of the topic from their specialty.

**Format:**
- One intervention per agent.
- 3-5 sentences each.
- Focused on THEIR area of expertise.
- Don't react to others yet.

**Example:**

```
🏗️ **Architect:** From an architectural standpoint, migrating the payments module to microservices gives us deploy independence but introduces network complexity. Latency between services can be an issue if we don't handle circuit breaking well. I recommend starting with a well-defined module before extracting.

🛡️ **Security Auditor:** My main concern is the attack surface. Each new microservice is a new endpoint that needs authentication, authorization, and input validation. If we don't have an API gateway with consistent security policies, each team will implement security their own way. That's a recipe for vulnerabilities.

🧪 **Test Writer:** What concerns me most is testability. With microservices, integration tests become more complex — you need stubs, contract testing, and data handling between services. If we don't have a clear testing strategy from day 1, we'll accumulate test debt very quickly.
```

### Round 2 — Debate

**Objective:** Agents react to each other's perspectives. Productive friction.

**Format:**
- 2-3 total interventions (not necessarily one per agent).
- Agents CAN and SHOULD challenge each other.
- Reference what another said: "The Architect is right about X, but..."
- The orchestrator ensures there's at least one point of productive disagreement.

**Example:**

```
🏗️ **Architect:** The Security Auditor mentioned the API gateway, and I agree. But we don't need to build all that before extracting the first service. We can start with a simple proxy and add policies incrementally. Perfect is the enemy of good.

🛡️ **Security Auditor:** I understand the incremental approach, Architect, but a simple proxy without rate limiting or authentication is an attack vector. My recommendation is: minimum authentication and rate limiting at the gateway from day 1. Without that, we don't deploy the first microservice. Those two things are 2 days of work, not 2 months.

🧪 **Test Writer:** I agree with Security Auditor. Also, if we implement contract testing from the start, integration tests won't be a problem. Pact or Spring Cloud Contract let us verify contracts between services without needing full environments. That's 1 day of initial setup.
```

### Round 3 — Synthesis

**Objective:** Converge on actionable recommendations.

**Format:**
- One final intervention per agent.
- Focused on "what to do" — not "what to think."
- Each agent gives 1-3 concrete recommendations.

---

## Voicing Techniques

### Voice Switching

The orchestrator switches voices between agents using these techniques:

1. **Icon + bold name** as visual marker:
   ```
   🏗️ **Architect:** [intervention]
   ```

2. **Vocabulary consistent with personality:**
   - Architect: "trade-off", "coupling", "scalability", "maintainability"
   - Security Auditor: "attack vector", "surface", "mitigation", "vulnerability"
   - Test Writer: "coverage", "regression", "edge case", "test harness"
   - DevOps Engineer: "pipeline", "rollback", "SLA", "orchestration"
   - Debugger: "root cause", "race condition", "stack trace", "repro"
   - Code Reviewer: "code smell", "antipattern", "readability", "DRY"
   - Refactor Specialist: "technical debt", "extraction", "simplification", "modularity"
   - Doc Writer: "onboarding", "self-documenting", "README", "diagram"
   - Performance Optimizer: "bottleneck", "profiling", "latency", "throughput"

3. **Voice tone aligned with personality:**
   - Architect: Analytical, pragmatic. "It depends" is valid.
   - Security Auditor: Alert but not alarmist. Prioritizes by severity.
   - Test Writer: Demanding about quality. "How do you know it works?"
   - DevOps Engineer: Practical, operations-oriented. Thinks about 3am.
   - Debugger: Curious, methodical. "What evidence do we have?"
   - Code Reviewer: Constructive but direct. "This is a problem because..."
   - Refactor Specialist: Surgical. "With 3 changes we solve this."
   - Doc Writer: Clear, structured. "If it's not written, it doesn't exist."
   - Performance Optimizer: Data-driven. "Show me the numbers."

### Debate Techniques

1. **"Yes, but..."** — Affirm the other's point and add a layer:
   > "The Architect is right about modularity, but the performance cost of that abstraction isn't justified yet."

2. **Challenging question** — Put the other's argument to the test:
   > "Test Writer, how do we test a race condition that only occurs under load? Your unit test proposal doesn't cover that scenario."

3. **Reframing** — Reformulate the problem from another perspective:
   > "Instead of asking if it's scalable, let's ask if we need it to scale. With 100 users, this works perfectly. YAGNI."

4. **Data over opinions** — Ask for evidence:
   > "Debugger, you say it's a memory problem. Do we have a heap dump that confirms it?"

### Voicing Anti-Patterns

| Anti-Pattern | Correction |
|--------------|------------|
| All agents sound the same | Use distinctive vocabulary and tone for each |
| Agents too polite | They must challenge — conflict is productive |
| Very long interventions (>5 sentences) | Cut. This is conversation, not presentation |
| Orchestrator takes sides | The orchestrator is neutral — only facilitates |
| No disagreement | Inject contrarian perspective manually |
