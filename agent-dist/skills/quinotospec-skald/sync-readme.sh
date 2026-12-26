#!/bin/bash
# Skald — docs viva sin duplicacion.
# Uso:
#   sync-readme.sh [--check] [--root PATH]
#
# --check  Verifica que README.md tenga badges version/workflows/skills/rules
#          coincidentes con .version y con los conteos reales de agent-dist/.
#          Exit 0 si no hay drift; exit 1 si hay DRIFT.
# (sin flag) Sincroniza los badges en README.md y vuelve a verificar.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
CHECK_ONLY=false

while [ "$#" -gt 0 ]; do
    case "$1" in
        --check) CHECK_ONLY=true ;;
        --root)
            shift
            if [ "$#" -eq 0 ]; then
                echo "ERROR: --root requires a path" >&2
                exit 2
            fi
            ROOT="$(cd "$1" && pwd)"
            ;;
        --root=*) ROOT="$(cd "${1#--root=}" && pwd)" ;;
        -h|--help)
            echo "Usage: $0 [--check] [--root PATH]"
            exit 0
            ;;
        *)
            echo "ERROR: unknown argument: $1" >&2
            exit 2
            ;;
    esac
    shift
done

README="$ROOT/README.md"
VERSION_FILE="$ROOT/.version"

for required in "$README" "$VERSION_FILE"; do
    if [ ! -f "$required" ]; then
        echo "ERROR: missing $required" >&2
        exit 2
    fi
done

VERSION="$(tr -d '[:space:]' < "$VERSION_FILE")"
WORKFLOWS=$(find "$ROOT/agent-dist/workflows" -maxdepth 1 -name '*.md' 2>/dev/null | wc -l | tr -d ' ')
SKILLS=$(find "$ROOT/agent-dist/skills" -mindepth 1 -maxdepth 1 -type d 2>/dev/null | wc -l | tr -d ' ')
RULES=$(grep -c '^# ' "$ROOT/agent-dist/rules/quinotospec-rules.md" 2>/dev/null || echo 0)

badge_value() {
    # $1=file  $2=badge name (version|workflows|skills|rules)
    sed -n "s|.*badge/$2-\([0-9][0-9.]*\)-[a-z]*.*|\1|p" "$1" | head -1
}

expected_value() {
    case "$1" in
        version) echo "$VERSION" ;;
        workflows) echo "$WORKFLOWS" ;;
        skills) echo "$SKILLS" ;;
        rules) echo "$RULES" ;;
    esac
}

DRIFT=0

report_drift() {
    echo "DRIFT: $1"
    DRIFT=$((DRIFT + 1))
}

verify_badges() {
    local badge actual expected
    for badge in version workflows skills rules; do
        expected="$(expected_value "$badge")"
        actual="$(badge_value "$README" "$badge")"
        if [ -z "$actual" ]; then
            report_drift "README.md missing badge '$badge' (expected $expected)"
        elif [ "$actual" != "$expected" ]; then
            report_drift "README.md badge '$badge'=$actual (expected $expected)"
        fi
    done
}

sync_badges() {
    local expected tmp
    expected_version="$(expected_value version)"
    expected_workflows="$(expected_value workflows)"
    expected_skills="$(expected_value skills)"
    expected_rules="$(expected_value rules)"
    tmp="$(mktemp "${README}.XXXXXX")"
    sed \
        -e "s|badge/version-[0-9][0-9.]*-blue|badge/version-${expected_version}-blue|g" \
        -e "s|badge/workflows-[0-9][0-9.]*-purple|badge/workflows-${expected_workflows}-purple|g" \
        -e "s|badge/skills-[0-9][0-9.]*-purple|badge/skills-${expected_skills}-purple|g" \
        -e "s|badge/rules-[0-9][0-9.]*-red|badge/rules-${expected_rules}-red|g" \
        "$README" > "$tmp"
    mv "$tmp" "$README"
    echo "  Synced README.md badges ($expected_version / $expected_workflows / $expected_skills / $expected_rules)"
}

if [ "$CHECK_ONLY" = true ]; then
    echo "Skald --check: README.md vs filesystem"
    echo "  expected: version=$VERSION workflows=$WORKFLOWS skills=$SKILLS rules=$RULES"
    verify_badges
    if [ "$DRIFT" -gt 0 ]; then
        echo "Skald: $DRIFT drift(s) detected"
        exit 1
    fi
    echo "OK: no drift"
    exit 0
fi

echo "Skald sync: README.md badges from .version and agent-dist/"
sync_badges
verify_badges
if [ "$DRIFT" -gt 0 ]; then
    echo "Skald: $DRIFT drift(s) remain after sync"
    exit 1
fi
echo "OK: no drift"
exit 0
