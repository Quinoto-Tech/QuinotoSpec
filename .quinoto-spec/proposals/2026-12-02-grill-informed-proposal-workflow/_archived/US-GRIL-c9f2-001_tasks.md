# Plan de Tareas (Grill-Informed Proposal Workflow — US-GRIL-c9f2-001)

**Proposal ID:** 2026-12-02-grill-informed-proposal-workflow
**User Story:** US-GRIL-c9f2-001
**Prefijo:** GRIL-c9f2
**Estado:** completed

| ID | Tipo | Título | Descripción | Historia Relacionada | Servicio | Archivos a Modificar | Estimación | Prioridad | Dependencias | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| TSK-GRIL-c9f2-001 | Test | Crear regresión de alineación conversacional | Añadir una suite shell que falle si create-proposal/party-mode omiten investigación de hechos, pregunta secuencial con recomendación o confirmación antes de escribir. Ejecutarla directamente para observar RED. | US-GRIL-c9f2-001 | package-tests | `tests/test-grill-alignment.sh` | S | P1 | — | [x] |
| TSK-GRIL-c9f2-002 | Config | Integrar entrevista previa en Create Proposal | Actualizar la skill canónica para investigar hechos, preguntar decisiones de a una, actualizar dependencias, registrar supuestos y esperar confirmación explícita antes de crear archivos; preservar los gates actuales. | US-GRIL-c9f2-001 | proposal-workflow | `agent-dist/skills/quinotospec-create-proposal/SKILL.md` | M | P1 | TSK-GRIL-c9f2-001 | [x] |
