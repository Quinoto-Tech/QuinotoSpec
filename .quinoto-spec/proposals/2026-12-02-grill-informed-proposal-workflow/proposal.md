# Propuesta Técnica: Grill-Informed Proposal Workflow

**ID:** 2026-12-02-grill-informed-proposal-workflow
**Prefijo:** GRIL-c9f2
**Fecha de Creación:** 2026-12-02
**Estado:** ✅ Completada
**Prioridad:** P2
**Complejidad:** Alta
**Servicios Afectados:** proposal-workflow, party-mode, package-tests
**Party Mode:** — No ejecutado

**⚠️ Excepción DoR/DoD:** `.quinoto-spec/discovery/08-product-and-agreements.md` sigue siendo una plantilla sin completar. El usuario autorizó continuar como excepción documentada; la aprobación `GRIL-c9f2-PROPOSAL-OVERRIDE` fue registrada y validada. Esta excepción solo habilita la creación de esta propuesta; no reemplaza la aprobación registrada para Apply ni completa los acuerdos de producto.

**Conflictos Detectados:** Ningún solapamiento. `PWRE-9f2c` está en curso y afecta `review-workflow`/`ui`; `VPAT-k4m7` y `SKDP-m2q8` están completadas. Esta propuesta afecta `create-proposal`, `party-mode` y pruebas, sin archivos compartidos con la propuesta activa.

---

## Resumen Ejecutivo

Las skills `quinotospec-create-proposal` y `quinotospec-party-mode` generan análisis y documentos, pero no tienen un mecanismo consistente para descubrir decisiones de producto aún abiertas antes de redactar o sintetizar. El agente puede rellenar vacíos con supuestos, preguntar por hechos que ya están en el repo o presentar varias decisiones dependientes a la vez.

Esta propuesta incorpora una alineación conversacional inspirada en los principios de `grilling` de Matt Pocock, adaptada al flujo y los gates de QuinotoSpec: investigar hechos primero, preguntar al usuario solo por decisiones reales, avanzar de a una pregunta siguiendo sus dependencias, ofrecer una recomendación razonada y requerir confirmación explícita del entendimiento antes de escribir artefactos. En `party-mode`, el debate conserva el disenso y termina en esa alineación solo si quedan decisiones importantes abiertas; `--no-grill` permite mantener una sesión puramente exploratoria.

La conversación no reemplaza Discovery, contrato, acuerdos de producto, aprobaciones, specs, changelog ni la trazabilidad de propuesta → historias → tareas.

## Problema Actual

- `create-proposal` lee Discovery y conflictos, pero no define cómo cerrar decisiones de alcance o comportamiento desconocidas por el repo.
- La propuesta puede escribirse antes de que el usuario valide el conjunto de decisiones asumidas.
- `party-mode` sintetiza consenso, disenso y recomendaciones, pero no diferencia sistemáticamente hechos, decisiones del usuario y supuestos.
- Las preguntas dependientes pueden llegar antes de resolver sus decisiones padre; no hay una recomendación con motivo para cada pregunta ni un handoff explícito de decisiones ya acordadas.
- Las reglas existentes de producto y aprobación deben seguir bloqueando cuando corresponda; una entrevista no debe convertirse en una vía para saltarlas.

## Alternativas Consideradas

| Alternativa | Pros | Contras | Veredicto |
|---|---|---|---|
| A. Mantener la generación actual y pedir revisión al final | Sin cambios en el flujo | Los supuestos incorrectos ya quedan embebidos en el documento; la revisión llega tarde | Descartada |
| B. Presentar un cuestionario completo al inicio | Una sola interacción extensa | Pregunta decisiones que dependen de otras, carga al usuario con hechos investigables y dificulta corregir ramificaciones | Descartada |
| C. Alineación adaptativa, secuencial y previa a la escritura (elegida) | Hechos investigados por el agente; preguntas enfocadas con recomendación; cada respuesta desbloquea la siguiente; confirmación antes de escribir | Puede alargar una sesión si el alcance es grande; necesita una salida clara para preguntas no resolubles por conversación | Elegida; responde al pedido del usuario y conserva los gates actuales |

## Solución Propuesta

Actualizar las dos skills canónicas en `agent-dist/skills/`:

1. `quinotospec-create-proposal` incorpora una fase de alineación antes de crear `proposal.md` o `delta-specs/`. Inspecciona primero el repo, separa hechos de decisiones y supuestos, pregunta de a una solo por decisiones que cambian el diseño, da una recomendación con su motivo y recorre las dependencias de la decisión. Al terminar presenta un ledger compacto de decisiones, supuestos, no-objetivos y preguntas bloqueadas; solo escribe tras confirmación explícita del usuario.
2. `quinotospec-party-mode` conserva la discusión multi-perspectiva y añade alineación adaptativa tras el debate: agentes pueden proponer y desafiar alternativas, pero las decisiones pertenecen al usuario. Pregunta de a una únicamente si quedan decisiones importantes; si no quedan, informa que la fase se omitió. `--no-grill` conserva el uso exploratorio. `--yes` no puede suprimir respuestas o confirmaciones de decisiones humanas.
3. La integración `create-proposal --party` reutiliza el ledger de Party Mode y no vuelve a interrogar sobre decisiones ya resueltas.
4. Una pregunta que dependa de un hecho consultable se responde investigando el repo/documentación, no preguntando al usuario. Si requiere prototipo, medición o evidencia externa, se registra como bloqueada y se propone ese experimento en vez de prolongar la entrevista con conjeturas.
5. Se agrega una suite shell de regresión para exigir estas reglas en ambas skills y se registra en `tests/run-all-tests.sh`.

No se copiará texto extenso de la skill externa. Se adaptan los conceptos de árbol de decisiones, separación hechos/decisiones, recomendación razonada y confirmación de entendimiento, con referencia a la fuente.

## Beneficios

- Menos retrabajo por supuestos de alcance no confirmados.
- Preguntas más cortas y oportunas, ajustadas a las respuestas previas.
- Mejor uso del contexto ya disponible en Discovery, specs, propuestas y archivos del repo.
- Debate multi-agente con desacuerdo productivo sin transferir al panel la autoridad de decisión del usuario.
- Ledger reutilizable para mantener la propuesta y `party-analysis.md` coherentes.

## Alineación con Producto y Acuerdos

- **Visión de Producto:** mejora la calidad del flujo Proposal First y su trazabilidad.
- **KPIs Impactados:** no hay KPIs definidos en el Discovery; se medirá la aceptación mediante la suite de regresión y revisión del ledger, sin inventar métricas de producto.
- **DoR:** el archivo `08-product-and-agreements.md` no está completo. Se documenta la excepción puntual, con aprobación estructurada; la excepción no modifica el archivo ni autoriza excepciones futuras.
- **DoD:** se conserva el gate bloqueante vigente. La verificación de este cambio se limita a criterios técnicos verificables y a la suite del paquete.

## Arquitectura y Diseño Técnico

Las skills son instrucciones Markdown prompt-only; no hay API, base de datos ni servicio nuevo. El estado conversacional vive en el contexto de la sesión hasta la confirmación. Los artefactos persistentes se escriben solo después de esa confirmación y en las ubicaciones canónicas existentes.

```mermaid
sequenceDiagram
    autonumber
    actor Usuario
    participant Skill as "create-proposal / party-mode"
    participant Repo as "Discovery, specs, propuestas y código"
    participant Panel as "Agentes de Party Mode"
    participant Artefactos as ".quinoto-spec/"

    Usuario->>Skill: Describe la iniciativa
    Skill->>Repo: Inspecciona hechos y restricciones
    Repo-->>Skill: Evidencia, acuerdos y decisiones previas
    opt Party Mode solicitado
        Skill->>Panel: Debate alternativas y puntos ciegos
        Panel-->>Skill: Hechos citados, desacuerdos y recomendaciones
    end
    loop Mientras haya una decisión relevante abierta
        Skill->>Usuario: Una pregunta + recomendación + motivo
        Usuario-->>Skill: Acepta, corrige, responde o posterga
        Skill->>Skill: Actualiza ledger y dependencias
    end
    Skill->>Usuario: Resumen de decisiones, supuestos y no-objetivos
    Usuario-->>Skill: Confirmación explícita
    Skill->>Artefactos: Escribe propuesta y delta-specs
```

**Flujo:** leer gates y contexto → investigar hechos → debatir si corresponde → resolver decisiones pendientes → mostrar resumen final → esperar confirmación → crear artefactos → validar y registrar changelog.

## Especificación Técnica Detallada

### workflow
- **AGREGA**: alineación de decisiones y precondición de confirmación antes de escribir propuesta, más transferencia del ledger entre Party Mode y Create Proposal → ver `delta-specs/workflow/spec.md#added-requirements`.
- **MODIFICA**: ninguno.
- **ELIMINA**: ninguno.

## Riesgos y Mitigaciones

| Riesgo | Mitigación |
|---|---|
| Entrevista demasiado larga | Preguntar solo por decisiones que cambian la propuesta; recomputar dependencias tras cada respuesta y proponer dividir alcances grandes |
| Agente pregunta por hechos que puede inspeccionar | Regla explícita de investigación del repo y citas de evidencia |
| Supuesto o recomendación se confunde con decisión aprobada | Ledger tipado y confirmación final explícita |
| Party Mode repite preguntas de Create Proposal | Reutilizar decisiones confirmadas y no reabrirlas salvo contradicción nueva |
| `--yes` evita una decisión humana | Declarar que `--yes` solo cubre confirmaciones operativas, nunca la alineación ni el consentimiento final |
| Pregunta que requiere prototipo se debate indefinidamente | Marcarla como no resoluble por conversación y proponer spike/prototipo/medición |

## Plan de Implementación

1. Añadir una suite shell que describa el contrato de entrevista y observar su fallo contra las skills actuales.
2. Actualizar `create-proposal` con la fase de investigación, entrevista secuencial, ledger y confirmación pre-escritura.
3. Actualizar `party-mode` con alineación adaptativa, `--no-grill`, handoff del ledger y límites de `--yes`.
4. Ejecutar suite focalizada, suite completa y `scripts/validate-all.sh --strict`; revisar que comandos y skills sigan delegando correctamente.

## Criterios de Aceptación (DoD)

- [x] `create-proposal` indica investigar hechos antes de preguntar, hacer una pregunta por turno con recomendación razonada y recomputar dependencias después de cada respuesta.
- [x] La skill exige mostrar decisiones, supuestos y no-objetivos, y esperar confirmación explícita antes de escribir cualquier artefacto de propuesta.
- [x] `party-analysis.md` y `concepts_brief.md` también se mantienen en la sesión hasta esa confirmación; `--yes` no la reemplaza.
- [x] `party-mode` conserva disenso; distingue hechos/decisiones/supuestos y solo pregunta por decisiones relevantes pendientes.
- [x] `party-mode` documenta `--no-grill`; `--yes` no omite decisiones ni confirmación final.
- [x] `create-proposal --party` consume el ledger de Party Mode sin repetir decisiones confirmadas.
- [x] Las preguntas que necesitan prototipo/medición se detienen y quedan como experimento o bloqueo, no como conjetura conversacional.
- [x] Una suite focalizada comprueba el contrato de ambas skills y está registrada en `tests/run-all-tests.sh`.
- [x] `bash tests/run-all-tests.sh` y `bash scripts/validate-all.sh --strict` pasan; no hay drift, secretos ni archivos fuera del alcance.
- [x] La excepción DoR/DoD se documenta y valida; no altera el gate global ni autoriza otros Apply.

## Plan de Verificación

- **Automatizado:** `bash tests/test-grill-alignment.sh` valida las instrucciones clave y el registro en el runner; `bash tests/run-all-tests.sh` verifica regresiones.
- **Gate del paquete:** `bash scripts/validate-all.sh --strict`.
- **Contrato:** `python3 -B agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict`.
- **Aprobación:** validar `GRIL-c9f2-PROPOSAL-OVERRIDE` con `approval_validate.py`; antes de Apply, validar la aprobación de Apply específica.
- **Manual:** revisar que los dos textos distingan pregunta al usuario de investigación autónoma, y que la integración no duplique decisiones.
- **Criterio de éxito:** todos los checks estáticos requeridos existen y las suites/gates terminan con código 0.

## Impacto en el Sistema

- **Nuevos:** `tests/test-grill-alignment.sh`; `delta-specs/workflow/spec.md`; artefactos de propuesta, aprobación, historias, tareas y changelog.
- **Modificados:** `agent-dist/skills/quinotospec-create-proposal/SKILL.md`, `agent-dist/skills/quinotospec-party-mode/SKILL.md`, `tests/run-all-tests.sh`, `.quinoto-spec/prefix-registry.md`.
- **Sin impacto:** instalador, manifest, workflows stub, scripts Python, APIs, base de datos y dependencias externas.

## Roadmap Futuro (Opcional)

- Evaluar más adelante una primitiva reusable de alineación si otras skills necesitan entrevistas similares; fuera de este alcance no se crea una skill nueva.

## Conclusión

La propuesta vuelve explícitas las decisiones que hoy pueden quedar asumidas, aprovecha primero la evidencia local y deja al usuario la última palabra antes de persistir la propuesta. El cambio permanece en las dos skills solicitadas y su prueba de regresión.

**Aprobación Requerida:** Apply según el alcance confirmado por el usuario y el registro estructurado correspondiente.
**Estimación Total:** 2–3 horas.
**Prioridad:** P2.
**Fecha Límite Sugerida:** 2026-12-09.

## Referencias

- `mattpocock/skills`, `skills/productivity/grilling/SKILL.md` y `skills/productivity/grill-me/SKILL.md` — inspiración conceptual consultada el 2026-12-02; adaptada, no vendorizada.
