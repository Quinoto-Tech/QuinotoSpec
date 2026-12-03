---
date: 2026-12-02
prefix: GRIL-c9f2
slug: apply-grill-alignment
type: change
---

## [2026-12-02] - Apply: Grill-Informed Proposal Workflow

### Resumen
- `create-proposal` ahora investiga hechos, pregunta una decisión por turno con recomendación razonada, actualiza dependencias y espera confirmación antes de escribir artefactos.
- `party-mode` incorpora alineación adaptativa, ledger de decisiones, `--no-grill` y límites para que `--yes` no saltee decisiones humanas; la integración evita repetir respuestas.
- Se agregó `tests/test-grill-alignment.sh` y se registró en `tests/run-all-tests.sh`.
- TDD: RED con 16 aserciones ausentes; GREEN con 21 aserciones aprobadas.
- Verificación: `bash tests/run-all-tests.sh` → 32/32 suites; `bash scripts/validate-all.sh --strict` → 0 errores, 0 warnings.
- Aprobaciones `GRIL-c9f2-PROPOSAL-OVERRIDE` y `GRIL-c9f2-APPLY` validadas. No se ejecutó un debate Party Mode; no se atribuyen conclusiones a agentes.

**Time Saved**: ~3h (IA: ~35 min vs Humano: ~3h)
