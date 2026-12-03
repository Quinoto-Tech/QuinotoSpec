---
name: quinotospec-create-proposal
description: crear una propuesta independiente
---

> **Fuente de verdad:** esta skill contiene el prompt canónico; el comando `/quinotospec.create-proposal` delega aquí por archivo.

# Skill: Create Proposal

Analiza exhaustivamente la información del Discovery (`.quinoto-spec/discovery/`), poniendo atención especial a `01-stack-profile.md` para adaptar la arquitectura y el código al stack del proyecto, y a `08-product-and-agreements.md` para alinear la propuesta con la visión de producto y los acuerdos de trabajo (DoR/DoD). También revisa otras propuestas existentes en `.quinoto-spec/proposals/` para asegurar consistencia global y **detectar posibles conflictos o solapamientos** de alcance (mismos archivos, dominios o flujos afectados); si detectas alguno, documéntalo al inicio de la propuesta bajo `**⚠️ Conflictos Detectados:**`.
El objetivo es generar una Propuesta Técnica específica para: "**{{PROPOSAL_DESCRIPTION}}**".

## Extension hooks

Consulta los hooks `before_proposal` y `after_proposal` con `extension_manager.py hooks --point <point> --json`. No ejecutes hooks con efectos de escritura durante la investigación: después de la confirmación explícita, ejecuta únicamente hooks `auto` con `--run --yes` y reporta su exit code; ejecuta los de `after_proposal` al cerrar la generación.

**Flags:**
- `--party [agents]`: Ejecuta Party Mode con los agentes especificados ANTES de generar la propuesta. El debate multi-agente enriquece la propuesta con perspectivas cruzadas. Si no se especifican agentes, se auto-seleccionan los mas relevantes segun el tema.
- `--party-output <path>`: Destino de la transcripción del Party Mode (default: `.quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/party-analysis.md`). El contenido se mantiene en la sesión y no se escribe hasta pasar la confirmación final.
- `--goldfish`: ejecuta el Shootdown multi-lente con subagentes aislados antes de redactar (opcional, desactivado por defecto).

**Interacción `--party` + `--goldfish`:** son complementarios. `--party` comparte contexto y busca consenso; `--goldfish` aísla contexto y busca puntos ciegos. Si se pasan ambos, ejecuta **primero `--party`** (enriquece la idea) y **después `--goldfish`** sobre el brief resultante (lo audita sin sesgo). No los ejecutes en paralelo ni dupliques la ronda: suma coste sin valor.

PROPOSAL_NAME: deriva un nombre a partir de PROPOSAL_DESCRIPTION. Debe estar en español o inglés técnico, en Title Case, descriptivo y conciso (ej. `Rewards Stabilization`, `Payment Timeout Fix`, `Refactor Auth Layer`).
PROPOSAL_SLUG: derivar de PROPOSAL_NAME en lowercase con palabras separadas por guión (ej. `rewards-stabilization`, `payment-timeout-fix`).
DATE_PREFIX: fecha actual en formato YYYY-MM-DD.
Tu objetivo es generar una Propuesta Técnica específica para este tema, INTEGRADA con el resto del sistema.

**Contrato de artefactos — OBLIGATORIO:**
Antes de generar archivos, ejecuta `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict`. El proposal debe incluir `**ID:**`, `**Prefijo:**`, `**Fecha de Creación:**`, `**Estado:**`, `**Prioridad:**`, `**Complejidad:**` y `**Servicios Afectados:**`. Si el validador devuelve un error, detén el workflow.

**Paso Previo — Validación de Acuerdos de Producto (BLOQUEANTE):**

1. Lee `.quinoto-spec/discovery/08-product-and-agreements.md`.
2. Si el archivo NO existe, contiene únicamente los títulos/placeholders originales, o está vacío de contenido sustantivo → **DETÉN LA EJECUCIÓN INMEDIATAMENTE**. No avances a los pasos siguientes ni generes ningún archivo.
3. Notifica al usuario exactamente:
   > "No puedo crear la propuesta porque no se han definido los Acuerdos de Producto (DoR/DoD) en `.quinoto-spec/discovery/08-product-and-agreements.md`. Por favor complétalo primero (o indícame explícitamente que quieres continuar sin ellos como excepción documentada)."
4. Solo continúa al Paso 0 si el archivo tiene Definition of Ready (DoR) y Definition of Done (DoD) definidas con contenido real, o si el usuario confirmó explícitamente un override tras la advertencia anterior (en ese caso, documentar la excepción en `proposal.md` bajo `**⚠️ Excepción DoR/DoD:**` con el motivo dado por el usuario).

**Paso Previo — Lectura dirigida del Discovery (OBLIGATORIA antes de redactar):**

El Discovery no se limita a stack y acuerdos: cada sección técnica de la propuesta tiene un archivo de origen. Lee estos archivos antes de escribir, no solo `01` y `08`:

| Sección de `proposal.md` | Fuente en `.quinoto-spec/discovery/` |
|---|---|
| Resumen Ejecutivo, Beneficios | `02-overview.md` (contexto, comandos, riesgos rápidos) |
| Arquitectura y Diseño Técnico (diagrama de secuencia) | `03-architecture.md` |
| Especificación Técnica Detallada, Impacto en el Sistema (endpoints y contratos) | `04-endpoints-and-openapi.md` |
| Impacto en el Sistema (modelos de datos, integraciones externas) | `05-data-and-services.md` |
| Riesgos y Mitigaciones, Plan de Verificación (CI, secretos, dependencias) | `06-devops-ci-security.md` |
| Riesgos y Mitigaciones, Roadmap Futuro (deuda técnica ya conocida) | `07-findings-and-recommendations.md` |

Reglas:
1. Si el archivo existe, cita sus hallazgos concretos (endpoint, tabla, pipeline) en la sección correspondiente. No parafrasees generalidades.
2. Si el archivo no existe o está vacío, declara el supuesto en esa sección; no inventes endpoints, tablas, pipelines ni integraciones que el discovery no documente.
3. La falta de `02`–`07` NO es bloqueante (solo `08` lo es por regla de producto): se registra como supuesto y la propuesta continúa.
4. Si existe `.quinoto-spec/specs/{{dominio}}/spec.md`, léelo junto con `04` y `05` para habilitar `MODIFIED`/`REMOVED` en los delta-specs (ver Paso Adicional). Revisa si la propuesta altera, elimina o renombra requirements vigentes; si lo hace, documéntalo explícitamente en los delta-specs correspondientes.
5. Si la propuesta contradice un spec vigente y no incluye el delta correspondiente, detén la generación y solicita al usuario decidir: ajustar la propuesta al spec vigente o registrar el cambio como MODIFIED/REMOVED en los delta-specs.

**Paso Previo (opcional) — Gate de Mimir (evitar duplicar decisiones):**

Si existe `.quinoto-spec/mimir/index.json` (generado por `quinotospec-mimir`), ejecuta:
```bash
python3 agent-dist/skills/quinotospec-mimir/search.py --root . "{{PROPOSAL_DESCRIPTION}}" --cite
```
Si el resultado top1 tiene `score > 2.5` y cita una decisión previa (`proposal.md` o `delta-specs/`) potencialmente contradictoria o redundante con `{{PROPOSAL_DESCRIPTION}}`, advierte al usuario antes de continuar:
> "⚠️ Decisión similar encontrada: {{PREFIX}} — {{cita textual}} ({{file:line}}). ¿Querés continuar con una propuesta nueva o preferís un MODIFIED sobre la decisión existente?"

No es bloqueante — si no hay índice (`--check` falla o el archivo no existe), continúa sin advertencia. El usuario puede confirmar que la propuesta nueva es intencional y seguir adelante.

**Paso Previo (opcional, solo si `--goldfish`) — Shootdown multi-lente (Elephant-Goldfish):**

Si no se pasó `--goldfish`, omite este paso. Si se pasó, intenta **derribar la idea** con lentes fijos (subagentes aislados o `@quinotospec.party-mode`):

| Lente | Pregunta |
|-------|----------|
| Simplicidad / YAGNI | ¿Existe una solución más pequeña que resuelva el 80%? |
| Reuso | ¿Ya hay infraestructura o skills que cubren esto? |
| Escalabilidad | ¿Qué pasa con 10× volumen o 10× repos? |
| Fallos | ¿Cuál es el modo de fallo más probable y cómo se detecta? |
| Seguridad | ¿Qué superficie nueva expone? |
| Coste operativo | ¿Quién lo mantiene, cuánto cuesta por ejecución? |
| Reversibilidad | ¿Se puede deshacer sin migración dolorosa? |

Salida: un brief en la sesión con hipótesis y veredicto (GO / PIVOT / KILL). No escribas `concepts_brief.md` ni otros archivos antes de la confirmación final. Si el veredicto es KILL, detén la generación y presenta el análisis sin crear la propuesta. Al ser opcional, no afecta el flujo si no se pasa `--goldfish`.

**Paso 0 — Party Mode (opcional, solo si `--party`):**

Si el usuario paso el flag `--party`, ejecuta Party Mode ANTES de generar la propuesta:

1. **Resolver agentes:**
   - Si `--party` incluye lista de agentes (ej. `--party architect,security-auditor`), usar esos.
   - Si `--party` se paso sin agentes, auto-seleccionar 2-4 agentes basado en `PROPOSAL_DESCRIPTION`:
     - Propuestas de arquitectura → architect, devops-engineer, performance-optimizer
     - Propuestas de seguridad → security-auditor, architect, devops-engineer
     - Propuestas de refactor → refactor-specialist, test-writer, code-reviewer
     - Propuestas de features → architect, test-writer, security-auditor
     - Sin clasificar → architect, security-auditor, test-writer (default)

2. **Ejecutar Party Mode:**
   ```
    @quinotospec.party-mode "{{PROPOSAL_DESCRIPTION}}" \
      --agents {{AGENT_LIST}} \
      --rounds 2
    ```
    - Ronda 1: Cada agente analiza el problema y propone enfoque
    - Ronda 2: Debate — los agentes reaccionan, desafian y refinan
    - En esta invocación anidada, Party Mode mantiene el análisis en la sesión y no solicita ni escribe el archivo de salida todavía. Create Proposal persistirá `party-analysis.md` (o `--party-output`) solo después de la confirmación final.

3. **Extraer conclusiones del party:**
   - Puntos de consenso (todos coincidieron)
   - Puntos de disenso (friccion productiva)
   - Recomendaciones accionables
   - Riesgos identificados desde cada especialidad
   - Un **ledger de decisiones** con hechos respaldados por fuentes, decisiones ya confirmadas por el usuario, supuestos explícitos y decisiones que siguen abiertas
   - El consenso de los agentes es una recomendación, nunca reemplaza una decisión del usuario

4. **Usar en la propuesta:**
   - Las conclusiones del party alimentan directamente las secciones de la propuesta:
     - `Resumen Ejecutivo` ← vision consensuada
     - `Alternativas Consideradas` ← enfoques debatidos en el party
     - `Riesgos y Mitigaciones` ← riesgos identificados por cada agente
     - `Plan de Verificación` ← criterios de exito sugeridos por test-writer y security-auditor
     - Las decisiones confirmadas por el usuario ← secciones correspondientes; conserva sus motivos y límites
   - Reutiliza el ledger durante la alineación de Create Proposal. **No repitas decisiones confirmadas** salvo que aparezca evidencia contradictoria nueva; en ese caso explica el conflicto y pregunta si corresponde reabrirlas.
   - Incluir seccion `Party Mode Analysis` en proposal.md con:
     ```markdown
     ## Party Mode Analysis
     
     > Esta propuesta fue debatida por un consejo de agentes especializados antes de ser redactada.
     > Ver transcripcion completa en `party-analysis.md`.
     
     ### Agentes Participantes
     {{AGENT_LIST}}
     
     ### Consenso
     {{CONSENSUS_POINTS}}
     
     ### Disenso Productivo
      {{DISSENSUS_POINTS}}
      ```

## Alineación de Decisiones (Grill) — OBLIGATORIA antes de escribir

Después de completar las comprobaciones de contexto, Mimir, specs, conflictos y cualquier debate `--party`/`--goldfish`, alinea con el usuario todas las decisiones importantes que aún puedan cambiar el alcance o la solución. Esta fase solo cambia cómo se recogen requisitos; **no sustituye** los gates de contrato, DoR/DoD, aprobación humana, specs, prefijos, conflictos ni changelog.

### Investiga hechos; pregunta decisiones

1. **Hechos consultables: son responsabilidad del agente.** Busca en el Discovery, specs vigentes, propuestas activas, código, tests, configuración y documentación accesible. Cita la fuente concreta cuando sea útil. No preguntes al usuario algo que puedas comprobar en el repo.
2. **Decisiones: son responsabilidad del usuario.** Distingue decisiones de producto/alcance de hechos, recomendaciones del agente y supuestos. No presentes una inferencia como si el usuario la hubiera aprobado.
3. Antes de empezar, arma internamente un árbol de decisiones: identifica qué opción define el rumbo y qué preguntas dependen de ella. No preguntes una decisión hija mientras su requisito padre siga abierto.
4. Pregunta **una decisión por turno**. Espera la respuesta, actualiza el árbol con lo aprendido y recién entonces formula la siguiente pregunta. No envíes una lista/cuestionario de decisiones dependientes.
5. Pregunta solo cuando las respuestas posibles puedan cambiar la propuesta, sus criterios de aceptación o el plan de implementación. Si todas las respuestas llevan a la misma solución, declara el supuesto en el ledger en vez de pedir una respuesta ceremonial.

### Formato de cada decisión

```text
❓ **Decisión — {{TÍTULO}}:** {{pregunta concreta y por qué cambia la propuesta}}

Opciones: {{2–4 alternativas reales, incluyendo una respuesta libre o “no lo sé”}}
➡️ **Recomendación:** {{opción recomendada}} — {{motivo y trade-off principal}}.
```

- Formula la pregunta para que “sí” acepte la recomendación, pero permite al usuario elegir otra opción, dar una respuesta propia o posponerla.
- Cada pregunta lleva una **recomendación razonada** con su motivo y trade-off; debe sostenerse por evidencia/producto y no elegirse solo porque coincide con una sugerencia previa del usuario.
- Si el usuario pospone o no sabe, marca la decisión como **abierta** o el supuesto como **provisional**; nunca la cierres en silencio.

### Límite y cierre

- Si una pregunta necesita inspección adicional del repo, documentación o una herramienta disponible, haz esa investigación antes de preguntar.
- Si la respuesta depende de una experiencia visual, prototipo, benchmark o evidencia que no existe, detén esa rama: registra qué falta y recomienda un spike/experimento. No prolongues la conversación adivinando.
- Si el alcance abre varias iniciativas que no caben en una propuesta coherente, recomienda dividirlo y pregunta cuál abordar primero.
- Si `--party` ya obtuvo una decisión confirmada, reutilízala; no vuelvas a preguntar. Si se ejecutó Party Mode con `--no-grill`, la alineación de esta skill sigue vigente para las decisiones necesarias para una propuesta.
- `--yes` y la selección de agentes no autorizan decisiones de producto ni sustituyen la confirmación final.
- Antes de crear el directorio, reservar/escribir el prefijo, ejecutar hooks con efectos de escritura o generar cualquier artefacto (incluidos `party-analysis.md` y `concepts_brief.md`), muestra un resumen breve con:
  - decisiones tomadas y su motivo;
  - recomendaciones aceptadas o rechazadas;
  - supuestos/provisionales;
  - no-objetivos;
  - hechos pendientes o experimentos requeridos;
  - impacto en alcance y criterios de aceptación.
- Pregunta: **“¿Confirmas este entendimiento para que escriba la propuesta y sus delta-specs?”**. Espera una confirmación explícita. Si hay correcciones, actualiza el resumen y vuelve a pedir confirmación.
- Sin confirmación explícita, no escribas propuesta, delta-specs, registro de prefijos ni changelog. Los hooks `before_proposal` pueden consultarse durante la investigación, pero los hooks `auto` con `--run --yes` se ejecutan después de la confirmación y sus efectos/rutas se reportan.
- Solo después de la confirmación ejecuta hooks `auto` autorizados, escribe el prefijo y los artefactos, y persiste el análisis `--party`/`--goldfish` en sus destinos.
- Si no quedan decisiones importantes abiertas, informa que la entrevista se omitió por no ser necesaria y presenta igualmente el resumen para confirmar antes de escribir.

Debes crear una carpeta `.quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/` y generar dentro de ella el archivo `proposal.md` con el siguiente formato esperado:

1. **proposal.md**:
    - **Título**: `# Propuesta Técnica: {{PROPOSAL_NAME}}`
     - **Metadatos iniciales (en este orden)**:
         - `**ID:** {{DATE_PREFIX}}-{{PROPOSAL_SLUG}}`
         - `**Prefijo:** {{PREFIX}}`
         - `**Fecha de Creación:** YYYY-MM-DD`
         - `**Estado:** 🟡 Propuesta`
         - `**Prioridad:** P1 | P2 | P3`
         - `**Complejidad:** Baja | Media | Alta`
         - `**Servicios Afectados:** [lista de servicios/sub-proyectos impactados, separados por comas. Ej: auth-service, user-service, gateway]`
         - `**Party Mode:** — No ejecutado`
    - **Separador**: `---`
    - **Party Mode Analysis** (SOLO si `--party`): Transcripcion resumida del consejo de agentes — consenso, disenso, recomendaciones. Ver seccion `Party Mode Analysis` arriba para formato.
    - **Resumen Ejecutivo**: Contexto, objetivo y valor. Si hubo Party Mode, incorporar la vision consensuada del consejo.
    - **Problema Actual**: Lista concreta de fricciones actuales.
    - **Alternativas Consideradas**: Tabla con al menos 2 alternativas evaluadas, sus pros/contras y el motivo por el que se descartaron.
    - **Solución Propuesta**: Descripción clara de la iniciativa y por qué es la opción elegida.
    - **Beneficios**: Impacto en tiempo, calidad, UX/DX o negocio.
    - **Alineación con Producto y Acuerdos**:
        - Visión de Producto.
        - KPIs Impactados.
        - Cumplimiento de DoR con checklist.
    - **Arquitectura y Diseño Técnico**:
        - **Diagrama de secuencia obligatorio en Mermaid** (`sequenceDiagram`) mostrando el flujo principal de la funcionalidad propuesta (actores, servicios, base de datos e integraciones externas involucradas).
        - Estructura/variables principales.
        - Flujo de ejecución paso a paso.
    - **Especificación Técnica Detallada**:
        - Resumen ejecutivo de cambios por dominio (ver abajo). NO incluye especificaciones completas — los detalles viven en `delta-specs/`.
        - Por cada dominio afectado, incluir un bloque:
          ```
          ### {{dominio}}
          - **AGREGA**: {{resumen de nuevos requerimientos}} → ver `delta-specs/{{dominio}}/spec.md#added-requirements`
          - **MODIFICA**: {{resumen de cambios}} → ver `delta-specs/{{dominio}}/spec.md#modified-requirements`
          - **ELIMINA**: {{resumen de eliminaciones}} → ver `delta-specs/{{dominio}}/spec.md#removed-requirements`
          ```
    - **Riesgos y Mitigaciones**:
        - Tabla de riesgos + estrategias de mitigación.
    - **Plan de Implementación**:
        - Fases con tiempos estimados.
    - **Criterios de Aceptación (DoD)**:
        - Checklist por implementación, testing y documentación.
    - **Plan de Verificación**:
        - Tests manuales: pasos detallados y resultados esperados.
        - Tests automatizados sugeridos: tipo (unit/integration/e2e), qué cubrir y comando de ejecución.
        - Criterio de éxito medible vinculado al KPI impactado (ej. "Reducción del tiempo de respuesta de X a Y ms").
    - **Impacto en el Sistema**:
        - Archivos nuevos/modificados.
        - Dependencias y tooling requerido.
    - **Roadmap Futuro (Opcional)**:
        - Mejoras potenciales.
    - **Conclusión**:
        - Síntesis y próximos pasos.
        - `**Aprobación Requerida**`, `**Estimación Total**`, `**Prioridad**`, `**Fecha Límite Sugerida**`.

**Instrucciones de Ejecución:**
- Crea los directorios necesarios.
- Escribe en español técnico.
- Genera el archivo `proposal.md` y los archivos `delta-specs/` correspondientes. No generes historias ni tareas.
- **Nota:** El artefacto `design.md` es opcional. Si la propuesta requiere decisiones arquitectónicas complejas, genera también `design.md` en la carpeta de la propuesta.

**Paso Adicional — Generar Delta Specs:**

Despues de generar `proposal.md`, crea los archivos de especificacion delta en formato ADDED/MODIFIED/REMOVED/RENAMED:

1. **Identificar dominios/servicios afectados** desde `**Servicios Afectados:**` en proposal.md.
2. **Por cada dominio afectado:**
   - Crea el directorio `.quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/delta-specs/{{dominio}}/`
   - Crea el archivo `spec.md` usando el template `delta-spec-template.md`.
   - Lee `.quinoto-spec/specs/{{dominio}}/spec.md` si existe (para contexto de requerimientos actuales).
3. **Llenar el delta spec:**
   - **ADDED Requirements**: Nuevas capacidades que esta propuesta introduce. Una por cada funcionalidad nueva identificada en la propuesta.
   - **MODIFIED Requirements**: Solo si `specs/{{dominio}}/spec.md` existe, identificar requerimientos existentes que cambian. Incluir `Was:` (texto anterior) y `Reason:` (motivo).
   - **REMOVED Requirements**: Solo si `specs/{{dominio}}/spec.md` existe, identificar requerimientos a eliminar. Incluir `Reason:` y `Migration:` (como manejar la eliminacion).
   - **RENAMED Requirements**: Solo si `specs/{{dominio}}/spec.md` existe e identificas renombres necesarios.
4. Si `.quinoto-spec/specs/` no existe o esta vacio, solo usa ADDED — no hay base para MODIFIED/REMOVED/RENAMED.
5. Si un dominio no tiene cambios, no crear archivo spec para ese dominio.
6. **Resumen en proposal.md**: La seccion `Especificacion Tecnica Detallada` de proposal.md debe contener un resumen ejecutivo con referencias a los delta-specs, NO la especificacion completa.

**Gestion de Prefijos (CRITICO):**
1. Lee el archivo `.quinoto-spec/prefix-registry.md` si existe.
2. Determina un prefijo que combine un mnemonico de 4 letras + un sufijo unico de 4 caracteres alfanumericos (ej. `AUTH-a1b2`, `REWA-c3d4`, `PAYF-x9y0`).
   - El mnemonico debe representar la propuesta (ej. `REWA` para Rewards).
   - El sufijo garantiza la idempotencia y evita colisiones en entornos multi-usuario.
3. **Validacion en Tiempo Real**: Antes de registrar el prefijo:
   - Verifica que no exista ya en `prefix-registry.md` (ni el mnemonico completo ni el prefijo completo)
   - Si el mnemonico existe con diferente sufijo, sugiere reutilizarlo: "El mnemonico AUTH ya existe como AUTH-a1b2. ¿Reutilizar AUTH-{nuevo}?"
   - Si el prefijo completo existe, genera un nuevo sufijo automaticamente
4. Anade una nueva fila a la tabla en `.quinoto-spec/prefix-registry.md`: `| {{PREFIX}} | {{PROPOSAL_NAME}} | {{DATE}} |`.
5. En el `proposal.md` generado, incluye una linea al inicio (despues del titulo) que diga: `**Prefijo:** {{PREFIX}}`.

**Deteccion de Conflictos con Propuestas Existentes:**
Antes de finalizar la propuesta, ejecuta un check de conflictos:
1. Lee todas las propuestas activas en `.quinoto-spec/proposals/*/proposal.md`
2. Compara "Servicios Afectados" con los de propuestas activas
3. Compara archivos mencionados en "Archivos Afectados"
4. Si detectas solapamiento:
   - Documentalo bajo `**Conflictos Detectados:**` al inicio de la propuesta
   - Sugiere al usuario: "Esta propuesta solapa con {propuesta_existente} en {area}. ¿Continuar o ajustar alcance?"
5. Si no hay conflictos, indica: `**Conflictos Detectados:** Ninguno`

**Instrucción Final OBLIGATORIA (Changelog):**
Una vez completada, DEBES ejecutar la skill `quinotospec-update-changelog`.
- **Título de la Acción**: Proposal Generated: {{PROPOSAL_NAME}}{{#if PARTY}} (Party Mode: {{AGENT_COUNT}} agentes){{/if}}
- **Resumen**: Se generó la propuesta base '{{PROPOSAL_NAME}}' en .quinoto-spec/proposals/{{DATE_PREFIX}}-{{PROPOSAL_SLUG}}/. {{#if PARTY}}Precedida por Party Mode con {{AGENT_COUNT}} agentes — ver party-analysis.md.{{/if}}`
