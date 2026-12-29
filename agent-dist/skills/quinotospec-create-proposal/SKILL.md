---
name: quinotospec-create-proposal
description: create an independent proposal
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.create-proposal` command delegates here by file.

# Skill: Create Proposal

Thoroughly analyze Discovery information (`.quinoto-spec/discovery/`), paying special attention to `01-stack-profile.md` to adapt architecture and code to the project stack, and to `08-product-and-agreements.md` to align the proposal with product vision and working agreements (DoR/DoD). Also review other existing proposals in `.quinoto-spec/proposals/` to ensure global consistency and **detect possible conflicts or scope overlaps** (same files, domains or affected flows); if any are detected, document them at the beginning of the proposal under `**⚠️ Conflicts Detected:**`.
The goal is to generate a specific Technical Proposal for: "**{{PROPOSAL_DESCRIPTION}}**".

## Extension hooks

Consult the `before_proposal` and `after_proposal` hooks with `extension_manager.py hooks --point <point> --json`. Do not run hooks with write effects during research: after explicit confirmation, only run `auto` hooks with `--run --yes` and report their exit code; run `after_proposal` hooks when closing generation.

**Flags:**
- `--party [agents]`: Run Party Mode with specified agents BEFORE generating the proposal. The multi-agent debate enriches the proposal with cross-perspectives. If no agents are specified, the most relevant ones are auto-selected based on the topic.
- `--party-output <path>`: Destination for the Party Mode transcript (default: `.quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/party-analysis.md`). Content stays in session and is not written until final confirmation.
- `--goldfish`: runs the multi-lens Shootdown with isolated subagents before drafting (optional, disabled by default).

**Interaction `--party` + `--goldfish`:** they are complementary. `--party` shares context and seeks consensus; `--goldfish` isolates context and seeks blind spots. If both are passed, run **`--party` first** (enriches the idea) and **then `--goldfish`** on the resulting brief (audits it without bias). Do not run them in parallel or duplicate the round: it adds cost without value.

PROPOSAL_NAME: derive a name from PROPOSAL_DESCRIPTION. It should be in Title Case, descriptive and concise (e.g. `Rewards Stabilization`, `Payment Timeout Fix`, `Refactor Auth Layer`). Use the language configured in `.quinoto-spec/config.yaml` → `output_language` for all generated content (headings, descriptions, criteria, tables). If the field is missing or the file does not exist, use English.
PROPOSAL_SLUG: derive from PROPOSAL_NAME in lowercase with words separated by hyphens (e.g. `rewards-stabilization`, `payment-timeout-fix`).
DATE_PREFIX: current date in YYYY-MM-DD format.
Your goal is to generate a specific Technical Proposal for this topic, INTEGRATED with the rest of the system.

**Artifact contract — MANDATORY:**
Before generating files, run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict`. The proposal must include `**ID:**`, `**Prefix:**`, `**Creation Date:**`, `**Status:**`, `**Priority:**`, `**Complexity:**` and `**Affected Services:**`. If the validator returns an error, stop the workflow.

**Prior Step — Product Agreements Validation (BLOCKING):**

1. Read `.quinoto-spec/discovery/08-product-and-agreements.md`.
2. If the file does NOT exist, contains only original titles/placeholders, or is empty of substantive content → **STOP EXECUTION IMMEDIATELY**. Do not proceed to the following steps or generate any files.
3. Notify the user exactly:
   > "I cannot create the proposal because Product Agreements (DoR/DoD) have not been defined in `.quinoto-spec/discovery/08-product-and-agreements.md`. Please complete it first (or explicitly tell me you want to continue without them as a documented exception)."
4. Only proceed to Step 0 if the file has Definition of Ready (DoR) and Definition of Done (DoD) defined with real content, or if the user explicitly confirmed an override after the previous warning (in that case, document the exception in `proposal.md` under `**⚠️ DoR/DoD Exception:**` with the reason given by the user).

**Prior Step — Directed Discovery Reading (MANDATORY before drafting):**

Discovery is not limited to stack and agreements: each technical section of the proposal has a source file. Read these files before writing, not just `01` and `08`:

| Section of `proposal.md` | Source in `.quinoto-spec/discovery/` |
|---|---|
| Executive Summary, Benefits | `02-overview.md` (context, commands, quick risks) |
| Architecture and Technical Design (sequence diagram) | `03-architecture.md` |
| Detailed Technical Specification, System Impact (endpoints and contracts) | `04-endpoints-and-openapi.md` |
| System Impact (data models, external integrations) | `05-data-and-services.md` |
| Risks and Mitigations, Verification Plan (CI, secrets, dependencies) | `06-devops-ci-security.md` |
| Risks and Mitigations, Future Roadmap (already known technical debt) | `07-findings-and-recommendations.md` |

Rules:
1. If the file exists, cite its concrete findings (endpoint, table, pipeline) in the corresponding section. Do not paraphrase generalities.
2. If the file does not exist or is empty, declare the assumption in that section; do not invent endpoints, tables, pipelines or integrations that discovery does not document.
3. The lack of `02`–`07` is NOT blocking (only `08` is blocking by product rule): it is recorded as an assumption and the proposal continues.
4. If `.quinoto-spec/specs/{{domain}}/spec.md` exists, read it along with `04` and `05` to enable `MODIFIED`/`REMOVED` in delta-specs (see Additional Step). Review if the proposal alters, removes or renames current requirements; if so, document it explicitly in the corresponding delta-specs.
5. If the proposal contradicts a current spec and does not include the corresponding delta, stop generation and ask the user to decide: adjust the proposal to the current spec or register the change as MODIFIED/REMOVED in the delta-specs.

**Prior Step (optional) — Mimir Gate (avoid duplicating decisions):**

If `.quinoto-spec/mimir/index.json` exists (generated by `quinotospec-mimir`), run:
```bash
python3 agent-dist/skills/quinotospec-mimir/search.py --root . "{{PROPOSAL_DESCRIPTION}}" --cite
```
If the top1 result has `score > 2.5` and cites a previous decision (`proposal.md` or `delta-specs/`) potentially contradictory or redundant with `{{PROPOSAL_DESCRIPTION}}`, warn the user before continuing:
> "⚠️ Similar decision found: {{PREFIX}} — {{textual citation}} ({{file:line}}). Do you want to continue with a new proposal or prefer a MODIFIED on the existing decision?"

Not blocking — if there is no index (`--check` fails or the file does not exist), continue without warning. The user can confirm that the new proposal is intentional and proceed.

**Prior Step (optional, only if `--goldfish`) — Multi-lens Shootdown (Elephant-Goldfish):**

If `--goldfish` was not passed, skip this step. If it was passed, try to **tear down the idea** with fixed lenses (isolated subagents or `@quinotospec.party-mode`):

| Lens | Question |
|------|----------|
| Simplicity / YAGNI | Is there a smaller solution that solves 80%? |
| Reuse | Is there existing infrastructure or skills that cover this? |
| Scalability | What happens with 10× volume or 10× repos? |
| Failures | What is the most likely failure mode and how is it detected? |
| Security | What new surface does it expose? |
| Operational cost | Who maintains it, how much does it cost per execution? |
| Reversibility | Can it be undone without a painful migration? |

Output: a brief in the session with hypotheses and verdict (GO / PIVOT / KILL). Do not write `concepts_brief.md` or other files before final confirmation. If the verdict is KILL, stop generation and present the analysis without creating the proposal. Being optional, it does not affect the flow if `--goldfish` is not passed.

**Step 0 — Party Mode (optional, only if `--party`):**

If the user passed the `--party` flag, run Party Mode BEFORE generating the proposal:

1. **Resolve agents:**
   - If `--party` includes agent list (e.g. `--party architect,security-auditor`), use those.
   - If `--party` was passed without agents, auto-select 2-4 agents based on `PROPOSAL_DESCRIPTION`:
     - Architecture proposals → architect, devops-engineer, performance-optimizer
     - Security proposals → security-auditor, architect, devops-engineer
     - Refactor proposals → refactor-specialist, test-writer, code-reviewer
     - Feature proposals → architect, test-writer, security-auditor
     - Unclassified → architect, security-auditor, test-writer (default)

2. **Run Party Mode:**
   ```
    @quinotospec.party-mode "{{PROPOSAL_DESCRIPTION}}" \
      --agents {{AGENT_LIST}} \
      --rounds 2
   ```
   - Round 1: Each agent analyzes the problem and proposes an approach
   - Round 2: Debate — agents react, challenge and refine
   - In this nested invocation, Party Mode keeps the analysis in session and does not request or write the output file yet. Create Proposal will persist `party-analysis.md` (or `--party-output`) only after final confirmation.

3. **Extract party conclusions:**
   - Consensus points (everyone agreed)
   - Dissensus points (productive friction)
   - Actionable recommendations
   - Risks identified from each specialty
   - A **decision ledger** with facts backed by sources, decisions already confirmed by the user, explicit assumptions and decisions still open
   - Agent consensus is a recommendation, never replaces a user decision

4. **Use in the proposal:**
   - Party conclusions directly feed the proposal sections:
     - `Executive Summary` ← consensus vision
     - `Alternatives Considered` ← approaches debated in the party
     - `Risks and Mitigations` ← risks identified by each agent
     - `Verification Plan` ← success criteria suggested by test-writer and security-auditor
     - Decisions confirmed by the user ← corresponding sections; preserve their reasons and limits
   - Reuse the ledger during Create Proposal alignment. **Do not repeat confirmed decisions** unless new contradictory evidence appears; in that case explain the conflict and ask whether to reopen them.
   - Include `Party Mode Analysis` section in proposal.md with:
     ```markdown
     ## Party Mode Analysis

     > This proposal was debated by a council of specialized agents before being drafted.
     > See full transcript in `party-analysis.md`.

     ### Participating Agents
     {{AGENT_LIST}}

     ### Consensus
     {{CONSENSUS_POINTS}}

     ### Productive Dissensus
      {{DISSENSUS_POINTS}}
      ```

## Decision Alignment (Grill) — MANDATORY before writing

After completing context checks, Mimir, specs, conflicts and any `--party`/`--goldfish` debate, align with the user all important decisions that could still change scope or solution. This phase only changes how requirements are gathered; **it does not replace** contract, DoR/DoD, human approval, specs, prefix, conflict or changelog gates.

### Investigate facts; ask decisions

1. **Consultable facts: are the agent's responsibility.** Search Discovery, current specs, active proposals, code, tests, configuration and accessible documentation. Cite the concrete source when useful. Do not ask the user something you can verify in the repo.
2. **Decisions: are the user's responsibility.** Distinguish product/scope decisions from facts, agent recommendations and assumptions. Do not present an inference as if the user had approved it.
3. Before starting, internally build a decision tree: identify which option defines the direction and which questions depend on it. Do not ask a child decision while its parent requirement is still open.
4. Ask **one decision per turn**. Wait for the answer, update the tree with what was learned and only then ask the next question. Do not send a list/questionnaire of dependent decisions.
5. Only ask when possible answers could change the proposal, its acceptance criteria or the implementation plan. If all answers lead to the same solution, declare the assumption in the ledger instead of asking for a ceremonial answer.

### Format of each decision

```text
❓ **Decision — {{TITLE}}:** {{concrete question and why it changes the proposal}}

Options: {{2–4 real alternatives, including a free-form answer or "I don't know"}}
➡️ **Recommendation:** {{recommended option}} — {{reason and main trade-off}}.
```

- Formulate the question so that "yes" accepts the recommendation, but allow the user to choose another option, give their own answer or postpone it.
- Each question carries a **reasoned recommendation** with its reason and trade-off; it must be supported by evidence/product and not chosen just because it matches a previous user suggestion.
- If the user postpones or doesn't know, mark the decision as **open** or the assumption as **provisional**; never silently close it.

### Limit and closure

- If a question needs additional inspection of the repo, documentation or an available tool, do that investigation before asking.
- If the answer depends on a visual experience, prototype, benchmark or evidence that does not exist, stop that branch: record what is missing and recommend a spike/experiment. Do not prolong the conversation by guessing.
- If the scope opens several initiatives that do not fit in a coherent proposal, recommend splitting and ask which to address first.
- If `--party` already obtained a confirmed decision, reuse it; do not ask again. If Party Mode ran with `--no-grill`, the alignment in this skill remains in effect for decisions needed for a proposal.
- `--yes` and agent selection do not authorize product decisions or replace final confirmation.
- Before creating the directory, reserving/writing the prefix, running hooks with write effects or generating any artifact (including `party-analysis.md` and `concepts_brief.md`), show a brief summary with:
   - decisions made and their reason;
   - recommendations accepted or rejected;
   - provisional assumptions;
   - non-goals;
   - pending facts or required experiments;
   - impact on scope and acceptance criteria.
- Ask: **"Do you confirm this understanding so I can write the proposal and its delta-specs?"**. Wait for explicit confirmation. If there are corrections, update the summary and ask for confirmation again.
- Without explicit confirmation, do not write proposal, delta-specs, prefix registry or changelog. `before_proposal` hooks can be consulted during research, but `auto` hooks with `--run --yes` are executed after confirmation and their effects/paths are reported.
- Only after confirmation run authorized `auto` hooks, write the prefix and artifacts, and persist the `--party`/`--goldfish` analysis to their destinations.
- If no important decisions remain open, inform that the interview was omitted as unnecessary and still present the summary for confirmation before writing.

You must create a folder `.quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/` and generate inside it the `proposal.md` file with the following expected format:

1. **proposal.md**:
    - **Title**: `# Technical Proposal: {{PROPOSAL_NAME}}`
     - **Initial metadata (in this order)**:
          - `**ID:** {{DATE_PREFIX}}-{{PROPOSAL_SLUG}}`
          - `**Prefix:** {{PREFIX}}`
          - `**Creation Date:** YYYY-MM-DD`
          - `**Status:** 🟡 Proposal`
          - `**Priority:** P1 | P2 | P3`
          - `**Complexity:** Low | Medium | High`
          - `**Affected Services:** [list of impacted services/sub-projects, separated by commas. E.g: auth-service, user-service, gateway]`
          - `**Party Mode:** — Not executed`
    - **Separator**: `---`
    - **Party Mode Analysis** (ONLY if `--party`): Summarized transcript of the agent council — consensus, dissensus, recommendations. See `Party Mode Analysis` section above for format.
    - **Executive Summary**: Context, objective and value. If Party Mode was held, incorporate the council's consensus vision.
    - **Current Problem**: Concrete list of current frictions.
    - **Alternatives Considered**: Table with at least 2 evaluated alternatives, their pros/cons and the reason they were discarded.
    - **Proposed Solution**: Clear description of the initiative and why it is the chosen option.
    - **Benefits**: Impact on time, quality, UX/DX or business.
    - **Product and Agreements Alignment**:
        - Product Vision.
        - Impacted KPIs.
        - DoR compliance with checklist.
    - **Architecture and Technical Design**:
        - **Mandatory Mermaid sequence diagram** (`sequenceDiagram`) showing the main flow of the proposed functionality (actors, services, databases and external integrations involved).
        - Main structure/variables.
        - Step-by-step execution flow.
    - **Detailed Technical Specification**:
        - Executive summary of changes per domain (see below). Does NOT include complete specifications — details live in `delta-specs/`.
        - For each affected domain, include a block:
          ```
          ### {{domain}}
          - **ADDS**: {{summary of new requirements}} → see `delta-specs/{{domain}}/spec.md#added-requirements`
          - **MODIFIES**: {{summary of changes}} → see `delta-specs/{{domain}}/spec.md#modified-requirements`
          - **REMOVES**: {{summary of removals}} → see `delta-specs/{{domain}}/spec.md#removed-requirements`
          ```
    - **Risks and Mitigations**:
        - Table of risks + mitigation strategies.
    - **Implementation Plan**:
        - Phases with estimated times.
    - **Acceptance Criteria (DoD)**:
        - Checklist for implementation, testing and documentation.
    - **Verification Plan**:
        - Manual tests: detailed steps and expected results.
        - Suggested automated tests: type (unit/integration/e2e), what to cover and execution command.
        - Measurable success criterion linked to the impacted KPI (e.g. "Response time reduction from X to Y ms").
    - **System Impact**:
        - New/modified files.
        - Required dependencies and tooling.
    - **Future Roadmap (Optional)**:
        - Potential improvements.
    - **Conclusion**:
        - Synthesis and next steps.
        - `**Approval Required**`, `**Total Estimation**`, `**Priority**`, `**Suggested Deadline**`.

**Execution Instructions:**
- Create the necessary directories.
- Write in the language configured in `output_language` (default: English), in a technical register.
- Generate the `proposal.md` file and the corresponding `delta-specs/` files. Do not generate stories or tasks.
- **Note:** The `design.md` artifact is optional. If the proposal requires complex architectural decisions, also generate `design.md` in the proposal folder.

**Additional Step — Generate Delta Specs:**

After generating `proposal.md`, create the delta specification files in ADDED/MODIFIED/REMOVED/RENAMED format:

1. **Identify affected domains/services** from `**Affected Services:**` in proposal.md.
2. **For each affected domain:**
   - Create the directory `.quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/delta-specs/{{domain}}/`
   - Create the `spec.md` file using the `delta-spec-template.md` template.
   - Read `.quinoto-spec/specs/{{domain}}/spec.md` if it exists (for current requirements context).
3. **Fill the delta spec:**
   - **ADDED Requirements**: New capabilities this proposal introduces. One for each new functionality identified in the proposal.
   - **MODIFIED Requirements**: Only if `specs/{{domain}}/spec.md` exists, identify existing requirements that change. Include `Was:` (previous text) and `Reason:` (reason).
   - **REMOVED Requirements**: Only if `specs/{{domain}}/spec.md` exists, identify requirements to remove. Include `Reason:` and `Migration:` (how to handle removal).
   - **RENAMED Requirements**: Only if `specs/{{domain}}/spec.md` exists and you identify necessary renames.
4. If `.quinoto-spec/specs/` does not exist or is empty, only use ADDED — there is no base for MODIFIED/REMOVED/RENAMED.
5. If a domain has no changes, do not create a spec file for that domain.
6. **Summary in proposal.md**: The `Detailed Technical Specification` section of proposal.md should contain an executive summary with references to the delta-specs, NOT the complete specification.

**Prefix Management (CRITICAL):**
1. Read the file `.quinoto-spec/prefix-registry.md` if it exists.
2. Determine a prefix combining a 4-letter mnemonic + a unique 4-character alphanumeric suffix (e.g. `AUTH-a1b2`, `REWA-c3d4`, `PAYF-x9y0`).
   - The mnemonic should represent the proposal (e.g. `REWA` for Rewards).
   - The suffix guarantees idempotency and avoids collisions in multi-user environments.
3. **Real-time Validation**: Before registering the prefix:
   - Verify it does not already exist in `prefix-registry.md` (neither the full mnemonic nor the full prefix)
   - If the mnemonic exists with a different suffix, suggest reusing it: "The AUTH mnemonic already exists as AUTH-a1b2. Reuse AUTH-{new}?"
   - If the full prefix exists, automatically generate a new suffix
4. Add a new row to the table in `.quinoto-spec/prefix-registry.md`: `| {{PREFIX}} | {{PROPOSAL_NAME}} | {{DATE}} |`.
5. In the generated `proposal.md`, include a line at the beginning (after the title) that says: `**Prefix:** {{PREFIX}}`.

**Conflict Detection with Existing Proposals:**
Before finalizing the proposal, run a conflict check:
1. Read all active proposals in `.quinoto-spec/proposals/*/proposal.md`
2. Compare "Affected Services" with those of active proposals
3. Compare files mentioned in "Affected Files"
4. If overlap is detected:
   - Document it under `**Conflicts Detected:**` at the beginning of the proposal
   - Suggest to the user: "This proposal overlaps with {existing_proposal} in {area}. Continue or adjust scope?"
5. If there are no conflicts, indicate: `**Conflicts Detected:** None`

**MANDATORY Final Instruction (Changelog):**
Once completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Proposal Generated: {{PROPOSAL_NAME}}{{#if PARTY}} (Party Mode: {{AGENT_COUNT}} agents){{/if}}
- **Summary**: Generated the base proposal '{{PROPOSAL_NAME}}' in .quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/. {{#if PARTY}}Preceded by Party Mode with {{AGENT_COUNT}} agents — see party-analysis.md.{{/if}}`
