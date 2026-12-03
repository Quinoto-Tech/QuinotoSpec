#!/bin/bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
CREATE_PROPOSAL="$PROJECT_ROOT/agent-dist/skills/quinotospec-create-proposal/SKILL.md"
PARTY_MODE="$PROJECT_ROOT/agent-dist/skills/quinotospec-party-mode/SKILL.md"
TEST_RUNNER="$SCRIPT_DIR/run-all-tests.sh"

ERRORS=0

assert_contains() {
    local file="$1"
    local text="$2"
    local description="$3"

    if grep -Fqi -- "$text" "$file"; then
        echo "✅ $description"
    else
        echo "❌ $description"
        ERRORS=$((ERRORS + 1))
    fi
}

echo "Test: Alineación conversacional en Create Proposal y Party Mode"

assert_contains "$CREATE_PROPOSAL" "Alineación de Decisiones" "create-proposal define una fase de alineación"
assert_contains "$CREATE_PROPOSAL" "una decisión por turno" "create-proposal pregunta de a una"
assert_contains "$CREATE_PROPOSAL" "hechos consultables" "create-proposal investiga hechos antes de preguntar"
assert_contains "$CREATE_PROPOSAL" "recomendación razonada" "create-proposal ofrece recomendación y motivo"
assert_contains "$CREATE_PROPOSAL" "confirmación explícita" "create-proposal exige confirmación antes de escribir"
assert_contains "$CREATE_PROPOSAL" "supuestos" "create-proposal registra supuestos"
assert_contains "$CREATE_PROPOSAL" "no-objetivos" "create-proposal registra no-objetivos"
assert_contains "$CREATE_PROPOSAL" "no repitas decisiones" "Party Mode transfiere el ledger sin repetir decisiones"
assert_contains "$CREATE_PROPOSAL" "Sin confirmación explícita, no escribas propuesta" "create-proposal bloquea escritura sin consentimiento"
assert_contains "$CREATE_PROPOSAL" "no se escribe hasta pasar la confirmación final" "el análisis de Party Mode se persiste después de confirmar"
assert_contains "$CREATE_PROPOSAL" "la alineación de esta skill sigue vigente" "el atajo de Party Mode no omite la alineación de la propuesta"

assert_contains "$PARTY_MODE" "Alineación de Decisiones" "party-mode define una fase de alineación"
assert_contains "$PARTY_MODE" "una decisión por turno" "party-mode pregunta de a una"
assert_contains "$PARTY_MODE" "recomendación razonada" "party-mode recomienda con motivo"
assert_contains "$PARTY_MODE" "hechos" "party-mode distingue hechos de decisiones"
assert_contains "$PARTY_MODE" "--no-grill" "party-mode permite omitir la entrevista"
assert_contains "$PARTY_MODE" "--yes" "party-mode limita el alcance de --yes"
assert_contains "$PARTY_MODE" "decisiones humanas" "--yes no responde decisiones por el usuario"
assert_contains "$PARTY_MODE" "sin decisiones importantes pendientes" "party-mode omite la fase cuando no hace falta"
assert_contains "$PARTY_MODE" "el consenso de agentes no decide por el usuario" "el panel no sustituye la autoridad del usuario"
assert_contains "$TEST_RUNNER" "test-grill-alignment.sh" "la suite está registrada en run-all-tests.sh"

if [ "$ERRORS" -gt 0 ]; then
    echo "Resultado: $ERRORS errores"
    exit 1
fi

echo "Resultado: todas las reglas de alineación están presentes"
