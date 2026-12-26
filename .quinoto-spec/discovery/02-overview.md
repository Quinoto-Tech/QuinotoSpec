# Resumen Ejecutivo del Proyecto: QuinotoSpec

Vista general del paquete: qué hace, cómo se estructura, cómo se ejecuta y cuáles son sus riesgos principales.

Guardar en: `.quinoto-spec/discovery/02-overview.md`

**Discovery Date:** 2026-12-05
**Versión:** 3.4.0 — *Warband: Hird Edition*
**Estado de release:** `beta-rc`
**Último commit:** `56eb81e` — alineación conversacional grill (GRIL-c9f2)

## Resumen

**QuinotoSpec** es una metodología y un sistema de configuración de agentes para desarrollo asistido por IA. Su flujo central es **Proposal First / Context Slicing**: entender el proyecto, escribir una propuesta técnica, desglosarla en user stories y tareas atómicas, implementar con gates de TDD y evidencia, y archivar con trazabilidad.

El repositorio **no es una aplicación de negocio**. Es un paquete distribuible que instala instrucciones, workflows, skills, agentes, reglas y plantillas dentro del directorio de configuración del IDE que usa el agente:

| IDE | Instalación global | Instalación local |
|---|---|---|
| OpenCode | `~/.config/opencode/` | `<proyecto>/.opencode/` |
| Cursor | `~/.cursor/` | `<proyecto>/.cursor/` |
| Claude Code | `~/.claude/` | `<proyecto>/.claude/` |
| Cline | `~/.config/cline/` | `<proyecto>/.cline/` |
| Antigravity | `~/.gemini/config/` | `<proyecto>/.agents/` |
| Genérico | `~/.config/agent/` | `<proyecto>/.agent/` |

El valor del producto está en tres mecanismos:

1. **Bootstrap de sesión**: el contexto de QuinotoSpec se inyecta al iniciar cada sesión (plugin en OpenCode v1/v2, hook en Cursor y Claude Code).
2. **Artefactos estructurados**: propuestas, historias y tareas con IDs canónicos, estados normalizados y DAG de dependencias.
3. **Gobernanza ejecutable**: reglas que se validan con scripts (contrato, evidencia TDD, aprobación humana, constitución, entropía).

## Información del repositorio

### Estructura principal

```text
quinotospec-package/
├── install.sh                 # Instalador multi-IDE transaccional (1.779 líneas)
├── manifest.json              # Inventario y feature flags (fuente de verdad de conteos)
├── .version                   # 3.4.0
├── AGENTS.md                  # Guía de agentes (referencia offline)
├── README.md / README_EN.md   # Documentación bilingüe
├── CHANGELOG.md               # Changelog de release (Keep a Changelog)
├── V3_ROADMAP.md              # Roadmap por fases
│
├── agent-dist/                # PAYLOAD que se instala en el IDE
│   ├── workflows/             # 49 workflows → se instalan como commands/
│   ├── skills/                # 95 skills; scripts de soporte en Python/Bash
│   ├── agents/                # 9 agentes especializados
│   ├── rules/                 # 18 reglas de gobernanza
│   ├── templates/             # 13 plantillas
│   ├── bootstrap/             # Contexto inyectado al iniciar sesión
│   ├── hooks/                 # Hook de sesión + configuración por IDE
│   ├── plugins/               # Plugin OpenCode v1 (legacy) y v2 (recomendado)
│   ├── config/                # agent-defaults.toml (capa 1 de agentes)
│   └── ui/                    # Dashboard local read-only
│
├── scripts/                   # 12 scripts de validación, release y limpieza
├── tests/                     # 32 suites shell + 10 archivos unittest
├── examples/                  # Playgrounds FastAPI, Express y Axum
├── docs/                      # Arquitectura, contrato, migración, troubleshooting
├── extensions/                # Catálogo de extensiones y guía de desarrollo
└── .github/workflows/         # CI, release y watch de entropía
```

### Archivos de entrada

| Punto de entrada | Propósito |
|---|---|
| `install.sh` | Instalación/actualización/desinstalación en el IDE |
| `scripts/validate-all.sh` | Gate integral de validación |
| `tests/run-all-tests.sh` | Suite completa de regresión |
| `agent-dist/ui/server.py` | Dashboard local read-only |
| `agent-dist/hooks/session-start.sh` | Inyección de contexto al iniciar sesión |
| `agent-dist/plugins/opencode-v2/index.js` | Plugin de OpenCode v2 |
| `scripts/package-release.sh` | Construcción del tarball de release |

## Comandos básicos

### Instalación

```bash
# Instalación interactiva (detecta IDE)
./install.sh

# Instalación global no interactiva para OpenCode
./install.sh --global --ide opencode --non-interactive

# Instalar en una ruta específica
./install.sh --path /ruta/al/proyecto --ide generic

# Ver ayuda completa
./install.sh --help
```

### Validación y tests

```bash
# Suite completa
bash tests/run-all-tests.sh

# Gate estricto (recomendado antes de commit/push)
bash scripts/validate-all.sh --strict

# Lint de shell
bash scripts/lint-shell.sh

# Un archivo unittest puntual
python3 -m unittest tests.test_contract -v
```

### Empaquetado y release

```bash
bash scripts/package-release.sh 3.4.0 /tmp/quinotospec-dist
bash scripts/smoke-release.sh /tmp/quinotospec-dist/quinotospec-3.4.0.tar.gz
```

### UI local

```bash
python3 agent-dist/ui/server.py --root . --no-browser
# http://127.0.0.1:8765

python3 agent-dist/ui/server.py --root . --json   # resumen JSON y salir
python3 agent-dist/ui/server.py --root . --tui    # dashboard de terminal
```

### Ejemplos

```bash
cd examples/python-fastapi && python3 -m pytest -q
cd examples/node-express && npm install && npm test
cd examples/rust-axum && cargo test
```

### Pre-requisitos de entorno

- Bash `>= 4.0` (macOS suele requerir `brew install bash`).
- Git `>= 2.0`.
- Python `>= 3.8` (`python3` en PATH).
- Node.js: opcional (plugin, ejemplo Express, Playwright Review).
- No se requieren permisos de root para instalar en modo local/global de usuario.

## Flujo de trabajo que promueve

```text
Discovery → Propuesta → User Stories → Tareas → Apply (TDD) → Review → Mark Done → Archive
```

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant A as Agente
    participant G as Gates
    participant FS as .quinoto-spec/

    U->>A: /quinotospec.discovery
    A->>FS: Genera 8 archivos de contexto
    U->>A: /quinotospec.create-proposal
    A->>G: Contrato + DoR/DoD + conflictos
    alt Gate bloqueante falla
        G-->>A: Error
        A-->>U: Detener y corregir
    else Gates OK
        A->>U: Alineación de decisiones
        U-->>A: Confirmación
        A->>FS: proposal.md + delta-specs
    end
    U->>A: /quinotospec.create-tasks
    A->>FS: user-stories.md + tasks
    U->>A: /quinotospec.apply
    A->>G: tdd.json + verify + goldfish + approval
    A->>FS: Implementación + evidencia
    U->>A: /quinotospec-mark-done
    A->>FS: Estados + archive
```

Gates destacados:

| Gate | Artefacto de evidencia | Bloqueante |
|---|---|---|
| Product Agreement Check (DoR/DoD) | `discovery/08-product-and-agreements.md` | Sí |
| Contrato de artefactos | `contract.py validate --strict` | Sí |
| TDD | `.quinoto-spec/evidence/{TASK_ID}/tdd.json` | Sí |
| Verificación antes de completar | `.quinoto-spec/evidence/{TASK_ID}/verify-before-done.json` | Sí |
| Goldfish (contexto limpio) | `.quinoto-spec/evidence/{TASK_ID}/goldfish.json` | Sí |
| Aprobación humana | `.quinoto-spec/approvals/{APPROVAL_ID}.json` | Sí |
| Constitución | `constitution_validate.py` | Sí |

## Estado actual del dogfooding

| Propuesta | Estado | Tema |
|---|---|---|
| `2026-11-13-playwright-proposal-review` (PWRE-9f2c) | 🟢 En curso | Review visual de propuestas con Playwright |
| `2026-11-17-validator-path-resolution` (VPAT-k4m7) | ✅ Completada | Rutas de validadores en instalaciones |
| `2026-11-18-command-to-skill-delegation` (SKDP-m2q8) | ✅ Completada | Comandos delegan en skills |
| `2026-12-02-grill-informed-proposal-workflow` (GRIL-c9f2) | ✅ Completada | Alineación conversacional antes de escribir |

`08-product-and-agreements.md` sigue siendo una **plantilla sin completar**; el gate de producto bloqueará nuevas propuestas salvo excepción documentada y aprobada.

## Lista rápida de riesgos y puntos críticos

| # | Riesgo | Severidad | Señal |
|---|---|---|---|
| 1 | Skills prompt-only sin verificación de comportamiento | Alta | El agente puede omitir reglas aunque los tests pasen |
| 2 | DoR/DoD vacíos bloquean el flujo Proposal First | Alta | `08-product-and-agreements.md` es plantilla |
| 3 | UI local sin autenticación | Media | Escucha en `127.0.0.1`, pero no valida usuario |
| 4 | Cobertura de código no medida | Media | No hay `--coverage` en el gate |
| 5 | Acciones de GitHub sin pin por SHA | Media | `uses: ...@vN` |
| 6 | Dependencia vulnerable en ejemplo FastAPI | Media | `pytest 8.4.2` → `PYSEC-2026-1845`, fix 9.0.3 |
| 7 | Worktree/apply prompt-only | Media | Aislamiento depende del agente |
| 8 | Playwright Review experimental | Baja | Requiere Node 18+ y Chromium |
| 9 | Instalaciones legacy sin manifest de ownership | Baja | Migración manual |
| 10 | Drift comando↔skill | Baja | Mitigado por `check-skill-workflow-drift.py` |

## Notas de frescura

- Última pasada de discovery: **2026-12-05**.
- Cambios relevantes desde la pasada anterior (2026-11-14): review con Playwright (PWRE-9f2c), delegación comando→skill (SKDP-m2q8), resolución de rutas de validadores instalados (VPAT-k4m7), gate goldfish y preservación de `08` (QSPE-a7f3), alineación grill (GRIL-c9f2).
- Regenerar con `/quinotospec.refresh-discovery` cuando pasen 30 días o cambien workflows, reglas, gates o el instalador.
