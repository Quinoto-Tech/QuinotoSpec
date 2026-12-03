# Plan de Tareas (Grill-Informed Proposal Workflow)

**Proposal ID:** 2026-12-02-grill-informed-proposal-workflow
**Prefijo:** GRIL-c9f2
**Estado:** completed

| ID | Tipo | Título | Descripción | Historia Relacionada | Servicio | Archivos a Modificar | Estimación | Prioridad | Dependencias | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| TSK-GRIL-c9f2-001 | Test | Crear regresión de alineación conversacional | Añadir una suite shell que falle si create-proposal/party-mode omiten investigación de hechos, pregunta secuencial con recomendación o confirmación antes de escribir. Ejecutarla directamente para observar RED. | US-GRIL-c9f2-001 | package-tests | `tests/test-grill-alignment.sh` | S | P1 | — | [x] |
| TSK-GRIL-c9f2-002 | Config | Integrar entrevista previa en Create Proposal | Actualizar la skill canónica para investigar hechos, preguntar decisiones de a una, actualizar dependencias, registrar supuestos y esperar confirmación explícita antes de crear archivos; preservar los gates actuales. | US-GRIL-c9f2-001 | proposal-workflow | `agent-dist/skills/quinotospec-create-proposal/SKILL.md` | M | P1 | TSK-GRIL-c9f2-001 | [x] |
| TSK-GRIL-c9f2-003 | Config | Integrar alineación adaptativa en Party Mode | Actualizar la skill para distinguir hechos/decisiones/supuestos, conservar el disenso, preguntar solo decisiones importantes, incluir `--no-grill` y evitar que `--yes` saltee decisiones humanas; transferir el ledger a Create Proposal. | US-GRIL-c9f2-002 | party-mode | `agent-dist/skills/quinotospec-party-mode/SKILL.md` | M | P1 | TSK-GRIL-c9f2-001 | [x] |
| TSK-GRIL-c9f2-004 | Test | Registrar y validar la suite de regresión | Registrar la suite en `tests/run-all-tests.sh`, ejecutar tests focalizados y completos, validar contrato/specs y gates estrictos, inspeccionar el diff y añadir el changelog de Apply. | US-GRIL-c9f2-002 | package-tests | `tests/run-all-tests.sh`, `tests/test-grill-alignment.sh`, `.quinoto-spec/changelog/` | S | P1 | TSK-GRIL-c9f2-002, TSK-GRIL-c9f2-003 | [x] |
