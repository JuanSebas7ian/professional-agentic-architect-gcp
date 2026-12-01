# 04 — Desarrollo de Agentes Custom y Multi-Agente (Sección 3 · ~33%)

**Peso en el examen:** ~33% (17–20 preguntas) — **La sección de mayor peso.**

---

## Temario Oficial

1. **Agent Development Kit (ADK):**
   - `LlmAgent`, agentes de flujo determinista (`SequentialAgent`, `ParallelAgent`, `LoopAgent`) y **Graph Workflows**.
   - Transferencia entre subagentes (`transfer_to_agent`) vs. `AgentTool`.
   - Callbacks (`before_agent_callback`, `before_model_callback`, `before_tool_callback`) y Plugins.
2. **Estado, Sesiones y Memoria:**
   - Prefijos de estado de sesión (`user:`, `app:`, `temp:` vs. estado de sesión).
   - **Agent Platform Sessions** y **Agent Platform Memory Bank** (memoria persistente entre sesiones).
3. **RAG y Grounding Empresarial:**
   - **RAG Engine** vs. **Agent Search** vs. **Agent Retrieval** (Vector Search 2.0) vs. **Vector Search 1.0**.
4. **Protocolos y Registro:**
   - **MCP** (Agent-to-Tool) y **A2A** (Agent-to-Agent, `AgentCard`).
   - **Agent Registry** y **Skill Registry**.

## Laboratorios y Código de Referencia

- **Labs locales en esta carpeta:** [`./labs/`](./labs/)
  - `01_adk_multi_agent.py`: ejemplo ejecutable de `LlmAgent` + `SequentialAgent` + `FunctionTool`.
- **Muestras oficiales de Google (`resources/adk-samples/core/python/`):**
  - [`deep-search`](../resources/adk-samples/core/python/deep-search/)
  - [`cross-session-memory`](../resources/adk-samples/core/python/cross-session-memory/)
  - [`rag-agent-search`](../resources/adk-samples/core/python/rag-agent-search/)
  - [`rag-vector-search`](../resources/adk-samples/core/python/rag-vector-search/)
- **Capítulo completo + 23 preguntas:** [`../resources/exam-guide/sections/03-custom-agents.md`](../resources/exam-guide/sections/03-custom-agents.md)
- **Mapas visuales:** `05-model-selection.png` a `09-protocols-identity-registry.png` y `17-agent-registry-mcp.png` en [`../resources/exam-guide/visual-memory/`](../resources/exam-guide/visual-memory/)

## Checklist de Completitud

- [ ] Estudiar `sections/03-custom-agents.md`
- [ ] Ejecutar el lab local `labs/01_adk_multi_agent.py`
- [ ] Revisar los 4 ejemplos oficiales de `adk-samples`
- [ ] Practicar las 23 preguntas de la Sección 3 con `python3 scripts/quiz_runner.py --section 3`
