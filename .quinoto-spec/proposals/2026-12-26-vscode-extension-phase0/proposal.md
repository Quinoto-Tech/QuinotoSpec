# Proposal: VS Code Extension — Phase 0 MVP

**ID:** `PROP-VSCE-sxyw-001`
**Prefijo:** `VSCE-sxyw`
**Fecha de creación:** `2026-12-26`
**Estado:** in_progress
**Prioridad:** `high`
**Complejidad:** `complex`
**Servicios afectados:** `vscode-extension`

---

## Resumen Ejecutivo

Crear la extensión oficial de QuinotoSpec para VS Code en su fase MVP (Minimum Viable Product). Esta extensión proporcionará la primera interfaz visual del framework, permitiendo a los usuarios interactuar con QuinotoSpec sin depender exclusivamente de la terminal o comandos de texto.

La Fase 0 MVP establece la presencia mínima en VS Code con: Activity Bar icon, Sidebar con lista de proposals, Status Bar indicator, Command Palette integration, y file watcher de `.quinoto-spec/`.

## Contexto y Motivación

### Problema
QuinotoSpec es actualmente un framework "terminal-first" que requiere comandos de texto para todas las operaciones. Esto crea fricción para:
- Desarrolladores acostumbrados a interfaces visuales
- Onboarding de nuevos usuarios (curva de aprendizaje alta)
- Visualización del estado del proyecto (DAG de artefactos, métricas)
- Integración con el ecosistema VS Code (70%+ market share en editores)

### Oportunidad
La nueva **VS Code Agents API** (lanzada en 2026) permite registrar custom agents como ciudadanos de primera clase. Los 9 agentes de QuinotoSpec (Alba, Lucas, Daniel, etc.) pueden integrarse nativamente en el chat de VS Code, compitiendo directamente con Copilot y Claude en el mismo espacio.

### Análisis Competitivo
- **SpecKit** ya tiene 3 extensiones (Companion, Helper, Dashboard)
- **Cline** tiene arquitectura dual-host probada con 11M usuarios
- **QuinotoSpec NO tiene extensión** → oportunidad de diferenciación

### Diferenciadores Únicos de QuinotoSpec
1. **DAG de artefactos visual** (ningún competidor lo tiene)
2. **9 agentes con personalidad definida** (único en el mercado)
3. **Constitution compliance dashboard** (gates y principios)
4. **Blood-Bond monitor** (patrones de trabajo predictivos)
5. **Output language config** (multi-idioma nativo)

## Alcance

### Incluido en Fase 0 MVP
✅ Activity Bar icon (icono en barra lateral)
✅ Tree View de proposals en sidebar
✅ Status Bar indicator (nivel de adopción + output language)
✅ Command Palette integration (10 comandos básicos)
✅ File watcher de `.quinoto-spec/` (detección automática)
✅ Icon + Marketplace metadata
✅ README.md y documentación básica
✅ Packaging y publicación inicial

### Excluido (fases posteriores)
❌ DAG visualizer webview (Fase 1)
❌ Agent inspector panel (Fase 1)
❌ Custom agents en VS Code chat (Fase 2)
❌ Constitution compliance UI (Fase 2)
❌ Blood-Bond monitor UI (Fase 2)
❌ Multi-workspace support (Fase 3)
❌ Telemetry dashboard (Fase 3)

## Objetivos de Éxito

### Métricas de Adopción (primeros 3 meses)
- **1,000+ installs** desde VS Code Marketplace
- **500+ weekly active users**
- **50+ stars** en GitHub
- **4.5+ rating** promedio

### Métricas Técnicas
- **< 2s** tiempo de activación de extensión
- **0 crashes** reportados
- **100%** compatibilidad con VS Code 1.95+
- **< 5MB** tamaño del paquete

### Métricas de Negocio
- **30%** de usuarios que instalan extensión → crean primera proposal
- **20%** de usuarios que usan extensión > 1 semana
- **10%** de usuarios que actualizan a QuinotoSpec completo

## Arquitectura Técnica

### Stack Tecnológico
```json
{
  "language": "TypeScript",
  "ui": "React + Vite (para webviews futuros)",
  "build": "esbuild",
  "test": "Vitest + @vscode/test-electron",
  "vscode": "^1.95.0",
  "dependencies": ["chokidar", "yaml", "@vscode/codicons"]
}
```

### Estructura de Archivos
```
quinotospec-vscode/
├── package.json
├── tsconfig.json
├── src/
│   ├── extension.ts              # Entry point
│   ├── state/
│   │   └── ArtifactWatcher.ts    # File watcher
│   ├── views/
│   │   └── ProposalTreeView.ts   # Sidebar tree
│   ├── commands/
│   │   └── QuinotoSpecCommands.ts
│   └── statusBar/
│       └── StatusBarManager.ts
├── media/
│   ├── icon.svg
│   └── tiwaz.svg
├── README.md
└── .vscodeignore
```

### API de VS Code Utilizadas
- `TreeDataProvider` — sidebar proposals list
- `StatusBarItem` — level + language indicator
- `FileSystemWatcher` — `.quinoto-spec/` detection
- `commands.registerCommand` — command palette
- `window.showInformationMessage` — user notifications

## Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| VS Code API breaking changes | Baja | Alto | Usar APIs estables, test en múltiples versiones |
| Baja adopción inicial | Media | Medio | Marketing en VS Code blog, community posts |
| Conflictos con otras extensiones | Baja | Bajo | Namespace único `quinotospec.*` |
| Performance issues con muchos proposals | Media | Medio | Lazy loading, virtual scrolling |
| Rechazo de marketplace | Baja | Alto | Seguir guidelines estrictamente, review manual |

## Dependencias

### Dependencias Externas
- VS Code 1.95.0+ (noviembre 2025)
- QuinotoSpec CLI instalado en el sistema
- Node.js 18+ para desarrollo

### Dependencias Internas
- `agent-dist/` debe estar completo y traducido al inglés
- `config-template.yml` debe tener `output_language` field
- `AGENTS.md` debe estar en inglés

## Plan de Entrega

### Sprint 1 (Semana 1-2): Setup y Core
- Crear estructura del proyecto
- Configurar build pipeline (esbuild + TypeScript)
- Implementar extension.ts entry point
- Setup de testing (Vitest)
- **Entregable:** Extensión que se activa y muestra "Hello QuinotoSpec"

### Sprint 2 (Semana 2-3): UI Básica
- Implementar TreeDataProvider para proposals
- Crear Status Bar indicator
- Agregar 10 comandos básicos a palette
- File watcher de `.quinoto-spec/`
- **Entregable:** Sidebar funcional con lista de proposals

### Sprint 3 (Semana 3-4): Polish y Publishing
- Icono y branding (tiwaz.svg)
- README.md completo con screenshots
- Testing en Windows/Mac/Linux
- Publicar en VS Code Marketplace
- **Entregable:** Extensión pública y instalable

## Estimación de Esfuerzo

| Tarea | Horas | Responsable |
|-------|-------|-------------|
| Setup y configuración | 8h | Dev |
| TreeDataProvider | 12h | Dev |
| Status Bar | 4h | Dev |
| Command Palette (10 cmds) | 8h | Dev |
| File watcher | 6h | Dev |
| Testing | 10h | Dev + QA |
| Documentation | 6h | Tech Writer |
| Marketplace publishing | 4h | Dev |
| **TOTAL** | **58h (~2 semanas FT)** | 1 desarrollador |

## Criterios de Aceptación

### Funcionales
- [ ] Extensión se activa al abrir proyecto con `.quinoto-spec/`
- [ ] Sidebar muestra lista de proposals con estado
- [ ] Status Bar muestra nivel de adopción (1-4) + output language
- [ ] 10 comandos básicos funcionan desde palette
- [ ] File watcher detecta cambios en `.quinoto-spec/` en < 1s
- [ ] Extensión funciona en Windows, Mac y Linux

### No Funcionales
- [ ] Tiempo de activación < 2s
- [ ] Tamaño del paquete < 5MB
- [ ] 0 errores en VS Code Developer Tools
- [ ] Compatible con VS Code 1.95+
- [ ] Documentación completa en README.md

### Quality Gates
- [ ] 80%+ code coverage
- [ ] Todos los tests pasan en CI
- [ ] Code review aprobado
- [ ] Manual testing en 3 OS diferentes
- [ ] Marketplace validation passed

## Próximos Pasos

Si esta propuesta es aprobada, los siguientes pasos son:
1. Crear user stories (US) desglosando el valor para el usuario
2. Crear tareas atómicas (TSK) para cada user story
3. Asignar prefijos y registrar en prefix-registry.md
4. Ejecutar flujo de apply con TDD

## Métricas de ROI Esperado

### Costo de Desarrollo
- 58 horas de desarrollo = ~$5,800 (asumiendo $100/h)
- Publishing fee: $0 (VS Code Marketplace es gratis)
- Mantenimiento mensual: ~8h = $800/mes

### Beneficio Esperado
- **Aumento de adopción:** 30% más usuarios que prueban QuinotoSpec
- **Retención:** 20% más usuarios que usan QuinotoSpec > 1 mes
- **Visibilidad:** Presencia en marketplace con 70% market share
- **Diferenciación:** Único framework con extensión VS Code nativa

### Break-even
Con 1,000 installs y 20% conversión a QuinotoSpec completo:
- 200 usuarios adicionales × $50 LTV = $10,000
- ROI: $10,000 / $5,800 = **1.72x en 3 meses**

## Anexos

### A. Comparativa con SpecKit Extensions
| Feature | SpecKit Companion | QuinotoSpec VS Code |
|---------|-------------------|---------------------|
| Sidebar list | ✅ | ✅ |
| Phase stepper | ✅ | ❌ (Fase 0) |
| Markdown viewer | ✅ | ❌ (Fase 0) |
| **DAG visualizer** | ❌ | ✅ (Fase 1) |
| **Agent inspector** | ❌ | ✅ (Fase 1) |
| **Custom agents** | ❌ | ✅ (Fase 2) |
| **Blood-Bond** | ❌ | ✅ (Fase 2) |

### B. Ejemplo de package.json
```json
{
  "name": "quinotospec-vscode",
  "displayName": "QuinotoSpec",
  "description": "Proposal-first methodology for AI-assisted development",
  "version": "0.1.0",
  "engines": { "vscode": "^1.95.0" },
  "categories": ["Other", "AI"],
  "activationEvents": ["workspaceContains:.quinoto-spec/"],
  "main": "./dist/extension.js",
  "contributes": {
    "viewsContainers": {
      "activitybar": [{
        "id": "quinotospec",
        "title": "QuinotoSpec",
        "icon": "media/tiwaz.svg"
      }]
    },
    "views": {
      "quinotospec": [{
        "id": "quinotospec.proposals",
        "name": "Proposals"
      }]
    },
    "commands": [
      { "command": "quinotospec.init", "title": "QuinotoSpec: Initialize" },
      { "command": "quinotospec.help", "title": "QuinotoSpec: Help" }
    ]
  }
}
```

### C. Wireframes (ver diseño anterior)
- Sidebar Tree View
- Status Bar indicator
- Command Palette integration

---

**Aprobación requerida:**
- [ ] Product Owner (scope y prioridades)
- [ ] Tech Lead (arquitectura y stack)
- [ ] Design (icono y branding)
- [ ] Marketing (marketplace listing)

---

*Propuesta generada con QuinotoSpec v3.4.0*
*ID: PROP-VSCE-sxyw-001*
*Prefijo registrado: VSCE-sxyw*
