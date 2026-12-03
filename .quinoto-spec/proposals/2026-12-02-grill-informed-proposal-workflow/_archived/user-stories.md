# User Stories (Grill-Informed Proposal Workflow)

**Proposal ID:** 2026-12-02-grill-informed-proposal-workflow
**Prefijo:** GRIL-c9f2
**Estado:** completed

| ID | User Story | Criterios de Aceptación | Prioridad | Estimación | Servicio |
|---|---|---|---|---|---|
| US-GRIL-c9f2-001 | Como **usuario que define una iniciativa**, quiero que `create-proposal` investigue los hechos y me consulte las decisiones importantes de a una con una recomendación razonada, para confirmar el alcance antes de que se escriban artefactos. | - [ ] El agente investiga en repo/docs los hechos que puede responder sin el usuario.<br>- [ ] Cada turno pide una sola decisión relevante, incluye recomendación y motivo, y sus respuestas actualizan las preguntas dependientes.<br>- [ ] El agente presenta decisiones, supuestos y no-objetivos y espera mi confirmación explícita antes de escribir la propuesta o delta-specs.<br>- [ ] Preguntas que requieran prototipo/medición se convierten en un experimento o bloqueo, no en conjeturas. | P1 | M | proposal-workflow |
| US-GRIL-c9f2-002 | Como **participante de Party Mode**, quiero que el panel convierta el debate y sus desacuerdos en decisiones abiertas para mí, sin decidir en mi nombre, para llevar una recomendación trazable a la propuesta sin preguntas repetidas. | - [ ] El resumen distingue hechos con fuente, decisiones del usuario, supuestos y disensos.<br>- [ ] Tras el debate, Party Mode pregunta de a una solo por decisiones importantes pendientes y ofrece recomendación con motivo.<br>- [ ] `--no-grill` omite esa fase y `--yes` no la usa para saltarse decisiones o confirmación final.<br>- [ ] `create-proposal --party` reutiliza las decisiones confirmadas sin volver a preguntarlas. | P1 | M | party-mode |
