# Google Cloud Professional Agentic Architect — Ruta de Certificación

Material de estudio, guía completa del examen, 83 preguntas de práctica, mapas mentales visuales, ejemplos oficiales de **Google ADK**, laboratorios locales y scripts de automatización para completar el Learning Path **[skills.google/paths/4525](https://www.skills.google/paths/4525)** y aprobar la certificación **Google Cloud Professional Agentic Architect**.

- **Ruta oficial (Google Skills):** https://www.skills.google/paths/4525
- **Página oficial de la certificación:** https://cloud.google.com/learn/certification/agentic-architect
- **Formato del examen (Híbrido):**
  1. **Examen teórico proctored:** 50–60 preguntas de opción múltiple (~2 horas) sobre diseño arquitectónico, ADK, AgentOps, seguridad y gobernanza.
  2. **Laboratorios prácticos (Google Skills):** Validación práctica en entornos reales de Google Cloud.
- **Duración estimada del plan:** 4 semanas (~1.5–2 h/día) · Nivel Profesional.

---

## Estructura de Cursos, Módulos y Camino de Certificación

| Carpeta | Módulo / Curso | Peso Examen | Contenido incluido |
|---|---|---|---|
| [00 - Roadmap y Guía del Examen](./00%20-%20Roadmap%20y%20Gu%C3%ADa%20del%20Examen/) | **Roadmap 4 semanas + Blueprint** | — | Plan día a día, tabla de renombramientos 2026, heurísticas del examen |
| [01 - Fundamentos y Estrategia Agéntica](./01%20-%20Fundamentos%20y%20Estrategia%20Ag%C3%A9ntica/) | **Curso 1:** Understand Google Cloud Agents & Agentic Strategy | Base | Ecosistema de agentes, ROI, descubrimiento y prototipado |
| [02 - Agentes Low-Code y Datos Empresariales](./02%20-%20Agentes%20Low-Code%20y%20Datos%20Empresariales/) | **Curso 2:** Low-Code Tools & Enterprise Data | **~13%** | Agent Designer (Workflow Builder), CX Agent Studio, Gemini Enterprise, datos multimodales |
| [03 - Agentes de Programación y Herramientas Dev](./03%20-%20Agentes%20de%20Programaci%C3%B3n%20y%20Herramientas%20Dev/) | **Curso 3:** Coding Agents & Takeoff with Antigravity | **~17%** | Antigravity (skills/rules/hooks), Claude Code en GCP, Agents CLI, MCP, Sandboxes (GKE/Workstations) |
| [04 - Desarrollo de Agentes Custom y Multi-Agente](./04%20-%20Desarrollo%20de%20Agentes%20Custom%20y%20Multi-Agente/) | **Curso 4:** Custom Agents, ADK, MCP, A2A & RAG | **~33%** | ADK (`LlmAgent`, workflows, graph), Sessions/Memory Bank, RAG Engine, Agent Retrieval, MCP/A2A + **Labs** |
| [05 - AgentOps, Evaluación y Despliegue](./05%20-%20AgentOps%2C%20Evaluaci%C3%B3n%20y%20Despliegue/) | **Curso 5:** AgentOps: Evaluate, Deploy & Observe | **~22%** | Evalsets, `adk eval`, Agent Platform Evals, Agent Runtime vs Cloud Run vs GKE, Cloud Trace + **Labs** |
| [06 - Seguridad y Gobernanza](./06%20-%20Seguridad%20y%20Gobernanza/) | **Curso 6:** Security & Governance for Agents | **~15%** | Agent Identity (SPIFFE), Auth Manager, Agent Gateway, Model Armor, PAB, HITL |

---

## Scripts y Herramientas Incluidas (`scripts/`)

| Script | Descripción | Uso |
|---|---|---|
| [`scripts/setup_env.sh`](./scripts/setup_env.sh) | Configura entorno virtual Python con `uv` (o `venv`), instala `google-adk` y `google-genai`, y valida `gcloud` | `bash scripts/setup_env.sh` |
| [`scripts/quiz_runner.py`](./scripts/quiz_runner.py) | Simulador interactivo en terminal con las **83 preguntas** de práctica por sección o modo examen | `python3 scripts/quiz_runner.py` |
| [`scripts/progress_tracker.py`](./scripts/progress_tracker.py) | Tracker interactivo de progreso para cursos, labs y simulacros (`progress.json`) | `python3 scripts/progress_tracker.py` |
| [`scripts/sync_resources.sh`](./scripts/sync_resources.sh) | Actualiza los repositorios de estudio y ejemplos oficiales de ADK desde GitHub | `bash scripts/sync_resources.sh` |

---

## Material Descargado (`resources/`)

- **[`resources/exam-guide/`](./resources/exam-guide/)**: Guía completa de estudio ([`vishal-bulbule/google-cloud-agentic-architect-exam-guide`](https://github.com/vishal-bulbule/google-cloud-agentic-architect-exam-guide)), incluyendo:
  - 7 capítulos en Markdown (`sections/00-overview.md` a `06-cheat-sheet.md`)
  - PDF completo offline (`Google-Cloud-Agentic-Architect-Exam-Guide.pdf`)
  - 19 diagramas visuales / memory maps (`visual-memory/*.png`)
  - 83 preguntas de práctica estilo escenario con explicación
- **[`resources/adk-samples/`](./resources/adk-samples/)**: Ejemplos oficiales de [`google/adk-samples`](https://github.com/google/adk-samples) (`core/python/`):
  - `cross-session-memory`, `deep-search`, `oauth-user-consent-flow`, `rag-agent-search`, `rag-vector-search`, `safety-plugins`

> **Nota sobre Google Skills (`skills.google/paths/4525`):** Los laboratorios interactivos alojados en los sandboxes de Google Cloud (Qwiklabs / Google Skills) y el contenido privado detrás de autenticación (como el programa **GEAR - Gemini Agent Ready**) requieren acceso directo en la plataforma web con tu cuenta de Google. Este repositorio reúne toda la guía abierta, código de referencia, simulador de preguntas y laboratorios locales equivalentes.
