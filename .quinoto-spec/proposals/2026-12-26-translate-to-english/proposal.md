# Propuesta: Traducción Completa del Framework QuinotoSpec al Inglés

**ID**: `2026-12-26-translate-to-english`  
**Fecha**: 2026-12-26  
**Estado**: `completed`  
**Prefijo**: `TRAN-en01`  
**Autor**: Asistente IA  
**Prioridad**: Alta  

---

## Resumen Ejecutivo

Traducir todos los archivos `.md` del framework QuinotoSpec del español al inglés para reducir el consumo de tokens en sesiones de agentes IA. El inglés es más conciso (~15-20% menos tokens que el español para el mismo contenido técnico).

## Alcance

### Archivos a traducir
- **173 archivos .md** en `agent-dist/` (excluyendo `node_modules/`)
- **~8,725 líneas** de contenido en español
- **Categorías**:
  - 68 workflows (`agent-dist/workflows/`)
  - 78 skills (`agent-dist/skills/*/SKILL.md` + archivos auxiliares)
  - 8 templates (`agent-dist/templates/`)
  - 1 archivo de reglas (`agent-dist/rules/quinotospec-rules.md`)
  - 12 archivos de agentes (`agent-dist/agents/`)
  - 1 bootstrap (`agent-dist/bootstrap/`)
  - Archivos auxiliares (defense-in-depth.md, examples/*.md, strategies/*.md)

### Fuera de alcance
- Archivos en `node_modules/` (dependencias de terceros)
- Código Python/JavaScript (solo documentación)
- Nombres de archivos y directorios (se mantienen)
- Nombres de comandos y skills (se mantienen: `quinotospec-*`)
- IDs, slugs, convenciones técnicas (se mantienen)

## Objetivos

1. **Reducir tokens**: Traducir al inglés para menor consumo en context window
2. **Mantener funcionalidad**: No cambiar estructura, comandos, IDs ni convenciones
3. **Consistencia**: Usar terminología técnica estándar en inglés
4. **Preservar formato**: Mantener Markdown, frontmatter YAML, tablas, listas
5. **Calidad**: Traducción profesional, no automática sin revisión

## Criterios de Aceptación

- [ ] Todos los archivos `.md` en `agent-dist/` están en inglés
- [ ] Frontmatter YAML preservado (solo campo `description` traducido)
- [ ] Nombres de comandos, skills, IDs sin cambios
- [ ] No hay contenido en español restante (excepto nombres propios: QuinotoSpec, Valhalla, etc.)
- [ ] Estructura de archivos sin cambios
- [ ] Markdown válido sin errores de sintaxis
- [ ] Changelog actualizado con entrada de esta acción

## Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Pérdida de matices en traducción | Medio | Revisión manual de términos críticos |
| Ruptura de referencias cruzadas | Bajo | Validación post-traducción |
| Inconsistencia terminológica | Medio | Glossario estándar (ver abajo) |
| Tokens reducidos menos de lo esperado | Bajo | Aceptable si hay mejora |

## Glossario de Términos

| Español | Inglés |
|---------|--------|
| propuesta | proposal |
| user story | user story (sin traducir) |
| tarea | task |
| aplicar | apply |
| archivar | archive |
| descubrimiento | discovery |
| validación | validation |
| cambio | change |
| archivo | file |
| directorio | directory |
| workflow | workflow (sin traducir) |
| skill | skill (sin traducir) |
| agente | agent |
| sesión | session |
| contexto | context |
| estado | state |
| completar | complete |
| bloquear | block |
| cancelar | cancel |
| proponer | propose |
| crear | create |
| generar | generate |
| ejecutar | execute |
| validar | validate |
| revisar | review |
| merge | merge (sin traducir) |
| branch | branch (sin traducir) |
| commit | commit (sin traducir) |
| PR | PR (sin traducir) |
| test | test (sin traducir) |
| bug | bug (sin traducir) |
| fix | fix (sin traducir) |
| refactor | refactor (sin traducir) |
| deploy | deploy (sin traducir) |
| release | release (sin traducir) |
| sprint | sprint (sin traducir) |
| backlog | backlog (sin traducir) |
| roadmap | roadmap (sin traducir) |
| stakeholder | stakeholder (sin traducir) |
| endpoint | endpoint (sin traducir) |
| API | API (sin traducir) |
| REST | REST (sin traducir) |
| GraphQL | GraphQL (sin traducir) |
| CI/CD | CI/CD (sin traducir) |
| TDD | TDD (sin traducir) |
| DoD | DoD (sin traducir) |
| DoR | DoR (sin traducir) |

### Nombres propios sin traducir
- QuinotoSpec
- Valhalla, Odin, Thor, Loki, etc. (mitología nórdica)
- Mjolnir, Bifrost, Valkyrie, etc. (artefactos/seres nórdicos)
- Nombres de comandos: `quinotospec-*`
- Nombres de archivos: `AGENTS.md`, `SKILL.md`, `proposal.md`, etc.

## Plan de Ejecución

### Fase 1: Preparación
1. Crear branch `feature/TRAN-en01-translate-framework-to-english`
2. Validar estado actual con `quinotospec-validate --strict`
3. Backup de `agent-dist/` (opcional, git ya protege)

### Fase 2: Traducción en lotes
Dividir en 8 lotes para manejar complejidad:

1. **Lote 1**: Workflows básicos (`init`, `discovery`, `create-proposal`, `create-user-stories`, `create-tasks`, `apply`, `archive`)
2. **Lote 2**: Workflows de calidad (`tdd`, `debug`, `verify-before-done`, `review`, `fix`)
3. **Lote 3**: Workflows de gestión (`status`, `metrics`, `changelog-view`, `update-changelog`, `release`)
4. **Lote 4**: Workflows avanzados (`party-mode`, `battle-frenzy`, `mjolnir-refactor`, `tiwaz-rune`, `heimdallr`)
5. **Lote 5**: Skills de núcleo (`contract`, `syntax-validate`, `validate`, `rules-enforce`, `template-resolver`)
6. **Lote 6**: Skills de discovery y análisis (`discovery`, `stack-detect`, `refresh-discovery`, `estimate`, `conflict-detector`)
7. **Lote 7**: Skills nórdicas y especiales (`norns`, `huginn-muninn`, `skald`, `jormungandr`, `valkyrie`, `bifrost`, `mimir`)
8. **Lote 8**: Templates, reglas, agentes, bootstrap, archivos auxiliares

### Fase 3: Validación
1. Verificar que no hay español restante: `grep -r "español\|propuesta\|tarea\|archivar" agent-dist/ --include="*.md"`
2. Validar sintaxis Markdown
3. Ejecutar `quinotospec-validate --strict`
4. Contar tokens antes/después para verificar reducción

### Fase 4: Documentación
1. Actualizar `AGENTS.md` (ya está en inglés, verificar consistencia)
2. Actualizar changelog con `quinotospec-update-changelog`
3. Marcar propuesta como `completed`

## Estimación

- **Tiempo humano estimado**: 40-60 horas (traducción manual + revisión)
- **Tiempo IA estimado**: 2-3 horas (traducción automática + validación)
- **Tokens ahorrados**: ~15-20% por sesión (estimado)
- **Costo/beneficio**: Alto — reducción de tokens se amortiza en pocas sesiones

## Dependencias

- Ninguna (cambio independiente)
- No requiere migración de datos
- No afecta proyectos existentes que usan QuinotoSpec (solo el paquete fuente)

## Criterios de Éxito

- ✅ Todos los archivos traducidos
- ✅ Sin español restante (excepto nombres propios)
- ✅ Markdown válido
- ✅ Estructura preservada
- ✅ Changelog actualizado
- ✅ Reducción de tokens verificada

## Notas

- Esta traducción es para el **paquete fuente** (`quinotospec-package/agent-dist/`)
- Los proyectos que usan QuinotoSpec no se ven afectados automáticamente
- Si un proyecto quiere la versión en inglés, debe reinstalar el paquete
- La traducción es unidireccional (no habrá versión en español después de esto)

## Aprobación Requerida

- [ ] Aprobación del usuario para proceder con la traducción completa
- [ ] Confirmación de que la reducción de tokens es el objetivo principal
- [ ] Aceptación del glossario de términos propuesto

---

**Última actualización**: 2026-12-26
