---
name: quinotospec-swarm-task-splitter
description: Splits massive tasks into parallelizable chunks for parallel execution
---

# Skill: Quinotospec Swarm Task Splitter

Splits a massive task into independent units that can be executed in parallel.

## Input

Receives:
- Description of the massive task
- Optional chunk limit (`--limit`, default: 5)
- flags: `--dry-run` to only show the split without executing

## Splitting Algorithm

### Step 1 — Task Analysis

1. Read project context (discovery, existing tasks)
2. Analyze the task description
3. Determine if it is parallelizable or sequential

### Step 2 — Parallelization Criteria

A task IS parallelizable if:
- Chunks are independent of each other
- There are no shared state dependencies
- Each chunk can run without waiting for another's result

A task is SEQUENTIAL if:
- There are dependencies between chunks
- It requires accumulated state
- Order affects the result

### Step 3 — Chunk Generation

1. Identify independent subtasks
2. Assign a unique ID to each chunk: `SWARM-001`, `SWARM-002`, etc.
3. Define the task type for each chunk:
   - Code → implementation
   - Review → review
   - Analysis → analysis
   - General → simple task

### Step 4 — Independence Validation

For each chunk, verify:
- ✅ Does not depend on another chunk's output
- ✅ Does not modify shared state without coordination
- ✅ Can be executed in any order

## Output

Generates `.quinoto-spec/swarm/chunks.json`:

```json
{
  "task_id": "battle-frenzy-001",
  "total_chunks": 5,
  "max_parallel": 5,
  "strategy": "parallel",
  "chunks": [
    {
      "id": "SWARM-001",
      "description": "Implement email validation function",
      "type": "implementation",
      "dependencies": [],
      "estimated_time": "10min"
    },
    {
      "id": "SWARM-002", 
      "description": "Create unit tests for validation",
      "type": "implementation",
      "dependencies": ["SWARM-001"],
      "estimated_time": "5min"
    },
    ...
  ]
}
```

## Flags

| Flag | Description |
|------|-------------|
| `--limit N` | Maximum chunk limit (default: 5) |
| `--dry-run` | Only show split, do not execute |
| `--force` | Force parallelization even if not optimal |

## Error Handling

- If task is not parallelizable → return with `strategy: "sequential"` and recommend `@quinotospec.apply`
- If more than 10 chunks → ask user if they want to continue
- If there are dependencies between chunks → mark with `dependencies: ["CHUNK_ID"]` for sequential execution

## Example

Input: "Migrate 10 endpoints from v1 to v2"

Output:
```json
{
  "task_id": "battle-frenzy-002", 
  "total_chunks": 10,
  "max_parallel": 5,
  "strategy": "parallel",
  "chunks": [
    {"id": "SWARM-001", "endpoint": "/users", "type": "implementation"},
    {"id": "SWARM-002", "endpoint": "/products", "type": "implementation"},
    {"id": "SWARM-003", "endpoint": "/orders", "type": "implementation"},
    ...
  ]
}
```
