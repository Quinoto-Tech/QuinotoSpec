# Endpoints y OpenAPI: QuinotoSpec

Superficie HTTP local (dashboard read-only) y superficie CLI del paquete. No existe API de negocio.

Guardar en: `.quinoto-spec/discovery/04-endpoints-and-openapi.md`

**Discovery Date:** 2026-12-05
**Versión:** 3.4.0
**Fuente:** `agent-dist/ui/server.py`, `readers.py`, `install.sh`

## Resumen

QuinotoSpec **no expone una API REST de aplicación**. El único servidor HTTP es el **dashboard local read-only** (`agent-dist/ui/server.py`), que usa `http.server.ThreadingHTTPServer` de la stdlib y sirve HTML generado en servidor más dos endpoints JSON.

| Superficie | Tipo | Autenticación | Escritura |
|---|---|---|---|
| `agent-dist/ui/server.py` | HTTP local (loopback) | Ninguna | Ninguna (read-only) |
| `agent-dist/skills/**/*.py` | CLI Python | Sistema de archivos | Según script |
| `install.sh` | CLI Bash | Sistema de archivos | Instalación/desinstalación |
| Plugins/hooks | Integración IDE | Runtime del IDE | Inyección de contexto |

## Mapeo de endpoints HTTP

| Ruta | Método | Query | Respuesta | Propósito |
|---|---|---|---|---|
| `/health` | GET | — | `application/json` | Liveness del servidor |
| `/api/summary` | GET | `project` | `application/json` | Resumen completo del estado |
| `/` | GET | `project` | `text/html` | Dashboard |
| `/projects` | GET | `project` | `text/html` | Lista multi-proyecto |
| `/proposals` | GET | `project`, `q` | `text/html` | Lista/búsqueda de propuestas |
| `/proposals/<slug>` | GET | `project` | `text/html` | Detalle de propuesta |
| `/tasks` | GET | `project`, `q` | `text/html` | Lista/búsqueda de tareas |
| `/tasks/<TASK_ID>` | GET | `project` | `text/html` | Detalle de tarea |
| `/changelog` | GET | `project` | `text/html` | Changelog consolidado |
| `/discovery` | GET | `project` | `text/html` | Índice de discovery |
| `/discovery/<archivo>` | GET | `project` | `text/html` | Archivo de discovery |
| `/constitution` | GET | `project` | `text/html` | Constitución activa |
| `/specs` | GET | `project` | `text/html` | Lista de specs |
| `/specs/<dominio>` | GET | `project` | `text/html` | Spec de un dominio |
| `/evidence` | GET | `project` | `text/html` | Evidencia por tarea |
| `/gates` | GET | `project` | `text/html` | Estado de gates |
| `/static/<archivo>` | GET | — | `text/css`, `image/*`, `application/javascript` | Assets (CSS y Mermaid) |
| `*` | GET | — | `text/html` 404 | Ruta no encontrada |

**No hay rutas POST/PUT/PATCH/DELETE.** El servidor no implementa `do_POST`.

### Parámetros

| Parámetro | Ubicación | Tipo | Default | Descripción |
|---|---|---|---|---|
| `project` | query | string | primer proyecto / raíz | Selecciona proyecto en modo multi-root |
| `q` | query | string | `""` | Filtro de búsqueda en `/proposals` y `/tasks` |
| `--root` | CLI | path | `.` | Raíz con `.quinoto-spec/` |
| `--roots` | CLI | CSV | `""` | Raíces multi-proyecto |
| `--host` | CLI | string | `127.0.0.1` | Interfaz de escucha |
| `--port` | CLI | int | `8765` | Puerto (`0` = efímero) |
| `--no-browser` | CLI | flag | `false` | No abrir navegador |
| `--json` | CLI | flag | `false` | Imprimir resumen JSON y salir |
| `--tui` | CLI | flag | `false` | Dashboard de terminal y salir |
| `--stop` | CLI | flag | `false` | Detener instancias en ejecución |

### Formato de errores

| Código | Cuerpo | Cuándo |
|---|---|---|
| `404` | HTML con `Propuesta no encontrada`, `Tarea no encontrada`, `Spec no encontrado`, `Archivo no encontrado` o `Ruta no encontrada` | Recurso inexistente |
| `500` | HTML con `Error leyendo el proyecto: <detalle>` | Excepción al leer `.quinoto-spec/` |

Los errores 500 no tumban el proceso: el handler captura `Exception` para que un archivo mal formado no derribe la UI.

## Flujo de request/response

```mermaid
sequenceDiagram
    autonumber
    actor U as Navegador
    participant S as ThreadingHTTPServer
    participant R as readers.py
    participant FS as .quinoto-spec/

    U->>S: GET /api/summary?project=quinotospec-package
    S->>S: urlparse + parse_qs
    S->>R: State.refresh(project)
    R->>FS: Leer discovery, proposals, tasks, changelog, specs, evidence
    FS-->>R: Contenido
    R-->>S: dict (summary)
    S->>S: json.dumps(ensure_ascii=False, indent=2)
    S-->>U: 200 application/json

    U->>S: GET /proposals?q=grill
    S->>R: State.refresh(project)
    R-->>S: dict
    S->>S: templates.proposals_page(summary, q)
    S-->>U: 200 text/html
```

### Ejemplo real de respuesta — `/health`

```bash
curl -s http://127.0.0.1:8765/health
```

```json
{"status": "ok", "root": "/home/usuario/proyecto"}
```

### Ejemplo real de respuesta — `/api/summary`

La estructura incluye, como mínimo:

```json
{
  "name": "quinotospec-package",
  "root": "/home/usuario/proyecto",
  "multi": false,
  "projects": [],
  "selected_project": null,
  "proposals": [
    {
      "slug": "2026-12-02-grill-informed-proposal-workflow",
      "title": "Grill-Informed Proposal Workflow",
      "status": "completada",
      "tasks": [],
      "stories": []
    }
  ],
  "changelog": [],
  "discovery": [],
  "specs": [],
  "evidence": [],
  "gates": {}
}
```

> Las claves exactas y su anidamiento dependen de `readers.py`; el contrato JSON **no está versionado** (ver hallazgo F-07 en `07-findings-and-recommendations.md`).

## OpenAPI mínimo (superficie JSON)

Solo se documentan los endpoints JSON. Las rutas HTML devuelven `text/html` y no forman parte de un contrato consumible por terceros.

```yaml
openapi: 3.0.3
info:
  title: QuinotoSpec Local UI API
  version: 3.4.0
  description: >
    Dashboard local read-only. Escucha en 127.0.0.1 por defecto.
    Sin autenticación; no escribir en el proyecto.
servers:
  - url: http://127.0.0.1:8765
paths:
  /health:
    get:
      operationId: health
      summary: Liveness del servidor
      responses:
        "200":
          description: Servidor operativo
          content:
            application/json:
              schema:
                type: object
                required: [status, root]
                properties:
                  status:
                    type: string
                    example: ok
                  root:
                    type: string
                    example: /home/usuario/proyecto
  /api/summary:
    get:
      operationId: summary
      summary: Resumen del estado del proyecto
      parameters:
        - name: project
          in: query
          required: false
          schema:
            type: string
          description: Raíz o alias del proyecto en modo multi-root
      responses:
        "200":
          description: Resumen completo
          content:
            application/json:
              schema:
                type: object
                additionalProperties: true
        "500":
          description: Error leyendo el proyecto
          content:
            text/html:
              schema:
                type: string
```

## Autenticación y autorización

- **No hay autenticación.** El servidor asume un entorno local monousuario.
- Por defecto escucha en `127.0.0.1`, no en `0.0.0.0`; el usuario puede cambiarlo con `--host`, y eso expone la UI a la red.
- No hay CORS explícito, CSRF ni cabeceras de seguridad (`CSP`, `X-Frame-Options`, `X-Content-Type-Options`).
- **Mitigaciones presentes**:
  - Servidor read-only: no hay métodos de escritura.
  - `/static/` valida que el path resuelto permanezca dentro de `static/`.
  - `read_discovery_file` y `read_spec_file` resuelven la ruta y leen desde directorios canónicos.
- **Riesgo residual**: cualquier proceso local que alcance el puerto puede leer el estado del proyecto. No hay secretos en `.quinoto-spec/`, pero sí rutas y metadatos.

## Superficie CLI

### `install.sh`

| Flag | Acción |
|---|---|
| `--cursor`, `--opencode`, `--claude`, `--cline`, `--antigravity`, `--generic` | IDE destino |
| `--global`, `--root` | Instalación global |
| `--opencode-major 1\|2` | Forzar versión de OpenCode |
| `--verify` | Verificar instalación existente |
| `--uninstall` | Desinstalar archivos gestionados |
| `--yes`, `-y` | Modo no interactivo |
| `--version` | Versión del instalador |
| `-h`, `--help` | Ayuda |

### UI (`agent-dist/ui/server.py`)

```bash
python3 agent-dist/ui/server.py --root . --no-browser
python3 agent-dist/ui/server.py --roots /proj/a,/proj/b --port 0
python3 agent-dist/ui/server.py --root . --json
python3 agent-dist/ui/server.py --root . --tui
python3 agent-dist/ui/server.py --stop
```

### Validadores y análisis

| Script | Comando típico | Salida |
|---|---|---|
| `contract.py` | `contract.py validate --root . --strict` | Texto + exit code |
| `contract.py` | `contract.py inspect --root . --json` | JSON |
| `rules_enforce.py` | `rules_enforce.py --root . --profile package --action preflight --mode strict --check all --json` | JSON |
| `evidence_validate.py` | `evidence_validate.py validate --kind tdd --task-id TSK-... --require --json` | JSON |
| `approval_validate.py` | `approval_validate.py --root . --require-approval ...` | JSON |
| `huginn-muninn/check.sh` | `check.sh --json` | JSON (`S_final`) |
| `mimir/search.py` | `search.py --root . "consulta" --cite` | Texto con `file:line` |
| `backup.py` | `backup.py create --root . --json` | JSON |
| `norns.py` | `norns.py bump --root . --version X.Y.Z` | JSON |
| `skald.py` | `skald.py check --root .` | JSON |
| `check.py` (jormungandr) | `check.py --root . --json` | JSON de ciclos |

> Los scripts de skill viven dentro de `agent-dist/skills/<skill>/`; en una instalación se resuelven desde el directorio de configuración del IDE. `VPAT-k4m7` corrigió la resolución de estas rutas.

## Recomendaciones para pruebas de integración de API

### Pruebas mínimas sugeridas

```bash
# 1. Levantar la UI en puerto efímero y capturar el puerto
python3 agent-dist/ui/server.py --root . --port 0 --no-browser &
# (leer el puerto del log; alternativa: --json para no levantar servidor)

# 2. Health check
curl -fsS http://127.0.0.1:<puerto>/health | jq -e '.status == "ok"'

# 3. Resumen JSON con claves obligatorias
curl -fsS http://127.0.0.1:<puerto>/api/summary | jq -e 'has("proposals") and has("changelog")'

# 4. 404 de propuesta inexistente
test "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:<puerto>/proposals/no-existe)" = "404"

# 5. Path traversal en static
test "$(curl -s -o /dev/null -w '%{http_code}' 'http://127.0.0.1:<puerto>/static/../../etc/passwd')" = "404"

# 6. Read-only: hash de .quinoto-spec antes y después
find .quinoto-spec -type f -exec sha256sum {} + | sort | sha256sum
```

La suite existente `tests/test-ui.sh` ya cubre parte de estos casos. Verificar que siga registrada en `tests/run-all-tests.sh`.

### Matriz de casos

| Caso | Entrada | Esperado |
|---|---|---|
| Health | `GET /health` | 200 JSON `status=ok` |
| Summary | `GET /api/summary` | 200 JSON con propuestas/changelog |
| Multi-proyecto | `GET /projects` | 200 HTML con selector |
| Búsqueda vacía | `GET /proposals?q=` | 200 HTML sin error |
| Propuesta inexistente | `GET /proposals/no-existe` | 404 HTML |
| Tarea inexistente | `GET /tasks/TSK-NOEX-000` | 404 HTML |
| Discovery inexistente | `GET /discovery/99-nope.md` | 404 HTML |
| Traversal estático | `GET /static/../../etc/passwd` | 404 |
| Método no soportado | `POST /api/summary` | 501 (BaseHTTPRequestHandler) |
| Archivo corrupto | YAML/Markdown inválido | 500 controlado, servidor sigue vivo |

### Brechas de prueba

1. No hay tests de contrato para el esquema JSON de `/api/summary` (solo smoke de claves).
2. No se prueba `--host 0.0.0.0` ni el comportamiento sin loopback.
3. No se prueba concurrencia real sobre `State.refresh` (estado compartido).
4. No hay test de headers de seguridad (no existen).

## Datos que requieren ejecución

Para completar la documentación de endpoints en un proyecto consumidor haría falta:

```bash
python3 agent-dist/ui/server.py --root <proyecto> --port 0 --no-browser
# y luego ejercitar las rutas con curl
```

No se requieren credenciales ni permisos especiales.

## 🔗 Referencias

- `agent-dist/ui/server.py` — router y handler
- `agent-dist/ui/readers.py` — lectura de `.quinoto-spec/`
- `agent-dist/ui/templates.py` — render HTML
- `tests/test-ui.sh` — suite de UI
- `docs/ARCHITECTURE.md` — contexto de capas
