# 00 — Roadmap y Guía del Examen (Professional Agentic Architect)

Este documento resume el **camino completo de 4 semanas** para completar el Learning Path [`skills.google/paths/4525`](https://www.skills.google/paths/4525) y aprobar la certificación **Google Cloud Professional Agentic Architect**.

---

## 1. Estructura del Examen Híbrido

| Componente | Detalle |
|---|---|
| **Parte 1: Examen Teórico** | 50–60 preguntas de opción múltiple (2 horas, proctored). |
| **Parte 2: Laboratorios Prácticos** | Labs hands-on en **Google Skills** evaluando código, debugging y despliegue en GCP. |
| **Idioma y Nomenclatura** | Usa la nomenclatura **2026 Gemini Enterprise Agent Platform** (ver tabla abajo). |

### Pesos por Dominio

1. **Sección 3 — Developing custom agents (~33%)** → Máxima prioridad (ADK, workflows, MCP, A2A, RAG, Sessions/Memory).
2. **Sección 4 — Evaluating and deploying agentic workflows (~22%)** → Evalsets, Gen AI Eval, Agent Runtime vs Cloud Run vs GKE, Cloud Trace.
3. **Sección 2 — Using coding agents for application development (~17%)** → Antigravity, Claude Code en GCP, Agents CLI, MCP, sandboxes.
4. **Sección 5 — Securing and governing agentic workflows (~15%)** → Agent Identity (SPIFFE), Auth Manager, Agent Gateway, Model Armor, PAB, HITL.
5. **Sección 1 — Building agents using low-code tools (~13%)** → Agent Designer (Workflow Builder), CX Agent Studio, Gemini Enterprise connectors.

---

## 2. Mapa de Renombramiento 2026 (Imprescindible)

| Nombre anterior (Vertex AI) | Nombre en el examen (2026 Agent Platform) |
|---|---|
| Vertex AI Platform | **Gemini Enterprise Agent Platform** ("Agent Platform") |
| Vertex AI Agent Engine | **Agent Runtime** |
| Agent Engine Sessions / Memory Bank | **Agent Platform Sessions** / **Agent Platform Memory Bank** |
| Vertex AI Search | **Agent Search** |
| Vertex AI Vector Search 2.0 | **Agent Retrieval** |
| Vertex AI RAG Engine | **RAG Engine** |
| Vertex AI Studio | **Agent Studio** |
| Agentspace | **Gemini Enterprise** |
| Gemini Enterprise Agent Designer | **Workflow Builder** |
| Dialogflow CX | **CX Agent Studio** |

---

## 3. Plan de Estudio de 4 Semanas (~1.5–2 h/día)

| Semana | Módulos / Cursos | Práctica Hands-On |
|---|---|---|
| **Semana 1** | Módulo 01 (Estrategia) + Módulo 04 parte 1 (ADK, `LlmAgent`, Sequential/Parallel/Loop/Graph, MCP + A2A) | Ejecutar `04 - .../labs/01_adk_multi_agent.py` y revisar `resources/adk-samples/core/python/deep-search` |
| **Semana 2** | Módulo 04 parte 2 (RAG, Sessions, Memory Bank) + Módulo 06 (Agent Identity, Registry, Auth Manager, Agent Gateway, Model Armor, PAB, HITL) | Revisar `cross-session-memory`, `oauth-user-consent-flow`, `rag-agent-search` y `safety-plugins` |
| **Semana 3** | Módulo 05 (AgentOps: `adk eval`, evalsets, Agent Platform Evals, Agent Runtime vs Cloud Run vs GKE, observabilidad) | Ejecutar `05 - .../labs/01_eval_runner.py` y practicar simulacros con `scripts/quiz_runner.py` |
| **Semana 4** | Módulo 03 (Antigravity, Claude Code, Agents CLI, GKE Sandbox) + Módulo 02 (Agent Designer, CX Agent Studio, Gemini Enterprise) | Repaso de los 19 mapas visuales (`resources/exam-guide/visual-memory/`), Cheat Sheet (`06-cheat-sheet.md`) y completar las 83 preguntas |

---

## 4. Recursos Locales en este Repositorio

- **Guía completa (Markdown):** [`../resources/exam-guide/AGENTIC_ARCHITECT_EXAM_GUIDE.md`](../resources/exam-guide/AGENTIC_ARCHITECT_EXAM_GUIDE.md)
- **Guía completa (PDF):** [`../resources/exam-guide/Google-Cloud-Agentic-Architect-Exam-Guide.pdf`](../resources/exam-guide/Google-Cloud-Agentic-Architect-Exam-Guide.pdf)
- **Cheat Sheet (últimas 72h):** [`../resources/exam-guide/sections/06-cheat-sheet.md`](../resources/exam-guide/sections/06-cheat-sheet.md)
- **Mapas visuales (19 PNG):** [`../resources/exam-guide/visual-memory/`](../resources/exam-guide/visual-memory/)
