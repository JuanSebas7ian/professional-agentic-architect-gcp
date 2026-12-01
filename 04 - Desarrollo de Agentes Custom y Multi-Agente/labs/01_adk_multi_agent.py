#!/usr/bin/env python3
"""Lab 01: Pipeline multi-agente con Google ADK (SequentialAgent + LlmAgent + FunctionTool).

Requisitos:
  source .venv/bin/activate
  export GOOGLE_API_KEY="tu-api-key"  # o configurar Vertex AI en .env
"""

from __future__ import annotations

import asyncio
import os

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types


def check_cloud_service_status(service_name: str) -> dict[str, str]:
    """Consulta simulada del estado de un servicio en Google Cloud."""
    catalog = {
        "agent-runtime": "HEALTHY (us-central1)",
        "agent-gateway": "HEALTHY (DRY_RUN enabled)",
        "model-armor": "HEALTHY (INSPECT_ONLY)",
    }
    status = catalog.get(service_name.lower(), "UNKNOWN_SERVICE")
    return {"service": service_name, "status": status}


researcher = LlmAgent(
    name="architecture_researcher",
    model="gemini-2.5-flash",
    instruction=(
        "Eres un arquitecto de Google Cloud. Usa `check_cloud_service_status` cuando "
        "necesites verificar servicios de Agent Platform y resume los hallazgos clave."
    ),
    tools=[check_cloud_service_status],
    output_key="research_notes",
)

reviewer = LlmAgent(
    name="security_reviewer",
    model="gemini-2.5-flash",
    instruction=(
        "Revisa las notas en {research_notes} y entrega una recomendación breve "
        "con foco en mínimo privilegio, Agent Identity y despliegue seguro."
    ),
    output_key="final_recommendation",
)

root_agent = SequentialAgent(
    name="agentic_architect_pipeline",
    sub_agents=[researcher, reviewer],
)


async def main() -> None:
    if not os.getenv("GOOGLE_API_KEY") and not os.getenv("GOOGLE_GENAI_USE_VERTEXAI"):
        print("Configura GOOGLE_API_KEY o GOOGLE_GENAI_USE_VERTEXAI=TRUE antes de ejecutar.")
        return

    session_service = InMemorySessionService()
    await session_service.create_session(app_name="lab_app", user_id="student", session_id="s1")

    runner = Runner(agent=root_agent, app_name="lab_app", session_service=session_service)
    content = types.Content(
        role="user",
        parts=[types.Part(text="Verifica el estado de agent-runtime y agent-gateway y sugiere cómo pasar a producción.")],
    )

    async for event in runner.run_async(user_id="student", session_id="s1", new_message=content):
        if event.is_final_response() and event.content and event.content.parts:
            print(f"[{event.author}] {event.content.parts[0].text}\n")


if __name__ == "__main__":
    asyncio.run(main())
