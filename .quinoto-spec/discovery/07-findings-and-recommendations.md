# Hallazgos y Recomendaciones: QuinotoSpec

Deuda técnica, riesgos, brechas de calidad y roadmap priorizado.

Guardar en: `.quinoto-spec/discovery/07-findings-and-recommendations.md`

**Discovery Date:** 2026-12-05
**Versión:** 3.4.0
**Base:** revisión de código, CI, tests, docs y configuración al commit `56eb81e`

## Resumen ejecutivo

QuinotoSpec tiene una base de ingeniería sólida para un paquete de configuración: instalador transaccional, contrato de artefactos, gates de evidencia y gobernanza, 32 suites de regresión y CI multi-OS. La deuda principal no está en el código Bash/Python, sino en **la naturaleza prompt-only de la metodología**: muchas reglas viven en Markdown y no pueden verificarse por comportamiento, solo por presencia de texto.

Los riesgos que más afectan al usuario son, en orden:

1. **DoR/DoD vacíos** bloquean el flujo Proposal First (gate de producto).
2. **Reglas prompt-only** permiten que el agente omita pasos aunque los tests pasen.
3. **Dependencia vulnerable** en el ejemplo FastAPI instalada por CI.
4. **Cadena de suministro de CI** sin pin por SHA.
5. **UI local sin autenticación ni cabeceras**, aceptable en loopback pero frágil si se expone.

## Estado de validación

| Comando | Resultado | Evidencia |
|---|---|---|
| `contract.py validate --root . --strict` | ✅ 0 errores, 0 warnings | Ejecutado 2026-12-05 |
| `scripts/validate-all.sh --strict` | ✅ exit 0 — 32/32 suites, 0 errores, 0 warnings | `/tmp/qs-validate.log` |
| `pip-audit -r examples/python-fastapi/requirements.txt` | ⚠️ 2 vulnerabilidades en 1 paquete (`pytest`) | Ejecutado 2026-12-05 |
| `npm audit` (ejemplo Express) | No ejecutable sin lockfile | Sin `package-lock.json` |
| `cargo audit` (ejemplo Axum) | No ejecutado | `cargo` ausente |

## Hallazgos priorizados

| ID | Hallazgo | Severidad | Prioridad | Esfuerzo |
|---|---|---|---|---|
| F-01 | Reglas prompt-only sin verificación de comportamiento | Alta | P1 | Alto |
| F-02 | DoR/DoD vacíos bloquean propuestas | Alta | P1 | Bajo |
| F-03 | `pytest` vulnerable en ejemplo FastAPI | Media | P1 | Bajo |
| F-04 | GitHub Actions sin pin por SHA | Media | P2 | Bajo |
| F-05 | UI local sin auth ni cabeceras de seguridad | Media | P2 | Medio |
| F-06 | Auditoría de dependencias fuera de CI | Media | P2 | Bajo |
| F-07 | Contrato JSON de CLIs/UI no versionado | Media | P2 | Medio |
| F-08 | Backups sin replicación ni retención automática | Media | P2 | Medio |
| F-09 | Cobertura de código no medida | Media | P2 | Medio |
| F-10 | UI reconstruye el resumen completo por request | Baja | P3 | Medio |
| F-11 | Estado compartido en `ThreadingHTTPServer` | Baja | P3 | Bajo |
| F-12 | Accesibilidad de UI no verificada | Baja | P3 | Medio |
| F-13 | Ejemplo Node sin lockfile | Baja | P3 | Bajo |
| F-14 | Frescura del discovery depende del humano | Baja | P3 | Bajo |
| F-15 | Worktree y apply son prompt-only | Media | P2 | Alto |

---

## F-01 — Reglas prompt-only sin verificación de comportamiento

### Evidencia

- 95 skills en `agent-dist/skills/*/SKILL.md`; la mayoría son instrucciones Markdown.
- Las suites asociadas verifican **presencia de texto**, no ejecución. Ejemplo: `tests/test-grill-alignment.sh` hace `grep` de frases como "una decisión por turno".
- `manifest.json` declara explícitamente: *"Workflows and rules remain primarily agent instructions outside the dispatcher"*.
- `rules_enforce.py` cubre contrato, rutas, configuración, evidencia y aprobaciones, pero no ejecuta comandos ni prueba identidad.

### Impacto

Un agente puede ignorar una regla (por ejemplo, no pedir confirmación antes de escribir la propuesta) y la suite seguirá verde. El usuario no tiene garantía de comportamiento, solo de que la instrucción existe.

### Recomendación

1. Convertir las reglas críticas en **validadores observables** cuando sea posible (archivos, estados, rutas).
2. Para lo que no sea observable, añadir tests de escenarios con un agente simulado o un `dry-run` que produzca trazas verificables.
3. Documentar por skill el nivel de garantía: `ejecutable`, `archivo-verificable`, `prompt-only`.

### Criterio de aceptación

- Inventario de skills con su nivel de garantía.
- Al menos las reglas BLOQUEANTES tienen un check ejecutable o un test de escenario.
- `manifest.json` refleja el nivel por feature.

---

## F-02 — DoR/DoD vacíos bloquean propuestas

### Evidencia

- `.quinoto-spec/discovery/08-product-and-agreements.md` solo contiene títulos, comentarios y bullets vacíos.
- El gate de producto en `create-proposal` es BLOQUEANTE.
- La propuesta GRIL-c9f2 necesitó una excepción documentada y aprobación `GRIL-c9f2-PROPOSAL-OVERRIDE`.

### Impacto

Cualquier propuesta nueva se detiene hasta que un humano complete los acuerdos. Es correcto por diseño, pero en la práctica el repositorio está en un estado donde el flujo se bloquea o depende de excepciones repetidas.

### Recomendación

- Completar `08` con visión, KPIs, DoR y DoD reales del paquete.
- Si el equipo no puede definirlos aún, registrar una excepción permanente y acotada, no excepciones por propuesta.

### Criterio de aceptación

- `08-product-and-agreements.md` contiene DoR y DoD con contenido sustantivo.
- `rules_enforce.py --check product-agreement` pasa sin excepción.

---

## F-03 — `pytest` vulnerable en ejemplo FastAPI

### Evidencia

```text
pip-audit -r examples/python-fastapi/requirements.txt
Found 2 known vulnerabilities in 1 package
Name   Version ID              Fix Versions
pytest 8.4.2   PYSEC-2026-1845 9.0.3
```

`requirements.txt` declara `pytest>=8,<9`.

### Impacto

CI instala y ejecuta el ejemplo (`example-playground`) con una versión vulnerable. El riesgo real es bajo (playground, sin datos), pero normaliza una dependencia insegura y puede fallar una auditoría futura.

### Recomendación

- Cambiar a `pytest>=9,<10` o fijar `9.0.3`.
- Verificar compatibilidad con `pytest-cov>=5,<7`.
- Añadir `pip-audit` a CI (ver F-06).

### Criterio de aceptación

- `pip-audit -r examples/python-fastapi/requirements.txt` sin vulnerabilidades.
- CI ejecuta `pytest` del ejemplo y `pip-audit`.

---

## F-04 — GitHub Actions sin pin por SHA

### Evidencia

`uses: actions/checkout@v7`, `actions/setup-python@v7`, `softprops/action-gh-release@v3` en los tres workflows.

### Impacto

Un tag mayor puede moverse a un commit malicioso o roto (riesgo de cadena de suministro). Es la recomendación estándar de GitHub para workflows sensibles.

### Recomendación

- Fijar cada acción por SHA completo con comentario de versión.
- Actualizar con Dependabot o Renovate.

### Criterio de aceptación

- Todas las acciones de `.github/workflows/` usan SHA con comentario `# vX.Y.Z`.
- CI valida el pin (script o política).

---

## F-05 — UI local sin autenticación ni cabeceras de seguridad

### Evidencia

- `server.py` no implementa auth.
- No envía `Content-Security-Policy`, `X-Content-Type-Options` ni `X-Frame-Options`.
- `--host` permite cambiar de `127.0.0.1` a `0.0.0.0`.
- Mitigaciones: read-only, loopback por defecto, validación de path traversal.

### Impacto

En el uso previsto (local, monousuario) el riesgo es bajo. Si un usuario expone la UI en red, cualquier cliente puede leer propuestas, tareas, evidencia y rutas del proyecto.

### Recomendación

- Advertir en `--host` distinto de loopback.
- Añadir cabeceras de seguridad básicas.
- Evaluar un token efímero para acceso remoto.

### Criterio de aceptación

- La UI envía cabeceras de seguridad.
- `--host` no-loopback imprime advertencia o exige `--allow-remote`.
- Test que verifica las cabeceras.

---

## F-06 — Auditoría de dependencias fuera de CI

### Evidencia

- No hay job de `pip-audit`, `npm audit` ni `cargo audit`.
- F-03 se detectó manualmente durante este discovery.

### Impacto

Una vulnerabilidad nueva en una dependencia de ejemplo o en tooling no se detecta hasta que alguien la busca.

### Recomendación

Añadir un job de auditoría con umbral `high` y fallo del pipeline. Cachear la base OSV si es posible.

### Criterio de aceptación

- Job `dependency-audit` en CI.
- Falla ante vulnerabilidades altas/críticas en ejemplos.

---

## F-07 — Contrato JSON de CLIs/UI no versionado

### Evidencia

- `/api/summary` devuelve una estructura que depende de `readers.py`.
- Los validadores emiten JSON con campos que evolucionan (`schema_version` existe en evidencia/aprobaciones, no en todos los scripts).
- No hay JSON Schema ni test de contrato para esas salidas.

### Impacto

Consumidores (UI, automatizaciones, agentes) pueden romperse ante cambios de claves sin aviso.

### Recomendación

- Publicar JSON Schema para `summary`, `contract inspect`, `evidence validate` y `rules_enforce`.
- Añadir `schema_version` a todas las salidas.
- Tests de contrato que fallen ante cambios incompatibles.

### Criterio de aceptación

- Schemas versionados en `docs/` o `agent-dist/`.
- Al menos `summary` y `contract inspect` con test de contrato.

---

## F-08 — Backups sin replicación ni retención automática

### Evidencia

- `backup.py` crea, verifica y restaura con SHA-256.
- `backups/` está gitignored.
- No hay cron ni replicación externa.
- Bifrost genera un `tar.gz` federado, pero el restore es manual.

### Impacto

La pérdida del disco implica pérdida de backups y del estado no versionado. La recuperación multi-repo requiere intervención manual.

### Recomendación

- Backups automáticos pre-`apply` cuando la tarea toque `.quinoto-spec/`.
- Retención configurable y verificación programada.
- Documentar una copia externa (otro disco, objeto remoto) como paso de DR.

### Criterio de aceptación

- Política de retención documentada y ejecutada.
- Verificación automática periódica.
- Procedimiento de restore probado en CI o smoke.

---

## F-09 — Cobertura de código no medida

### Evidencia

- No hay `--coverage` en el gate.
- No hay `pytest-cov` ni `coverage.py` para scripts del paquete.
- `validate-all.sh` valida contratos, no líneas.

### Impacto

Regresiones en lógica no cubierta por tests de contrato pueden pasar desapercibidas.

### Recomendación

- Medir cobertura de los scripts Python del payload con `coverage.py` (stdlib + herramienta opcional).
- Publicar cobertura por job, sin bloquear al inicio.
- Establecer un umbral gradual.

### Criterio de aceptación

- Reporte de cobertura en CI.
- Umbral definido y documentado.

---

## F-10 — UI reconstruye el resumen completo por request

### Evidencia

`server.py` llama `State.refresh(self._project)` en casi todas las rutas; `_page` también refresca para el layout.

### Impacto

Con proyectos grandes, cada navegación relee todo `.quinoto-spec/`. Aceptable en local, ineficiente en multi-proyecto o repos grandes.

### Recomendación

Cachear por `(root, mtime)` o construir un índice incremental.

### Criterio de aceptación

- Medición de tiempo por request antes/después.
- Caché invalidada correctamente al cambiar archivos.

---

## F-11 — Estado compartido en `ThreadingHTTPServer`

### Evidencia

`State` y `self._project` se usan en un servidor con hilos.

### Impacto

Riesgo de condiciones de carrera en multi-proyecto o requests concurrentes.

### Recomendación

Pasar el proyecto como parámetro explícito en lugar de estado de instancia; proteger caches con lock.

### Criterio de aceptación

- Test de concurrencia con dos proyectos.
- Sin estado mutable compartido por request.

---

## F-12 — Accesibilidad de UI no verificada

### Evidencia

No hay tests de accesibilidad ni auditoría Lighthouse/axe.

### Impacto

Posibles barreras para usuarios con lectores de pantalla o navegación por teclado.

### Recomendación

Añadir axe-core o Playwright a11y en la suite de UI.

### Criterio de aceptación

- Test de accesibilidad en CI.
- Cero violaciones críticas.

---

## F-13 — Ejemplo Node sin lockfile

### Evidencia

`examples/node-express/package.json` existe; no hay `package-lock.json`.

### Impacto

Instalaciones no reproducibles y `npm audit` no ejecutable.

### Recomendación

Commitear el lockfile y usar `npm ci` en CI.

### Criterio de aceptación

- `package-lock.json` versionado.
- CI ejecuta `npm ci && npm test`.

---

## F-14 — Frescura del discovery depende del humano

### Evidencia

La skill de discovery no se ejecuta automáticamente; la regla de 30 días es una advertencia.

### Impacto

El agente puede trabajar con contexto obsoleto.

### Recomendación

- Añadir al preflight una advertencia por antigüedad del discovery.
- Programar `refresh-discovery` en CI o cron.

### Criterio de aceptación

- Preflight advierte si el discovery supera 30 días.
- Existe un recordatorio automatizado.

---

## F-15 — Worktree y apply son prompt-only

### Evidencia

`quinotospec-worktree` y `quinotospec-apply` describen pasos, pero no hay un wrapper ejecutable que garantice baseline limpia, `git check-ignore` y permisos.

### Impacto

El aislamiento y la baseline dependen de que el agente siga las instrucciones.

### Recomendación

- Script `worktree_prepare.py` que cree el worktree, valide baseline y registre evidencia.
- Integrarlo en el preflight de `apply`.

### Criterio de aceptación

- `apply` falla si no existe evidencia de baseline/worktree cuando la regla lo exige.

---

## Roadmap de mejoras

### Corto plazo (1–2 semanas)

| Acción | Hallazgo | Owner sugerido |
|---|---|---|
| Actualizar `pytest` y añadir `pip-audit` a CI | F-03, F-06 | DevOps |
| Completar DoR/DoD reales | F-02 | Product + maintainers |
| Cabeceras de seguridad y advertencia de `--host` | F-05 | Backend/UI |
| Lockfile del ejemplo Node | F-13 | DevOps |

### Medio plazo (1–2 meses)

| Acción | Hallazgo | Owner sugerido |
|---|---|---|
| Pin de Actions por SHA | F-04 | DevOps/Security |
| JSON Schema + tests de contrato | F-07 | Arquitectura |
| Cobertura Python en CI | F-09 | QA |
| Backups pre-apply y retención | F-08 | DevOps |
| Wrapper de worktree/baseline | F-15 | Tooling |

### Largo plazo (trimestre)

| Acción | Hallazgo | Owner sugerido |
|---|---|---|
| Verificación de comportamiento de skills críticas | F-01 | Arquitectura + QA |
| Caché/índice incremental de UI | F-10, F-11 | UI |
| Accesibilidad automatizada | F-12 | Frontend/QA |
| Replicación externa de backups y DR probado | F-08 | DevOps |
| Preflight de frescura del discovery | F-14 | Tooling |

## Posibles optimizaciones de rendimiento

1. **Caché de resumen** por `mtime` de `.quinoto-spec/` para evitar relecturas completas.
2. **Índice BM25 incremental** en Mimir en lugar de reconstrucción total.
3. **Carga diferida de assets** ya aplicada a Mermaid; extender a otras vistas pesadas.
4. **Paralelizar suites** de test independientes (con cuidado por estado compartido en fixtures).

## Checklist de seguimiento

- [ ] F-01 — Inventario de garantía por skill y checks ejecutables en reglas BLOQUEANTES
- [ ] F-02 — DoR/DoD completados y gate de producto verde
- [ ] F-03 — `pip-audit` limpio en ejemplo FastAPI
- [ ] F-04 — Actions fijadas por SHA
- [ ] F-05 — Cabeceras de seguridad + advertencia remota
- [ ] F-06 — Job `dependency-audit` en CI
- [ ] F-07 — JSON Schema versionado y testeado
- [ ] F-08 — Backups pre-apply + retención + verificación
- [ ] F-09 — Cobertura Python medida en CI
- [ ] F-10 — Caché de resumen medida
- [ ] F-11 — Sin estado mutable compartido por request
- [ ] F-12 — Test de accesibilidad
- [ ] F-13 — Lockfile Node versionado
- [ ] F-14 — Advertencia de discovery obsoleto
- [ ] F-15 — Wrapper de worktree/baseline

## Resultado de `validate-all.sh --strict`

Ejecutado durante este discovery el 2026-12-05 (`/tmp/qs-validate.log`):

| Etapa | Resultado |
|---|---|
| Suite de tests | **32/32 suites pasaron**, 0 fallos |
| Governance Gate / Artifact Contract | `passed: true`, modo `strict`, perfil `package`, 0 errores |
| Link Validation (internal) | 111 links verificados, 0 roto |
| Version Consistency | OK (`.version`, `manifest.json`, `install.sh`, plugin) |
| Structure Validation | OK |
| Skill/Workflow Drift | OK |
| README Parity ES/EN | OK |
| Documentation Commands | OK (todos los comandos citados existen) |
| Jormungandr (DAG) | Acíclico (10 nodos) |
| **Resultado final** | **0 errores, 0 warnings — All validations passed** |

Conclusión: el estado del repositorio es verde en el gate estricto. Los hallazgos de este documento son deuda de diseño/seguridad/observabilidad, no fallos activos de la suite.

## 🔗 Referencias

- `manifest.json` — limitaciones conocidas declaradas
- `agent-dist/skills/quinotospec-rules-enforce/rules_enforce.py`
- `tests/run-all-tests.sh`
- `.github/workflows/`
- `examples/python-fastapi/requirements.txt`
- `docs/IMPROVEMENTS-BACKLOG.md`
