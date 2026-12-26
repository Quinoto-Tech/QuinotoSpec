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

assert_contains "$CREATE_PROPOSAL" "Decision Alignment" "create-proposal define una fase de alineación"
assert_contains "$CREATE_PROPOSAL" "one decision per turn" "create-proposal pregunta de a una"
assert_contains "$CREATE_PROPOSAL" "Consultable facts" "create-proposal investiga hechos antes de preguntar"
assert_contains "$CREATE_PROPOSAL" "reasoned recommendation" "create-proposal ofrece recomendación y motivo"
assert_contains "$CREATE_PROPOSAL" "explicit confirmation" "create-proposal exige confirmación antes de escribir"
assert_contains "$CREATE_PROPOSAL" "assumptions" "create-proposal registra supuestos"
assert_contains "$CREATE_PROPOSAL" "non-goals" "create-proposal registra no-objetivos"
assert_contains "$CREATE_PROPOSAL" "repeat confirmed decisions" "Party Mode transfiere el ledger sin repetir decisiones"
assert_contains "$CREATE_PROPOSAL" "Without explicit confirmation, do not write proposal" "create-proposal bloquea escritura sin consentimiento"
assert_contains "$CREATE_PROPOSAL" "not written until final confirmation" "el análisis de Party Mode se persiste después de confirmar"
assert_contains "$CREATE_PROPOSAL" "the alignment in this skill remains in effect" "el atajo de Party Mode no omite la alineación de la propuesta"

assert_contains "$PARTY_MODE" "Decision Alignment" "party-mode define una fase de alineación"
assert_contains "$PARTY_MODE" "one decision per turn" "party-mode pregunta de a una"
assert_contains "$PARTY_MODE" "reasoned recommendation" "party-mode recomienda con motivo"
assert_contains "$PARTY_MODE" "facts" "party-mode distingue hechos de decisiones"
assert_contains "$PARTY_MODE" "--no-grill" "party-mode permite omitir la entrevista"
assert_contains "$PARTY_MODE" "--yes" "party-mode limita el alcance de --yes"
assert_contains "$PARTY_MODE" "human decisions" "--yes no responde decisiones por el usuario"
assert_contains "$PARTY_MODE" "no important pending decisions" "party-mode omite la fase cuando no hace falta"
assert_contains "$PARTY_MODE" "agent consensus" "el panel no sustituye la autoridad del usuario"
assert_contains "$TEST_RUNNER" "test-grill-alignment.sh" "la suite está registrada en run-all-tests.sh"

if [ "$ERRORS" -gt 0 ]; then
    echo "Resultado: $ERRORS errores"
    exit 1
fi

echo "Resultado: todas las reglas de alineación están presentes"
