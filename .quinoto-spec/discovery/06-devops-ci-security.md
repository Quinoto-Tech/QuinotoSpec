# DevOps, CI y Seguridad: QuinotoSpec

Entorno de desarrollo, pipelines, automatización, auditoría de dependencias, backups y postura de seguridad.

Guardar en: `.quinoto-spec/discovery/06-devops-ci-security.md`

**Discovery Date:** 2026-12-05
**Versión:** 3.4.0

## Resumen

El proyecto no despliega una aplicación: distribuye un paquete y valida su integridad. Su DevOps se concentra en **CI multi-OS y multi-versión de Python**, **release por tag con smoke test del tarball**, **watch diario de entropía** y **validación local mediante Git hooks**.

Fortalezas observadas: instalador sin `curl | bash`, staging transaccional, manifest de ownership, validadores fail-closed y suite amplia de regresión. Brechas principales: dependencias de ejemplo con vulnerabilidad conocida, acciones de GitHub sin pin por SHA, UI local sin autenticación y skills mayormente prompt-only.

## Configuración de entorno de desarrollo

### Requisitos

| Herramienta | Versión | Obligatorio |
|---|---|---|
| Bash | `>= 4.0` | Sí |
| Git | `>= 2.0` | Sí |
| Python | `>= 3.8` | Sí |
| Node.js | 18+ | No (plugin, ejemplo Express, Playwright) |
| ShellCheck | 0.11.0 | Solo para lint |
| cargo | — | No (ejemplo Axum) |

### Variables de entorno

| Variable | Uso | Default |
|---|---|---|
| `QUINOTOSPEC_ALLOW_NO_NODE` | No tratar Node ausente como warning en `--strict` | `false` |
| `QUINOTOSPEC_HOOK_PLATFORM` | Plataforma del hook (`cursor`, `claude`, `generic`) | `generic` |
| `QUINOTOSPEC_INSTALL_TEST_MODE` | Modo test del instalador | — |
| `QUINOTOSPEC_INSTALL_FAIL_STAGE` | Simular fallo en una etapa del instalador (tests E2E) | — |
| `QUINOTOSPEC_OPENCODE_MAJOR` | Forzar major de OpenCode | autodetectado |
| `BASH_PATH` | Bash alternativo en CI (macOS) | `bash` |
| `PLUGIN_ROOT` | Raíz del plugin en hooks | derivada del script |

No se requieren secretos para el desarrollo local. El release usa `GITHUB_TOKEN` provisto por Actions.

### Setup local

```bash
git clone https://github.com/Quinoto-Tech/QuinotoSpec.git
cd quinotospec-package

# Verificar entorno
bash --version && python3 --version && git --version

# Instalar hooks de desarrollo (opcional)
./scripts/install-hooks.sh

# Validación completa
bash scripts/validate-all.sh --strict
```

### Stack de ejemplo

```bash
# FastAPI
cd examples/python-fastapi
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m pytest -q

# Express
cd examples/node-express && npm install && npm test

# Axum
cd examples/rust-axum && cargo test
```

## Pipelines de CI/CD

### CI — `.github/workflows/ci.yml`

| Job | Runner | Qué hace |
|---|---|---|
| `test` | `ubuntu-latest`, `macos-latest` | Ejecuta `scripts/validate-all.sh --strict` |
| `compatibility` | `ubuntu-latest` | Python 3.8, 3.11 y 3.13 con `--strict` |
| `package-smoke` | `ubuntu-latest` (Python 3.13) | Empaqueta el tarball y ejecuta smoke test |
| `example-playground` | `ubuntu-latest` (Python 3.13) | Instala FastAPI y corre `pytest` |
| `lint-shell` | `ubuntu-latest` | Instala ShellCheck 0.11.0 y ejecuta `scripts/lint-shell.sh` |

Disparadores: push a `master`, `main` y `release-*`; pull requests a `master` y `main`.

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Desarrollador
    participant GH as GitHub
    participant CI as ci.yml
    participant V as validate-all.sh
    participant T as run-all-tests.sh
    participant P as package-release.sh
    participant S as smoke-release.sh

    Dev->>GH: push / pull request
    GH->>CI: Disparar jobs
    CI->>V: --strict (ubuntu + macos)
    V->>T: 32 suites
    V->>V: rules_enforce + links + versión
    CI->>P: Empaquetar (job package-smoke)
    P->>S: Smoke del tarball
    alt Fallo
        CI-->>GH: Check rojo
        GH-->>Dev: Notificación
    else Éxito
        CI-->>GH: Checks verdes
    end
```

### Release — `.github/workflows/release.yml`

Disparador: push de tag `v*`.

1. Valida versión y ejecuta `validate-all.sh --strict`.
2. Construye el paquete con `scripts/package-release.sh`.
3. Ejecuta `scripts/smoke-release.sh`.
4. Genera notas desde el changelog.
5. Publica con `softprops/action-gh-release@v3`.
6. Marca prerelease según el estado del manifest.

### Entropía — `.github/workflows/huginn-muninn.yml`

| Aspecto | Valor |
|---|---|
| Disparadores | `pull_request`, push a `master`/`main`, cron `0 6 * * *`, manual |
| Métrica | `S_final` (Shannon + proxies de testing) |
| Umbral | Falla si `S_final >= 0.76` |
| Salida | `/tmp/entropy.json`, comentario en PR, historial opcional |
| Permisos | `contents: read`, `pull-requests: write` |

## Scripts de automatización

| Script | Propósito | Uso |
|---|---|---|
| `validate-all.sh` | Gate integral | `--strict` |
| `lint-shell.sh` | ShellCheck | — |
| `check-links.sh` | Links internos (y externos opcional) | `--internal-only` |
| `check-readme-parity.py` | Paridad ES/EN | — |
| `check-readme-commands.py` | Comandos documentados existen | — |
| `check-skill-workflow-drift.py` | Comando ↔ skill consistente | — |
| `generate-command-stubs.py` | Regenerar/verificar stubs | `--check`, `--write` |
| `package-release.sh` | Tarball de release | `<versión> <destino>` |
| `smoke-release.sh` | Smoke del tarball | `<tar.gz>` |
| `update-version.sh` | Sincronizar versión en archivos | `<versión>` |
| `install-hooks.sh` | Enlazar `.githooks/` a `.git/hooks/` | — |
| `cleanup-temp.sh` | Limpiar temporales/cachés | `--days N --dry-run` |

### Git hooks

| Hook | Qué valida |
|---|---|
| `pre-commit` | Frontmatter de workflows modificados, sintaxis básica de archivos staged |
| `pre-push` | Checks adicionales antes de publicar |

### Cron jobs

| Dónde | Frecuencia | Acción |
|---|---|---|
| GitHub Actions | Diario 06:00 UTC | Huginn & Muninn |
| Local | No hay cron | — |

## Revisión rápida de seguridad

### Fortalezas observadas

1. **Instalador sin descarga remota**: no hay `curl | bash` ni `wget` en `install.sh`.
2. **Staging transaccional**: `mktemp -d` en el mismo padre, `os.replace` atómico, limpieza en fallo.
3. **Ownership manifest**: `uninstall` solo elimina archivos listados; rechaza rutas absolutas, `..` y el propio manifest.
4. **Validación de symlinks**: el instalador rechaza destinos peligrosos (por ejemplo, settings symlinkeados).
5. **Path traversal mitigado** en `/static/` y en lectores de discovery/specs.
6. **UI loopback**: `127.0.0.1` por defecto; sin métodos de escritura.
7. **Sin secretos en el repo**: `.gitignore` excluye `.env`, backups, índices y artefactos de review.
8. **Validadores fail-closed**: contrato, evidencia, aprobación y gobernanza devuelven exit code distinto de cero.

### Riesgos y brechas

| # | Riesgo | Severidad | Evidencia |
|---|---|---|---|
| S-1 | UI sin autenticación ni cabeceras de seguridad | Media | `server.py`; solo mitiga el bind a loopback |
| S-2 | Acciones de GitHub fijadas por tag, no por SHA | Media | `uses: actions/checkout@v7`, `setup-python@v7`, `action-gh-release@v3` |
| S-3 | Dependencia vulnerable en ejemplo FastAPI | Media | `pytest 8.4.2` → `PYSEC-2026-1845`, fix `9.0.3` |
| S-4 | Ejemplo Node sin lockfile | Baja | No hay `package-lock.json`; resolución no reproducible |
| S-5 | Mermaid vendorizado sin firma/verificación | Baja | `agent-dist/ui/static/mermaid.min.js` (≈3.2 MB) |
| S-6 | Skills prompt-only sin control de ejecución | Media | Muchas reglas no son verificables por archivo |
| S-7 | `--host 0.0.0.0` permitido | Baja | Expone la UI a la red si el usuario lo pide |
| S-8 | Aprobación humana basada en archivo | Media | `approval_validate.py` no prueba identidad |

### Superficie de ataque

- **Local**: UI HTTP en loopback, lectura de `.quinoto-spec/`, ejecución de scripts por el agente.
- **Cadena de suministro**: acciones de CI, PyPI/npm/crates.io para ejemplos, `mermaid.min.js` vendorizado.
- **Instalación**: escritura en directorios del IDE; el manifest limita el borrado posterior.
- **No hay**: puertos públicos, auth remota, base de datos, ejecución de código de terceros en runtime del paquete.

## Auditoría de dependencias

### Paquete QuinotoSpec

- **Python**: sin dependencias obligatorias. `PyYAML` es opcional.
- **Node**: sin `package.json` raíz. Dependencias solo en `examples/node-express`.
- **Sistema**: Bash, Git, Python. ShellCheck fijado en CI.

### Ejemplo Python (`examples/python-fastapi`)

Comando ejecutado el 2026-12-05:

```bash
cd examples/python-fastapi
pip-audit -r requirements.txt
```

Resultado:

| Paquete | Versión resuelta | ID | Fix | Severidad reportada |
|---|---|---|---|---|
| `pytest` | `8.4.2` | `PYSEC-2026-1845` | `9.0.3` | Según OSV/PyPI |

**Observación:** `requirements.txt` limita `pytest>=8,<9`, por lo que la resolución cae en una versión vulnerable. El ejemplo es un playground, pero CI lo instala y ejecuta. Recomendación: subir el rango a `pytest>=9,<10` o fijar `9.0.3`, y añadir `pip-audit` a CI.

### Ejemplo Node (`examples/node-express`)

No se pudo ejecutar una auditoría reproducible:

```bash
cd examples/node-express
npm audit
```

**Motivo:** no hay `package-lock.json` versionado; `npm audit` requiere un árbol resuelto. Recomendación: commitear el lockfile y ejecutar `npm ci && npm audit --audit-level=high` en CI.

### Ejemplo Rust (`examples/rust-axum`)

```bash
cd examples/rust-axum
cargo audit
```

**No ejecutado:** `cargo` no está instalado en el entorno de discovery. Recomendación: añadir un job opcional con `cargo-audit`.

### Recomendación de automatización

```yaml
# Ejemplo de job a añadir a ci.yml
dependency-audit:
  runs-on: ubuntu-latest
  steps:
    - uses: actions/checkout@v7
    - uses: actions/setup-python@v7
      with:
        python-version: "3.13"
    - run: python -m pip install pip-audit
    - run: pip-audit -r examples/python-fastapi/requirements.txt
```

## Backup, versionado y recuperación

### Versionado

- `.version`, `manifest.json`, `install.sh` (`INSTALLER_VERSION`) y `.cursor-plugin/plugin.json` deben coincidir; `validate-all.sh` lo verifica.
- Tags `vX.Y.Z` disparan release.
- Changelog de release en `CHANGELOG.md` (Keep a Changelog) y changelog de trabajo en `.quinoto-spec/changelog/` (v2).

### Backup

```bash
# Crear backup completo
python3 agent-dist/skills/quinotospec-backup/backup.py create --root . --type full --json

# Verificar integridad SHA-256
python3 agent-dist/skills/quinotospec-backup/backup.py verify --root . --backup <id> --json

# Listar
python3 agent-dist/skills/quinotospec-backup/backup.py list --root .

# Restaurar (transaccional)
python3 agent-dist/skills/quinotospec-backup/backup.py restore --root . --backup <id> --yes

# Limpiar (dry-run por defecto)
python3 agent-dist/skills/quinotospec-backup/backup.py clean --root . --keep 5
```

### Recuperación ante desastres

| Escenario | Recuperación |
|---|---|
| Corrupción de `.quinoto-spec/` | `backup.py restore` |
| Instalación fallida | Rollback automático del instalador |
| Borrado accidental de archivos del IDE | Reinstalar; el manifest de ownership evita tocar archivos ajenos |
| Multi-repo | `quinotospec-bifrost --backup` genera `tar.gz` federado; restore manual |
| Pérdida total del repo | Clonar desde GitHub + regenerar discovery; los backups locales no están en git |

### Brechas de recuperación

1. Los backups locales no se replican fuera de la máquina.
2. No hay retención automática ni verificación programada.
3. Bifrost DR no restaura automáticamente.
4. El paquete no ejecuta backup antes de `apply`; depende de la disciplina del agente.

## Checklist de DevOps

- [x] CI en Linux y macOS
- [x] Matriz de compatibilidad Python 3.8/3.11/3.13
- [x] Smoke test del tarball en CI
- [x] Release automatizado por tag
- [x] Lint de shell con versión fijada
- [x] Watch diario de entropía
- [x] Suite de tests registrada y sin suites huérfanas
- [x] Manifest de ownership y rollback
- [x] Backups verificables con SHA-256
- [ ] Auditoría de dependencias en CI
- [ ] Pin de GitHub Actions por SHA
- [ ] Cobertura medida y publicada
- [ ] Replicación externa de backups
- [ ] Cabeceras de seguridad en UI

## 🔗 Referencias

- `.github/workflows/ci.yml`, `release.yml`, `huginn-muninn.yml`
- `scripts/validate-all.sh`, `package-release.sh`, `smoke-release.sh`
- `.githooks/pre-commit`, `.githooks/pre-push`
- `.shellcheck-version`
- `agent-dist/skills/quinotospec-backup/backup.py`
- `docs/TROUBLESHOOTING.md`, `docs/MIGRATION-GUIDE.md`
