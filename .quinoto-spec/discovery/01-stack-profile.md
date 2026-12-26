# 🛠️ Stack Profile: QuinotoSpec

Perfil tecnológico del paquete: lenguajes, frameworks, gestores, runners de test y estándares detectados.

Guardar en: `.quinoto-spec/discovery/01-stack-profile.md`

**Discovery Date:** 2026-12-05
**Versión analizada:** 3.4.0 — *Warband: Hird Edition* (`beta-rc`)
**Skill ejecutada:** `quinotospec-stack-detect`
**Último commit considerado:** `56eb81e` — *feat(proposal): alineación conversacional grill (GRIL-c9f2)*

## Resumen

QuinotoSpec **no es una aplicación en ejecución**: es un paquete de configuración y distribución de una metodología de desarrollo para agentes de IA. No hay servidor de negocio, base de datos ni proceso residente. El "runtime" real es el IDE del usuario (OpenCode, Cursor, Claude Code, Cline o Antigravity) que carga los archivos instalados, más los scripts de soporte en Bash y Python.

El repositorio combina seis superficies técnicas:

1. **Instalador transaccional** en Bash (`install.sh`, 1.779 líneas).
2. **Payload declarativo** en Markdown/YAML/JSON/TOML (`agent-dist/`).
3. **Herramientas de gobernanza y análisis** en Python stdlib (`agent-dist/skills/*/*.py`).
4. **Dashboard local read-only** en Python stdlib + JavaScript (`agent-dist/ui/`).
5. **Plugins y hooks de sesión** para inyectar el bootstrap en cada IDE.
6. **Ejemplos ejecutables** para FastAPI, Express y Axum (`examples/`).

## 🏗️ Core Technologies

| Rol | Tecnología | Versión mínima / observada | Evidencia |
|---|---|---|---|
| Lenguaje de automatización | **Bash** | `>= 4.0` | `install.sh`, `scripts/*.sh`, `tests/*.sh`, `.githooks/*` |
| Lenguaje de herramientas | **Python** | `>= 3.8`; CI prueba 3.8, 3.11 y 3.13 | 35 scripts en `agent-dist/`, 10 archivos `tests/test-*.py` |
| Integración con IDE | **JavaScript (CJS + ESM)** | Node.js opcional; ESM para OpenCode v2 | `agent-dist/plugins/opencode/quinotospec-plugin.js`, `agent-dist/plugins/opencode-v2/index.js` |
| UI local | **Python `http.server` + HTML/CSS/JS** | stdlib; sin build de frontend | `agent-dist/ui/server.py`, `readers.py`, `templates.py` |
| Configuración | **YAML + JSON + TOML** | — | `manifest.json`, `.quinoto-spec/config.yaml`, `agent-defaults.toml` |
| Documentación | **Markdown** | — | 49 workflows, 95 skills, 9 agentes, 18 reglas, 13 templates |
| Framework de aplicación | **Ninguno** | — | No hay Express, FastAPI, Django, Rails ni ORM en el paquete |
| Gestor de paquetes del paquete | **Ninguno** | — | Distribución por tarball + `install.sh`; sin `pyproject.toml`, `setup.py`, `package.json` raíz ni lockfiles |
| Control de versiones | **Git** | `>= 2.0` | `.githooks/pre-commit`, `.githooks/pre-push`, tags `v*` |
| CI/CD | **GitHub Actions** | — | `.github/workflows/ci.yml`, `release.yml`, `huginn-muninn.yml` |
| Linter de shell | **ShellCheck** | `0.11.0` (fijado en `.shellcheck-version`) | CI `lint-shell` |
| Linter/format de Python | **Ruff** | observado 0.12.5 en `.ruff_cache` | Ejecución local; no hay configuración versionada |

### Inventario verificado

| Superficie | Cantidad | Fuente de verdad |
|---|---:|---|
| Workflows (slash commands) | **49** | `manifest.json`; `agent-dist/workflows/*.md` |
| Skills | **95** | `manifest.json`; `agent-dist/skills/*/SKILL.md` |
| Agentes | **9** | `agent-dist/agents/*.md` |
| Reglas | **18** | `agent-dist/rules/quinotospec-rules.md` |
| Templates | **13** | `agent-dist/templates/` |
| Scripts Python del payload | **35** | `find agent-dist -name '*.py'` |
| Scripts de automatización | **12** | `scripts/*.sh` + `scripts/*.py` |
| Suites de test shell | **32** | `tests/run-all-tests.sh` |
| Archivos `unittest` Python | **10** | `tests/test-*.py` |
| Workflows de GitHub Actions | **3** | `.github/workflows/` |
| Dependencias obligatorias de terceros | **0** | Solo stdlib de Python y herramientas del sistema |

### Dependencias de terceros

**Cero dependencias Python obligatorias.** Los scripts usan `argparse`, `json`, `re`, `sys`, `pathlib`, `hashlib`, `subprocess`, `datetime`, `shutil`, `tempfile`, `http.server`, `urllib`, `unicodedata` y `dataclasses`.

Dependencias **opcionales**:

```python
# agent-dist/skills/quinotospec-extension-manager/extension_manager.py
import yaml  # soft-import con try/except ImportError; valida YAML si está disponible
```

- **Node.js**: solo necesario para el plugin de OpenCode, el ejemplo Express y Playwright Review. El plugin OpenCode v2 es un objeto ESM sin imports de `@opencode-ai/plugin`, para no exigir `bun`/`npm` en el directorio de configuración.
- **Chromium**: solo para `quinotospec-review --playwright` (experimental, nunca se instala sin consentimiento).
- **Mermaid**: `agent-dist/ui/static/mermaid.min.js` (≈3.2 MB) está vendorizado y se carga de forma lazy.

## 🧪 Quality & Testing

| Capa | Herramienta | Cómo se ejecuta |
|---|---|---|
| Suites de contrato/instalación | Bash + `set -euo pipefail` | `./tests/run-all-tests.sh` |
| Lógica Python | `unittest` | `python3 -m unittest tests.test_contract -v` (patrón por archivo) |
| Validación integral | `scripts/validate-all.sh` | `bash scripts/validate-all.sh --strict` |
| Lint de shell | ShellCheck 0.11.0 | `bash scripts/lint-shell.sh` |
| Consistencia de docs | scripts Python propios | `check-links.sh`, `check-readme-parity.py`, `check-readme-commands.py`, `check-skill-workflow-drift.py` |
| Empaquetado | `package-release.sh` + `smoke-release.sh` | `bash scripts/package-release.sh 3.4.0 /tmp/dist` |

`scripts/validate-all.sh --strict` es el gate de release y encadena: suite completa de tests → dispatcher de gobernanza (`rules_enforce.py --profile package --action preflight`) → links internos → consistencia de versión → chequeos de higiene.

**Cobertura:** no se mide cobertura del paquete. El testing es de contrato/regresión (presencia de reglas, rutas de instalación, idempotencia, rollback), no de líneas.

## 🚢 Infrastructure & DevOps

- **CI** (`ci.yml`): matriz `ubuntu-latest` + `macos-latest`, jobs de compatibilidad Python 3.8/3.11/3.13, `package-smoke`, `example-playground` (FastAPI + pytest), y `lint-shell` con versión de ShellCheck fijada.
- **Release** (`release.yml`): se dispara con tags `v*`, valida, empaqueta el tarball, genera notas y publica el GitHub Release.
- **Entropía** (`huginn-muninn.yml`): cron diario `0 6 * * *`, calcula `S_final` y falla el job si `S_final >= 0.76`.
- **Git hooks** (`.githooks/`): `pre-commit` valida frontmatter de workflows y sintaxis de archivos modificados; `pre-push` ejecuta checks adicionales. Se instalan con `scripts/install-hooks.sh`.
- **Contenedores:** no hay `Dockerfile` ni `docker-compose.yml`; el paquete se distribuye como tarball y se instala en el IDE.
- **Dependencias de CI:** acciones fijadas por tag mayor (`actions/checkout@v7`, `actions/setup-python@v7`, `softprops/action-gh-release@v3`), no por SHA.

## 📝 Coding Standards (Detectados)

- **Stdlib-first**: Python sin dependencias externas obligatorias.
- **Fail-closed**: validadores devuelven código distinto de cero y el workflow se detiene.
- **Transaccionalidad**: instalación por staging + manifest de ownership + rollback; nunca se borran archivos ajenos.
- **Idempotencia**: prefijos con sufijo único, changelog v2 append-only, backups con hash SHA-256.
- **Prompt-only donde no hay ejecutable**: muchas skills son instrucciones Markdown; su cumplimiento depende del agente.
- **Fuente única**: los comandos `/quinotospec.*` delegan en la skill por ruta de archivo; `SKILL.md` es el prompt canónico.
- **Español técnico** en documentación y prompts; identificadores y CLI en inglés.
- **Archivos temporales** en `.quinoto-spec/scripts/temp_*` o `/tmp`, nunca en la raíz.

## Verificación rápida

```bash
# Versión y manifiesto
cat .version && python3 -c "import json;print(json.load(open('manifest.json'))['version'])"

# Suite completa
bash tests/run-all-tests.sh

# Gate estricto de release
bash scripts/validate-all.sh --strict

# Stack y conteos
find agent-dist -name '*.py' | wc -l
ls agent-dist/skills | wc -l
```

## Riesgos del stack

| Riesgo | Impacto | Mitigación actual |
|---|---|---|
| Skills prompt-only no ejecutables | El agente puede omitir reglas | Suites de `grep` + dispatcher de gobernanza para lo observable |
| Bash como lenguaje principal | Portabilidad macOS/Linux | CI en ambos OS; `BASH_PATH` configurable |
| Node/Chromium opcionales | Funciones experimentales no disponibles | Detección y mensajes claros; nunca instalación automática |
| Sin cobertura medida | Regresiones silenciosas en lógica no cubierta | 32 suites de contrato + 10 archivos `unittest` |

## 🔗 Referencias

- `manifest.json` — inventario y feature flags
- `install.sh` — instalador y versión
- `tests/run-all-tests.sh` — suites registradas
- `scripts/validate-all.sh` — gate integral
- `.github/workflows/` — CI, release y entropía
- `docs/ARCHITECTURE.md` — arquitectura del paquete
