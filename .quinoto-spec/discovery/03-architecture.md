# Arquitectura: QuinotoSpec

Descripción de capas, módulos, patrones de diseño y flujos principales del paquete.

Guardar en: `.quinoto-spec/discovery/03-architecture.md`

**Discovery Date:** 2026-12-05
**Versión:** 3.4.0

## Resumen

QuinotoSpec es un **paquete de instrucciones y herramientas** que se instala dentro del entorno de un IDE. No tiene servidor de aplicación ni base de datos: su arquitectura es la de un **payload declarativo con utilidades ejecutables alrededor**.

```mermaid
flowchart TD
    A[Usuario / Agente en el IDE] -->|slash command| B[Workflow stub<br/>agent-dist/workflows]
    B -->|delega por ruta| C[Skill<br/>agent-dist/skills/*/SKILL.md]
    C -->|puede invocar| D[Script Python/Bash<br/>validadores y análisis]
    C -->|produce/lee| E[.quinoto-spec/<br/>propuestas, specs, evidencia]
    D -->|valida| E
    D -->|consulta| F[Discovery / código / git]
    G[install.sh] -->|staging + rollback| H[Directorio del IDE<br/>commands, skills, agents, rules]
    H --> I[Plugin / hook de sesión]
    I -->|inyecta bootstrap| A
    J[UI server.py] -->|read-only| E
```

## Capas de la arquitectura

| Capa | Componente | Responsabilidad | Depende de |
|---|---|---|---|
| 1. Distribución | `install.sh`, `manifest.json`, `scripts/package-release.sh` | Detectar IDE, stagear payload, escribir manifest de ownership, rollback atómico | Bash 4+, Git, Python 3 |
| 2. Activación | `agent-dist/bootstrap/`, `agent-dist/hooks/`, `agent-dist/plugins/` | Inyectar contexto de sesión y hacer visible la metodología | IDE/plugin runtime |
| 3. Interfaz | `agent-dist/workflows/*.md` | Stubs de slash commands que delegan en una skill por ruta | Skills |
| 4. Conocimiento | `agent-dist/skills/*/SKILL.md` | Prompts canónicos de cada workflow | Discovery, artefactos |
| 5. Gobernanza | `agent-dist/rules/`, `agent-dist/skills/quinotospec-rules-enforce/`, `quinotospec-contract/` | Reglas y validadores observables | Python stdlib, `.quinoto-spec/` |
| 6. Datos | `.quinoto-spec/` | Propuestas, specs, evidencia, aprobaciones, changelog, backups | Sistema de archivos |
| 7. Observabilidad | `agent-dist/ui/`, `huginn-muninn`, `mimir`, `tiwaz-rune` | Dashboard, índice BM25, métricas de entropía | Python stdlib |

## Componentes principales

### 1. Instalador (`install.sh`)

- **Detección de IDE** (`opencode`, `cursor`, `claude`, `cline`, `antigravity`, `generic`) y de instalación global vs. local.
- **Staging transaccional**: copia el payload a `mktemp -d` y solo lo mueve al destino si todas las validaciones pasan.
- **Manifest de ownership**: registra qué archivos instaló el paquete para que `uninstall` no borre archivos ajenos.
- **Rollback**: si falla un paso, restaura el `AGENTS.md` previo y elimina lo stageado.
- **Modo test**: `QUINOTOSPEC_INSTALL_TEST_MODE` y `QUINOTOSPEC_INSTALL_FAIL_STAGE` permiten simular fallos en tests E2E.
- **Escritura de configuración**: genera `.quinoto-spec/config.yaml` y `AGENTS.md` desde templates.

### 2. Bootstrap y hooks de sesión

- `agent-dist/bootstrap/quinotospec-bootstrap.md` es la fuente única del contexto inicial (mandato, comandos, red flags).
- `agent-dist/hooks/session-start.sh` lo transforma al formato que espera cada plataforma:
  - Claude Code: `hookSpecificOutput.additionalContext`.
  - Cursor: JSON de hook.
  - Genérico: texto plano.
- `agent-dist/plugins/opencode-v2/index.js` inyecta el bootstrap en `event.system` si el marcador `<quinotospec-bootstrap>` no está presente. El plugin v1 (`plugins/opencode/`) es legacy.
- El bootstrap tiene prioridad sobre `AGENTS.md`; `AGENTS.md` queda como referencia offline y fallback.

### 3. Delegación comando → skill

Desde `SKDP-m2q8`, cada archivo `agent-dist/workflows/quinotospec.<workflow>.md` es un **stub**:

```markdown
Lee la skill `quinotospec-<skill>` ... pasando `$ARGUMENTS` como contexto.
Resuelve la ruta en este orden: `agent-dist/skills/...` (repo fuente),
`.opencode/...`, `.cursor/...`, `.claude/...`, `.agent/...` (local),
`~/.config/opencode/...`, `~/.cursor/...`, `~/.claude/...` (global).
Si no existe, detén y reporta las rutas intentadas.
```

Consecuencias:

- La **skill es la única fuente del prompt**; no hay copias sincronizadas.
- `scripts/check-skill-workflow-drift.py` valida en CI que cada workflow apunte a una skill existente.
- `scripts/generate-command-stubs.py --check` detecta stubs desactualizados.

### 4. Skills

95 skills, cada una en `agent-dist/skills/<nombre>/SKILL.md`. Se clasifican en:

| Tipo | Ejemplos | Tiene script |
|---|---|---|
| Metodología | `create-proposal`, `create-tasks`, `apply`, `review` | No (prompt-only) |
| Gobernanza | `contract`, `rules-enforce`, `evidence_validate`, `approval_validate` | Sí |
| Disciplina | `tdd`, `debug`, `verify-before-done`, `constitution`, `worktree` | Parcial |
| Nórdicas | `norns`, `skald`, `jormungandr`, `valkyrie`, `bifrost`, `mimir`, `huginn-muninn` | Sí |
| Infraestructura | `backup`, `extension-manager`, `template-resolver`, `agent-config` | Sí |
| UI/Review | `ui`, `review` (Playwright) | Sí |

### 5. Contrato de artefactos (`contract.py`)

Fuente de verdad de IDs, estados y estructura:

- **Prefijo**: `^[A-Za-z]{4}-[A-Za-z0-9]{4}$` (legacy admite 3 letras).
- **ID canónico**: `US|TSK-<MNEM>-<sufijo>-<NNN>`.
- **Estados**: `proposed`, `in_progress`, `pending`, `completed`, `blocked`, `cancelled`, `archived`.
- **Comandos**: `validate`, `inspect`, `changelog`, `new-prefix`, entre otros.
- Los formatos legacy se leen con adapters y no se reescriben automáticamente.

### 6. Dispatcher de gobernanza (`rules_enforce.py`)

Validador **read-only** que cubre lo observable:

| Check | Qué verifica |
|---|---|
| `contract` | Estructura y estados de artefactos |
| `paths` | Existencia y ubicación canónica de archivos |
| `configuration` | Configuración crítica y aprobaciones requeridas |
| `product-agreement` | DoR/DoD con contenido real |
| `evidence` | Evidencia TDD/debug/verify/goldfish estructurada |
| `approval` | Aprobaciones humanas acotadas por sujeto/acción |
| `constitution` | Principios activos del proyecto |

No ejecuta comandos ni prueba identidad; eso queda fuera de un validador de archivos.

### 7. Resolución de templates (4 capas)

`quinotospec-template-resolver` resuelve en este orden, de mayor a menor prioridad:

```text
1. .quinoto-spec/overrides/
2. .quinoto-spec/presets/      (ordenados por priority)
3. .quinoto-spec/extensions/   (ordenados por priority)
4. agent-dist/ del core
```

Los consumidores no deben abrir `agent-dist/templates/` directamente.

### 8. Estado persistente (`.quinoto-spec/`)

| Directorio | Contenido | Escritura |
|---|---|---|
| `discovery/` | 8 archivos de contexto | Discovery / humanos |
| `proposals/` | Propuestas, historias, tareas, delta-specs | Workflows |
| `specs/` | Specs vigentes por dominio | Apply / Archive |
| `evidence/` | JSON de tdd, debug, verify-before-done, goldfish | Agente + validador |
| `approvals/` | Decisiones humanas con subject/action | Humano + validador |
| `changelog/` | Entradas v2 append-only | `update-changelog` |
| `backups/` | Backups del estado | `backup` |
| `mimir/` | Índice BM25 regenerable | `mimir` |
| `reviews/` | Artefactos de review (ignorados en git) | `review` |
| `scripts/` | Scripts temporales `temp_*` | Agente |

### 9. UI local

`agent-dist/ui/server.py` usa `ThreadingHTTPServer` y expone un dashboard **read-only**:

- Lee `.quinoto-spec/` con `readers.py`.
- Renderiza con `templates.py` (HTML generado en servidor).
- Soporta multi-proyecto (`--roots`), búsqueda (`?q=`), Markdown y Mermaid lazy.
- Nunca escribe en el proyecto.

## Patrones de diseño observados

| Patrón | Dónde | Propósito |
|---|---|---|
| **Stub + delegación** | Workflows → skills | Fuente única sin duplicar prompts |
| **Manifest de ownership** | `install.sh` | Uninstall seguro sin borrar archivos ajenos |
| **Transacción con staging** | `install.sh`, `backup.py` | Atomicidad y rollback |
| **Validador read-only** | `rules_enforce.py` | Separar verificación de ejecución |
| **Contrato con adapters** | `contract.py` | Compatibilidad legacy sin reescritura |
| **Resolución en capas** | `template_resolver.py` | Extensibilidad sin fork del core |
| **Checker + gate** | `huginn-muninn`, `goldfish` | Métrica medible con umbral bloqueante |
| **Plugin/hook adapter** | `plugins/`, `hooks/` | Un bootstrap, múltiples IDEs |
| **Append-only log** | `changelog/` v2 | Evitar conflictos multi-agente |
| **Shared library** | `agent-dist/lib/quinotospec_common.py` | Evitar duplicación de resolución de root y carga de módulos |

## Flujos principales

### Flujo A — Instalación transaccional

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant I as install.sh
    participant FS as Sistema de archivos
    participant IDE as Directorio del IDE

    U->>I: ./install.sh --ide opencode --global
    I->>I: Detectar IDE y versión de OpenCode
    I->>FS: mktemp -d (staging)
    I->>FS: Copiar payload + generar config/AGENTS.md
    I->>I: Validar rutas y conflictos
    alt Validación OK
        I->>IDE: Mover payload stageado
        I->>IDE: Escribir manifest de ownership
        I->>IDE: Instalar plugin/hook
        I-->>U: Instalación completada
    else Fallo
        I->>FS: Restaurar AGENTS.md previo
        I->>FS: Eliminar staging
        I-->>U: Error + rollback
    end
```

### Flujo B — Inicio de sesión del agente

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant IDE as IDE (OpenCode/Cursor/Claude)
    participant P as Plugin o hook
    participant B as bootstrap.md
    participant A as Agente

    U->>IDE: Abre el proyecto / inicia sesión
    IDE->>P: Evento SessionStart
    P->>B: Leer bootstrap
    P->>P: Quitar frontmatter y formatear payload
    P->>A: Inyectar contexto (si no está ya)
    A->>A: Aplicar Proposal First y gates
    A-->>U: Respuesta alineada a la metodología
```

### Flujo C — Proposal First con gates

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant CMD as Workflow
    participant SK as Skill
    participant RE as rules_enforce / contract
    participant EV as Evidencia
    participant FS as .quinoto-spec/

    U->>CMD: /quinotospec.create-proposal
    CMD->>SK: Delegar (leer SKILL.md)
    SK->>RE: validate --strict + product-agreement
    alt Gate falla
        RE-->>SK: Error bloqueante
        SK-->>U: Detener y pedir corrección
    else Gate OK
        SK->>SK: Discovery dirigido + Mimir + conflictos
        SK->>U: Alineación (una decisión por turno)
        U-->>SK: Confirmación explícita
        SK->>FS: proposal.md + delta-specs + prefijo
        SK->>FS: changelog v2
    end
    Note over U,FS: Apply exige tdd.json, debug.json (si aplica),<br/>verify-before-done.json, goldfish.json y approval.json
```

### Flujo D — Lectura desde la UI

```mermaid
sequenceDiagram
    autonumber
    actor U as Navegador
    participant S as server.py
    participant R as readers.py
    participant T as templates.py
    participant FS as .quinoto-spec/

    U->>S: GET /proposals?q=grill
    S->>R: State.refresh(project)
    R->>FS: Leer proposal.md, tareas, changelog
    R-->>S: Estructura en memoria
    S->>T: proposals_page(summary, q)
    T-->>S: HTML
    S-->>U: 200 text/html
    Note over S,FS: Solo lectura; nunca escribe en .quinoto-spec/
```

## Componentes reutilizables e integraciones internas

| Componente | Reutilizado por |
|---|---|
| `agent-dist/lib/quinotospec_common.py` | Scripts de skills (resolución de root, carga de módulos por ruta) |
| `contract.py` | `artifact-engine`, `mark-done`, `review`, `norns`, `update-changelog` |
| `rules_enforce.py` | `validate-all.sh`, CI, `pre-commit`/`pre-push` |
| `evidence_validate.py` | `tdd`, `debug`, `verify-before-done`, `goldfish`, `mark-done` |
| `approval_validate.py` | Workflows que requieren aprobación humana |
| `templates.py` / `readers.py` | UI y tests de UI |
| `mimir` | `create-proposal`, `search`, `help` |

## Invariantes arquitectónicos

1. **El core no depende del estado del usuario** para instalarse; solo lee y escribe en el destino elegido.
2. **Ningún workflow escribe artefactos sin pasar sus gates** (contrato, producto, aprobación, evidencia).
3. **La UI es estrictamente read-only**; no expone rutas de escritura.
4. **Los formatos legacy se leen, no se reescriben**.
5. **El changelog v2 es append-only**; una reversión agrega una entrada `revert`.
6. **Toda decisión humana queda registrada** en `.quinoto-spec/approvals/`; una conversación no sustituye el registro.
7. **Los scripts son stdlib-only** salvo dependencias opcionales explícitas.

## Riesgos arquitectónicos

| Riesgo | Causa | Mitigación |
|---|---|---|
| Comportamiento no determinista | Muchas skills son prompts | Checks observables + suites de presencia de reglas |
| Acoplamiento a rutas de IDE | 6 destinos distintos | Detección centralizada + tests `test-installed-paths.sh` |
| Deriva comando↔skill | 49 stubs | `check-skill-workflow-drift.py` y `generate-command-stubs.py --check` |
| Estado global en UI | `ThreadingHTTPServer` con estado compartido | Uso local monousuario; revisar antes de multiusuario |
| Crecimiento del payload | 95 skills, 3.2 MB de Mermaid | Lazy loading; revisar peso en release |

## 🔗 Referencias

- `install.sh` — instalador transaccional
- `agent-dist/bootstrap/quinotospec-bootstrap.md`
- `agent-dist/hooks/session-start.sh`
- `agent-dist/plugins/opencode-v2/index.js`
- `agent-dist/skills/quinotospec-contract/contract.py`
- `agent-dist/skills/quinotospec-rules-enforce/rules_enforce.py`
- `agent-dist/ui/server.py`
- `docs/ARCHITECTURE.md`
- `docs/ARTIFACT-CONTRACT.md`
