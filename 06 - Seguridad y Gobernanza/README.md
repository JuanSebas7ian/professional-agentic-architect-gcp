# 06 — Seguridad y Gobernanza Agéntica (Sección 5 · ~15%)

**Peso en el examen:** ~15% (7–9 preguntas, además de restricciones transversales en las Secciones 3 y 4)

---

## Temario Oficial

1. **Identidad y Autenticación:**
   - **Agent Identity** (identidad SPIFFE por agente, principio de mínimo privilegio; cambio de principal al redesplegar).
   - **Auth Manager**: broker OAuth 2.0 para actuar en nombre del usuario (*on behalf of the user*) sin que el agente almacene credenciales de larga duración.
2. **Gobernanza de Red y Políticas:**
   - **Agent Gateway**: control de tráfico user→agent, agent→tool y agent→agent; políticas IAP; modo `DRY_RUN` antes de `ENFORCE`.
   - **Principal Access Boundary (PAB)** e IAM.
3. **Guardrails y Supervisión Humana:**
   - **Model Armor**: protección contra *prompt injection*, fuga de datos sensibles (SDP) y contenido dañino (`INSPECT_ONLY` antes de bloquear).
   - **Human-in-the-Loop (HITL)**: confirmación explícita antes de ejecutar herramientas de alto impacto.

## Recursos Locales

- **Muestras oficiales de Google (`resources/adk-samples/core/python/`):**
  - [`oauth-user-consent-flow`](../resources/adk-samples/core/python/oauth-user-consent-flow/)
  - [`safety-plugins`](../resources/adk-samples/core/python/safety-plugins/)
- **Capítulo completo + 20 preguntas:** [`../resources/exam-guide/sections/05-security-governance.md`](../resources/exam-guide/sections/05-security-governance.md)
- **Mapas visuales:** `13-defense-in-depth.png`, `14-identity-access-controls.png`, `15-guardrail-layers.png` y `18-agent-to-tool-auth.png` en [`../resources/exam-guide/visual-memory/`](../resources/exam-guide/visual-memory/)

## Checklist de Completitud

- [ ] Estudiar `sections/05-security-governance.md`
- [ ] Revisar `oauth-user-consent-flow` y `safety-plugins`
- [ ] Practicar las 20 preguntas de la Sección 5 con `python3 scripts/quiz_runner.py --section 5`
