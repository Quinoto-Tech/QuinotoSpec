---
name: quinotospec-agent-train
description: Help the developer create specialized abstract agents based on discovery and project structure
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.agent-train` command delegates here by file.

[MASTER INSTRUCTION]

# Workflow: Agent Train

This workflow helps the developer create specialized abstract agents, making suggestions based on discovery and project structure. It does not generate profiles automatically, but guides and suggests based on code analysis.

---

## Parameters

| Parameter | Description | Values |
|-----------|-------------|--------|
| `AGENT_NAME` | Name of the agent to create (optional) | Name specified by the user |
| `--suggest` | Suggestion mode | Generates suggestions based on analysis |
| `--edit` | Edit mode | Edit an existing agent |
| `--model` | Force specific model (optional) | `opencode/big-pickle`, `opencode-go/mimo-v2.6-flash`, `opencode-go/mimo-v2.6-pro`, `opencode-go/glm-5.4`, `opencode-go/kimi-k3.1-pro` (verify with `opencode models`) |
| `--type` | Force agent type (optional) | `primary`, `subagent` |

---

## Main Flow

### Step 0 — Refresh Discovery

**MANDATORY**: Run `quinotospec.refresh-discovery.md` to ensure up-to-date data.

1. Run the `quinotospec.refresh-discovery.md` workflow
2. If no discovery exists, inform the user and offer to create one first.

---

### Step 1 — Analyze Project Structure

Scan the project structure to detect potential areas:

1. **Detect directory structure**:
   - Search at root and level 1-2
   - Identify: `src/`, `app/`, `modules/`, `packages/`, `services/`, `apps/`, `lib/`

2. **Detect sub-modules**:
   - List directories with source code
   - Identify patterns: `auth/`, `users/`, `payments/`, `products/`, etc.

3. **Detect technology stack**:
   - Search for: `package.json`, `go.mod`, `requirements.txt`, `pyproject.toml`, `Cargo.toml`, `pom.xml`

4. **Analyze complexity**:
   - Number of files and lines of code
   - Number of external integrations
   - Business logic complexity

5. **Present analysis to user**:
   ```
   Project Analysis:

   [Detected Stack]
   - Language: {detected}
   - Framework: {detected}
   - Build tool: {detected}

   [Structure]
   - Main directories: {list}
   - Sub-modules: {list}
   - Complexity: {low/medium/high}

   [Agent suggestions]
   1. {suggestion 1}
   2. {suggestion 2}
   3. {suggestion 3}
   ```

---

### Step 2 — Suggest Agent Model and Type

**MANDATORY**: Based on the analysis, provide concrete recommendations:

#### 2.1 Model Selection Criteria

| Complexity / Need | Suggested Model (OpenCode Go) | Zero-cost Alternative (`opencode`) | Rationale |
|-------------------|-------------------------------|-----------------------------------|-----------|
| Low (simple project, < 20 files) | `opencode-go/mimo-v2.6-flash` | `opencode/big-pickle` | Fast, low-cost iterations (or `$0` text model) |
| Medium (medium project, 20-100 files) | `opencode-go/mimo-v2.6-pro` | `opencode/deepseek-v4.1-flash-free` | Balanced reasoning, multimodal, 1M context on Go |
| High (complex project, > 100 files) | `opencode-go/glm-5.4` | `opencode/hy4-flash-free` | Flagship reasoning / long-context free alternative |
| Requires multimodal vision/audio/video | `opencode-go/mimo-v2.6-pro` | `opencode/mimo-v2.6-flash-free` | Native text + image + audio + video input |

> **Note:** Run `opencode models` to list the model IDs actually enabled in the user's environment before recommending or forcing `--model`. OpenCode renames and retires catalog IDs over time (for example the `mimo-v2.6-*` and `glm-5.4` families replaced older MiMo v2 / GLM 5 IDs). Free `opencode/*-free` and `opencode/big-pickle` models are `$0` but subject to free-tier rate limits and availability. Never force an `opencode-go/*` model on users who do not have OpenCode Go connected.

#### 2.2 Type Selection Criteria

| Usage | Suggested Type |
|-------|---------------|
| Specific tasks within workflows | subagent |
| Orchestrator of multiple workflows | primary |
| General project tasks | subagent |
| Deep analysis and planning | subagent |

#### 2.3 Present Suggestions to User

```
### Configuration Suggestion

**Recommended model**: [model based on complexity]
- Justification: {reason based on project complexity}

**Recommended type**: subagent
- Justification: {reason based on intended use}

**Alternatives**:
- Adjust model according to specific needs (multimodal, higher capacity, etc.)
```

---

### Step 3 — Define Abstract Agent

Help the user define the agent by asking:

1. **Agent purpose**:
   - Which area of the project will it cover?
   - What type of tasks will it perform?

2. **Suggestions based on analysis**:
   - Propose agents based on detected sub-modules
   - Propose agents based on layers (backend, frontend, api, etc.)

3. **Suggestion loop**:
   - Show suggestion to user
   - Wait for confirmation or modification
   - **ONLY STOP** when the user explicitly says they don't want to keep editing, for example:
     - "it's good enough", "that's fine", "done", "I don't want more", "finished", "no more"
   - If the user doesn't respond or gives an open answer, continue offering suggestions

4. **Definition template**:
   ```
   # Agent: {NAME}

   ## Purpose
   {purpose description}

   ## Knowledge areas
   - {area 1}
   - {area 2}

   ## Suggested conventions (based on analysis)
   - Naming: {detected pattern}
   - Structure: {detected pattern}

   ## Suggested commands
   - {command 1}: {description}
   - {command 2}: {description}
   ```

---

### Step 4 — Generate Suggestions

Based on the analysis, offer concrete suggestions:

#### 4.1 Suggestions by Detected Area

For each detected sub-module or layer:
- **Suggested name**: `{area name}`
- **Responsibilities**: Based on file structure
- **Conventions**: Extract naming patterns from existing files

#### 4.2 Suggestions by Stack

- **Frontend**: Components, hooks, styles
- **Backend**: Controllers, services, models
- **API**: Endpoints, schemas, validators
- **Database**: Models, migrations, queries

#### 4.3 Suggestions by Integrations

- External APIs detected
- Databases used
- Internal services

### Step 5 — Create Profile (Optional)

If the user wants to save the agent:

1. **Create folder**: `.quinoto-spec/agents/`
2. **Generate file**: `.quinoto-spec/agents/{AGENT_NAME}.md`
3. **Include**:
   - Purpose defined by the user
   - Assigned areas
   - Detected conventions
   - **Suggested model**: `{recommended model}`
   - **Suggested type**: `primary` or `subagent`
   - Useful commands
   - Code examples
4. **MANDATORY Final Instruction (Changelog)**: If the profile was saved, you MUST run the `quinotospec-update-changelog` skill.
   - **Action Title**: Agent Created: {{AGENT_NAME}}
   - **Summary**: Agent profile generated at `.quinoto-spec/agents/{{AGENT_NAME}}.md`. Model: {{suggested model}}. Type: {{primary|subagent}}.

#### File Template

```yaml
---
name: {AGENT_NAME}
description: {purpose description}
model: {suggested model}
mode: {primary | subagent}
tools:
  read: true
  edit: true
  bash: false
---

# Agent: {AGENT_NAME}

## Purpose
{description}

## Recommended Model
- **Model**: `{model}`
- **Justification**: {reason based on analysis}

## Type
- **Mode**: `{primary | subagent}`
- **Justification**: {reason based on intended use}

## Knowledge areas
- {area 1}
- {area 2}

## Conventions (based on analysis)
- Naming: {detected pattern}
- Structure: {detected pattern}

## Suggested commands
- {command 1}: {description}
- {command 2}: {description}
```

---

## Edit Mode (--edit)

If invoked with `--edit AGENT_NAME`, the workflow will allow editing an existing agent.

### Step 1 — Load Existing Agent

1. Search for file: `.quinoto-spec/agents/{AGENT_NAME}.md`
2. If it doesn't exist, inform the user and offer to create a new one
3. If it exists, show the current content to the user (including current model and type)

### Step 2 — Edit Loop

1. **Ask what to modify**:
   - Agent purpose
   - Model (suggest change if needed)
   - Type (primary/subagent)
   - Knowledge areas
   - Conventions
   - Commands
   - Add new element
   - Remove element
   - Other

2. **Process each change**:
   - Apply requested modifications
   - Show updated result

3. **Continue until user expresses they want no more**: "it's good enough", "that's fine", "done", "I don't want more", "finished", "no more"

### Step 3 — Save Changes

1. Overwrite file `.quinoto-spec/agents/{AGENT_NAME}.md`
2. Confirm to user that changes were saved
3. **MANDATORY Final Instruction (Changelog)**: You MUST run the `quinotospec-update-changelog` skill.
   - **Action Title**: Agent Edited: {{AGENT_NAME}}
   - **Summary**: Agent profile updated at `.quinoto-spec/agents/{{AGENT_NAME}}.md`.

---

## Usage Examples

```bash
# Get agent suggestions for the project
@quinotospec.agent-train --suggest

# Create a specific agent with assistance
@quinotospec.agent-train --agent auth-expert

# Full analysis and suggestions
@quinotospec.agent-train

# Edit an existing agent
@quinotospec.agent-train --edit auth-expert

# Force specific model
@quinotospec.agent-train --agent payment-expert --model opencode-go/mimo-v2.6-pro

# Force agent type
@quinotospec.agent-train --agent orchestrator --type primary

# Force model and type
@quinotospec.agent-train --agent vision-analyzer --model opencode-go/mimo-v2.6-flash --type subagent
```

---

## Notes

1. The workflow **does not generate profiles automatically**, it helps the user create them.

2. Suggestions are based on:
   - Directory structure
   - Detected configuration files
   - Observed naming conventions

3. The suggestion loop continues until the user explicitly says they want no more, using phrases like: "it's good enough", "that's fine", "done", "I don't want more", "finished", "no more".

4. The user has total control over the agent definition.

5. This workflow complements:
   - `quinotospec.discovery`: Knowledge base
   - `quinotospec.refresh-discovery`: Up-to-date data
