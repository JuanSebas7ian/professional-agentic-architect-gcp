# 05 — AgentOps, Evaluación y Despliegue (Sección 4 · ~22%)

**Peso en el examen:** ~22% (11–13 preguntas)  
**Curso relacionado:** *AgentOps: Operationalize AI Agents on Google Cloud*

---

## Temario Oficial

1. **Evaluación de Agentes (Evals):**
   - `adk eval` y archivos `.evalset.json` (trayectorias doradas / *golden trajectories*).
   - **Gemini Enterprise Agent Platform Evals**: métricas de trayectoria (*trajectory precision/recall*), *autoraters* basados en rúbricas y evaluación como *CI gate* en Cloud Build.
2. **Selección de Runtime y Despliegue:**
   - **Agent Runtime** (antes *Vertex AI Agent Engine*) vs. **Cloud Run** vs. **GKE**.
   - Cuándo elegir cada uno según latencia, estado, GPUs, sidecars y sobrecarga operativa.
3. **Observabilidad, Troubleshooting y FinOps:**
   - **Cloud Trace** (trazas de llamadas LLM y herramientas), **Cloud Logging** y **Cloud Monitoring**.
   - Optimización de costos de tokens (context caching, model routing Flash vs Pro).

## Laboratorios y Código de Referencia

- **Labs locales en esta carpeta:** [`./labs/`](./labs/)
  - `01_eval_runner.py`: plantilla de evaluación de trayectorias y respuestas con métricas deterministas + `sample.evalset.json`.
- **Capítulo completo + 12 preguntas:** [`../resources/exam-guide/sections/04-evaluate-deploy.md`](../resources/exam-guide/sections/04-evaluate-deploy.md)
- **Mapas visuales:**
  - [`10-eval-lifecycle.png`](../resources/exam-guide/visual-memory/10-eval-lifecycle.png)
  - [`11-runtime-selection.png`](../resources/exam-guide/visual-memory/11-runtime-selection.png)
  - [`12-troubleshooting.png`](../resources/exam-guide/visual-memory/12-troubleshooting.png)

## Checklist de Completitud

- [ ] Completar *AgentOps: Operationalize AI Agents on Google Cloud* en Google Skills
- [ ] Estudiar `sections/04-evaluate-deploy.md`
- [ ] Ejecutar `labs/01_eval_runner.py`
- [ ] Practicar las 12 preguntas de la Sección 4 con `python3 scripts/quiz_runner.py --section 4`
