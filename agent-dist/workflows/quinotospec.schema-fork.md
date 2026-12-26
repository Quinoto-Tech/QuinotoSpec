---
description: Creates a custom copy of the artifacts schema to adapt it to the project workflow
---

# Command: schema-fork

Lee la skill `quinotospec-schema-fork` (archivo `SKILL.md`) y ejecuta su contenido como instrucciones, pasando `$ARGUMENTS` como contexto.

Resuelve la ruta en este orden: `agent-dist/skills/quinotospec-schema-fork/SKILL.md` (repo fuente), `.opencode/skills/quinotospec-schema-fork/SKILL.md`, `.cursor/skills/quinotospec-schema-fork/SKILL.md`, `.claude/skills/quinotospec-schema-fork/SKILL.md`, `.agent/skills/quinotospec-schema-fork/SKILL.md` (instalación local), `~/.config/opencode/skills/quinotospec-schema-fork/SKILL.md`, `~/.cursor/skills/quinotospec-schema-fork/SKILL.md`, `~/.claude/skills/quinotospec-schema-fork/SKILL.md` (global).
Si no existe, detén y reporta las rutas intentadas. No resumas ni reescribas la skill: aplícala textualmente.
