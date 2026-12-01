# 03 — Agentes de Programación y Herramientas Dev (Sección 2 · ~17%)

**Peso en el examen:** ~17% (8–10 preguntas)  
**Curso relacionado:** *Takeoff with Google Antigravity*

---

## Temario Oficial

1. **Coding Agents en Google Cloud:**
   - **Google Antigravity** (App / CLI / SDK): reglas (`.agents/rules` / `AGENTS.md`), skills (`SKILL.md`), hooks, subagentes y plugins.
   - **Claude Code on Google Cloud** y **Agents CLI** (`agents-cli`).
2. **Extensibilidad con MCP y Skills:**
   - Configuración de servidores **Model Context Protocol (MCP)** locales y remotos.
   - Estructura de **Agent Skills** (`SKILL.md` con frontmatter YAML `name` y `description`) y carga progresiva (*discovery-and-activation*).
3. **Ejecución Segura en Sandboxes:**
   - **GKE Agent Sandbox**, **Cloud Workstations** y aislamiento de contenedores para ejecución de código generado por agentes.

## Recursos Locales

- Capítulo completo + 18 preguntas de práctica: [`../resources/exam-guide/sections/02-coding-agents.md`](../resources/exam-guide/sections/02-coding-agents.md)
- Mapas visuales:
  - [`03-coding-agent-primitives.png`](../resources/exam-guide/visual-memory/03-coding-agent-primitives.png)
  - [`04-sandbox-tiers.png`](../resources/exam-guide/visual-memory/04-sandbox-tiers.png)
  - [`16-antigravity-customization.png`](../resources/exam-guide/visual-memory/16-antigravity-customization.png)

## Checklist de Completitud

- [ ] Completar *Takeoff with Google Antigravity* en Google Skills
- [ ] Estudiar `sections/02-coding-agents.md`
- [ ] Practicar las 18 preguntas de la Sección 2 con `python3 scripts/quiz_runner.py --section 2`
