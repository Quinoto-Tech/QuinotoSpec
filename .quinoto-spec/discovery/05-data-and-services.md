# Datos y Servicios: QuinotoSpec

Modelo de datos persistido en `.quinoto-spec/`, contratos de artefactos, backups y servicios externos.

Guardar en: `.quinoto-spec/discovery/05-data-and-services.md`

**Discovery Date:** 2026-12-05
**Versión:** 3.4.0

## Resumen

QuinotoSpec **no tiene base de datos**. Su estado vive en archivos de texto versionables dentro de `.quinoto-spec/`, más dos manifiestos JSON generados por el instalador y el motor de backups. La fuente de verdad de IDs y estados es `agent-dist/skills/quinotospec-contract/contract.py`.

```text
.quinoto-spec/
├── config.yaml                  # Configuración del proyecto (stack, workflows, reglas)
├── constitution.md              # Principios y gates del proyecto
├── prefix-registry.md           # Prefijos únicos por propuesta
├── discovery/                   # 8 archivos de contexto
├── proposals/{DATE}-{slug}/     # proposal.md, user-stories.md, tasks, delta-specs, _archived/
├── specs/{dominio}/spec.md      # Specs vigentes por dominio
├── evidence/{TASK_ID}/          # tdd.json, debug.json, verify-before-done.json, goldfish.json
├── approvals/{APPROVAL_ID}.json # Decisiones humanas estructuradas
├── changelog/                   # Entradas v2 append-only + INDEX.md (gitignored)
├── backups/                     # Backups verificables (gitignored)
├── mimir/                       # Índice BM25 regenerable (gitignored)
├── reviews/                     # Artefactos de review (gitignored)
├── metrics/                     # Métricas de proyecto
├── scripts/                     # temp_*.py/sh/js
└── ownership.json               # Manifest de archivos instalados (en el IDE)
```

## Estructura de datos

| Ruta | Formato | Escritor | Versionado en git |
|---|---|---|---|
| `config.yaml` | YAML | `install.sh` / `update-agents` | Sí |
| `constitution.md` | Markdown con frontmatter | `quinotospec-constitution` | Sí |
| `prefix-registry.md` | Markdown tabla | `create-proposal` | Sí |
| `discovery/*.md` | Markdown | `discovery` / humanos | Sí |
| `proposals/**/proposal.md` | Markdown con metadatos | `create-proposal` | Sí |
| `proposals/**/user-stories.md` | Markdown | `create-user-stories` | Sí |
| `proposals/**/*_tasks.md` | Markdown | `create-tasks` | Sí |
| `proposals/**/delta-specs/**/spec.md` | Markdown | `create-proposal` | Sí |
| `specs/**/spec.md` | Markdown | `apply` / `archive` | Sí |
| `evidence/**/*.json` | JSON schema v1 | Agente + validador | Sí |
| `approvals/*.json` | JSON schema v1 | Humano + validador | Sí |
| `changelog/*.md` | Markdown append-only | `update-changelog` | Sí |
| `changelog/INDEX.md` | Markdown | `update-changelog` | **No** (gitignored) |
| `backups/**` | JSON + copias | `backup.py` | **No** |
| `mimir/index.json` | JSON | `mimir/index.py` | **No** |
| `reviews/.artifacts/` | JSON/PNG | Playwright Review | **No** |
| `ownership.json` | JSON | `install.sh` | Vive en el IDE, no en el repo |

## Modelo de entidades

```mermaid
erDiagram
    PROPOSAL ||--o{ USER_STORY : contiene
    PROPOSAL ||--o{ TASK : contiene
    PROPOSAL ||--o{ DELTA_SPEC : propone
    USER_STORY ||--o{ TASK : desglosa
    TASK ||--o{ EVIDENCE : requiere
    TASK ||--o{ APPROVAL : puede_requerir
    PROPOSAL ||--o{ CHANGELOG_ENTRY : registra
    SPEC ||--o{ DELTA_SPEC : modifica
    PROPOSAL {
        string id
        string prefix
        string status
        string priority
        string complexity
    }
    USER_STORY {
        string id
        string status
        string acceptance_criteria
    }
    TASK {
        string id
        string status
        string depends_on
    }
    EVIDENCE {
        string kind
        string task_id
        datetime recorded_at
        bool valid
    }
    APPROVAL {
        string approval_id
        string subject
        string action
        string decision
    }
    DELTA_SPEC {
        string domain
        string change_type
    }
    CHANGELOG_ENTRY {
        date date
        string prefix
        string type
    }
    SPEC {
        string domain
        string requirements
    }
```

> El diagrama ER es conceptual: no hay tablas ni foreign keys. Las relaciones se expresan por IDs y convenciones de carpeta.

## Entidades y campos

### Proposal

`proposals/{YYYY-MM-DD}-{slug}/proposal.md`:

| Campo | Formato | Obligatorio |
|---|---|---|
| Título | `# Propuesta Técnica: <nombre>` | Sí |
| `**ID:**` | `{fecha}-{slug}` | Sí |
| `**Prefijo:**` | `MNEM-xxxx` | Sí |
| `**Fecha de Creación:**` | `YYYY-MM-DD` | Sí |
| `**Estado:**` | `🟡 Propuesta`, `🟢 En Curso`, `✅ Completada`, etc. | Sí |
| `**Prioridad:**` | `P1\|P2\|P3` | Sí |
| `**Complejidad:**` | `Baja\|Media\|Alta` | Sí |
| `**Servicios Afectados:**` | CSV | Sí |
| `**Party Mode:**` | Texto | Sí |

### User Story

Archivo `user-stories.md`:

| Campo | Formato |
|---|---|
| ID | `US-<MNEM>-<sufijo>-<NNN>` |
| Título | `## US-... — <título>` |
| Estado | `**Estado:** proposed\|in_progress\|completed\|...` |
| Criterios de aceptación | Lista de escenarios verificables |
| Tareas relacionadas | IDs `TSK-...` |

### Task

Archivo `<US_ID>_tasks.md` o `all_tasks.md`:

| Campo | Formato |
|---|---|
| ID | `TSK-<MNEM>-<sufijo>-<NNN>` |
| Título | `## TSK-... — <título>` |
| Estado | `**Estado:** ...` |
| Dependencias | IDs de otras tareas |
| Criterio de done | Verificable |
| Evidencia requerida | `tdd`, `debug`, `verify-before-done`, `goldfish` |

### Evidence

Un archivo por kind en `.quinoto-spec/evidence/{TASK_ID}/{kind}.json`:

| Kind | Qué demuestra | Campos clave |
|---|---|---|
| `tdd` | RED observado antes de producción y GREEN posterior | `expected_failure`, `observed_failure`, `red`, `green`, `suite` |
| `debug` | Causa raíz antes del fix | `symptom`, `hypothesis`, `root_cause`, `fix`, `verification` |
| `verify-before-done` | Evidencia fresca del DoD | `commands`, `results`, `timestamp` |
| `goldfish` | Revisión con contexto limpio | `verdict`, `findings`, `context_isolation` |

Validación:

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py \
  validate --kind tdd --task-id TSK-GRIL-c9f2-001 --require --json
```

### Approval

`.quinoto-spec/approvals/{APPROVAL_ID}.json`, schema v1:

```json
{
  "schema_version": 1,
  "approval_id": "GRIL-c9f2-APPLY",
  "subject": "2026-12-02-grill-informed-proposal-workflow",
  "action": "apply",
  "decision": "approved",
  "requested_by": "agente QuinotoSpec (Apply GRIL-c9f2)",
  "decided_by": "maintainer (confirmación explícita en la sesión)",
  "rationale": "El usuario confirmó explícitamente el diseño...",
  "scope": "Tareas TSK-GRIL-c9f2-001..004...",
  "decided_at": "2026-12-02T21:57:41+00:00"
}
```

Validación:

```bash
python3 agent-dist/skills/quinotospec-rules-enforce/approval_validate.py \
  --root . --require-approval \
  --approval-id GRIL-c9f2-APPLY \
  --approval-subject 2026-12-02-grill-informed-proposal-workflow \
  --approval-action apply
```

### Changelog v2

`.quinoto-spec/changelog/YYYY-MM-DD-{PREFIX}-{slug}.md`:

- Encabezado `## [Fecha: YYYY-MM-DD] - Título`.
- Sección `### Resumen` con bullets.
- Línea opcional `**Time Saved**`.
- **Append-only**: nunca se edita ni elimina una entrada; una reversión agrega `type: revert`.
- `INDEX.md` se regenera y está en `.gitignore`.

### Delta Specs

`proposals/{...}/delta-specs/{dominio}/spec.md` con secciones:

- `ADDED Requirements`
- `MODIFIED Requirements` (incluye `Was:` y `Reason:`)
- `REMOVED Requirements` (incluye `Reason:` y `Migration:`)
- `RENAMED Requirements`

### Specs vigentes

`.quinoto-spec/specs/{dominio}/spec.md`. Actualmente existen dos dominios: `ui` y `workflow`. Los consumidores (`create-proposal`, `apply`) los leen para habilitar MODIFIED/REMOVED.

### Ownership manifest

`.quinoto-spec/ownership.json` en el directorio del IDE:

| Campo | Contenido |
|---|---|
| `schema_version` | Versión del manifest |
| `installer_version` | Versión que instaló |
| `ide` | IDE destino |
| `installed_at` | Timestamp |
| `files[]` | Ruta relativa + SHA-256 |
| `agents_managed` | Si `AGENTS.md` es gestionado |

Reglas de seguridad: rutas relativas, sin `..`, sin absolutas, y nunca incluye el propio manifest. `uninstall` solo borra rutas listadas.

### Backup manifest

`.quinoto-spec/backups/backup-{timestamp}/manifest.json`:

| Campo | Contenido |
|---|---|
| `schema_version` | Versión del manifest |
| `backup_id` | Identificador único |
| `created_at` / `created_epoch` | Timestamp |
| `type` | `full` \| `incremental` |
| `scope` | Alcance |
| `source_root` | Raíz respaldada |
| `base_backup` | Backup base (si incremental) |
| `algorithm` | `sha256` |
| `files[]` | Ruta, tamaño, SHA-256 |
| `deleted[]` | Archivos eliminados desde el backup base |
| `file_count` / `total_size` | Totales |

### Mimir index

`.quinoto-spec/mimir/index.json`: índice BM25 regenerable sobre discovery, specs y propuestas. Se consume con `search.py --cite` para obtener `file:line`. No es fuente de verdad y está gitignored.

## Flujo de backup y restore

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant B as backup.py
    participant S as Staging
    participant FS as .quinoto-spec/backups/

    U->>B: backup.py create --root . --type full
    B->>B: Descubrir archivos dentro de .quinoto-spec
    B->>S: Copiar payload a staging temporal
    B->>S: Calcular SHA-256 por archivo
    B->>S: Escribir manifest.json
    B->>FS: os.replace(staging, destino) atómico
    B-->>U: JSON {backup, path}

    U->>B: backup.py verify --backup <id>
    B->>FS: Leer manifest y recalcular hashes
    B-->>U: Resultado de integridad

    U->>B: backup.py restore --backup <id> --yes
    B->>B: Verificar manifest + staging
    B->>FS: Restaurar con rollback ante fallo
    B-->>U: Resultado
```

Comandos:

```bash
python3 agent-dist/skills/quinotospec-backup/backup.py create --root . --json
python3 agent-dist/skills/quinotospec-backup/backup.py verify --root . --backup <id> --json
python3 agent-dist/skills/quinotospec-backup/backup.py restore --root . --backup <id> --yes
python3 agent-dist/skills/quinotospec-backup/backup.py list --root .
python3 agent-dist/skills/quinotospec-backup/backup.py clean --root . --keep 5
```

## Acceso a datos

| Necesidad | Comando |
|---|---|
| Estado consolidado | `contract.py inspect --root . --json` |
| Validar contrato | `contract.py validate --root . --strict` |
| Leer changelog | `contract.py changelog --root . --json` |
| Buscar decisiones | `mimir/search.py --root . "consulta" --cite` |
| Ver evidencia | `evidence_validate.py validate --kind <kind> --task-id <id> --json` |
| Ver aprobaciones | `approval_validate.py --root . --json` |
| Dashboard | `python3 agent-dist/ui/server.py --root . --json` |

## Estado global

### Servidor UI

`State` mantiene un resumen en memoria y lo refresca por request (`State.refresh`). El servidor es `ThreadingHTTPServer`; el estado de selección de proyecto se pasa por query, no se persiste. No hay caché con invalidación explícita: cada request relee el disco.

### Cliente

No hay cliente persistente. El navegador solo consume HTML/JSON.

## Migraciones, seeds y mantenimiento

- **No hay migraciones de base de datos.** Los cambios de esquema se manejan con `schema_version` en evidencia, aprobaciones y backups; un schema desconocido se rechaza.
- **Seeds**: no aplican. `install.sh` genera `config.yaml` y `AGENTS.md`; el discovery se genera con la skill.
- **Changelog**: migración v1 → v2 soportada por `update-changelog` (lee v1, escribe v2).
- **Limpieza**: `scripts/cleanup-temp.sh` y `backup.py clean` con dry-run por defecto.
- **Regenerables**: `mimir/index.json`, `changelog/INDEX.md`, `reviews/.artifacts/`.

## Servicios externos

| Servicio | Uso | Obligatorio | Notas |
|---|---|---|---|
| GitHub | Hosting, Releases, Actions | Solo para CI/release | `release.yml`, `ci.yml`, `huginn-muninn.yml` |
| PyPI | Resolución de dependencias del ejemplo FastAPI | Solo ejemplo | `pip-audit` consulta OSV/PyPI |
| npm registry | Ejemplo Express | Solo ejemplo | Sin lockfile versionado |
| crates.io | Ejemplo Axum | Solo ejemplo | `cargo` no está instalado en este entorno |
| Playwright / Chromium | Review visual experimental | No | Requiere consentimiento explícito |
| MCP del IDE | Backend alternativo de Playwright Review | No | Puede requerir reinicio del IDE |

**No hay telemetría, autenticación remota, base de datos gestionada ni colas.**

## Datos que requieren ejecución o permisos

| Dato | Cómo obtenerlo |
|---|---|
| Esquema exacto de `/api/summary` | Levantar UI y ejecutar `curl /api/summary` |
| Conteo de entradas de evidencia | `find .quinoto-spec/evidence -name '*.json' | wc -l` |
| Estado de backups | `backup.py list --root . --json` |
| Cobertura de tests | No implementada; requeriría `pytest-cov` para Python y `jest --coverage` para el ejemplo Node |

## Brechas de datos

1. El esquema JSON de `/api/summary` no está versionado ni testeado por contrato.
2. `config.yaml` no tiene un validador de esquema dedicado más allá del dispatcher.
3. Los backups no se ejecutan automáticamente antes de `apply`; dependen de la disciplina del agente.
4. No hay retención automática de evidencia antigua.

## 🔗 Referencias

- `agent-dist/skills/quinotospec-contract/contract.py`
- `agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py`
- `agent-dist/skills/quinotospec-rules-enforce/approval_validate.py`
- `agent-dist/skills/quinotospec-backup/backup.py`
- `agent-dist/skills/quinotospec-mimir/`
- `docs/ARTIFACT-CONTRACT.md`
- `.quinoto-spec/` — estado real del proyecto
